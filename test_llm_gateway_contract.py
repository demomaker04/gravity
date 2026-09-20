import json
import os
import socket
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import server
from execution import ChallengePolicy, ExecutionIdentity


class RecordingProvider:
    def __init__(self):
        self.calls = []

    def generate(self, prompt, max_tokens=server.MAX_TOKENS):
        self.calls.append((prompt, max_tokens))
        return "recorded response"


class LLMGatewayContractTests(unittest.TestCase):
    """Phase 1 characterization of the candidate-to-provider trust boundary."""

    def setUp(self):
        self.gateway_dir = tempfile.TemporaryDirectory(prefix="codeforge-llm-contract-")
        self.socket_path = str(Path(self.gateway_dir.name) / "gateway.sock")
        issued_at = time.time()
        self.identity = ExecutionIdentity(
            "llm-contract-execution",
            1,
            1,
            "first-llm-call",
            "run",
            issued_at,
            issued_at + 60,
        )
        self.policy = ChallengePolicy(True, frozenset())
        self.budget = {
            "llm_calls": 0,
            "tool_calls": 0,
            "limit_hit": None,
            "lock": threading.Lock(),
        }
        self.provider = RecordingProvider()
        self.gateway = server.ExecutionGateway(
            self.socket_path,
            "llm-contract-token",
            self.identity,
            self.policy,
            self.budget,
        )
        self.gateway.start()

    def tearDown(self):
        self.gateway.close()
        self.gateway_dir.cleanup()

    def request(self, payload):
        return self.raw_request(
            json.dumps({**payload, "token": "llm-contract-token"}).encode() + b"\n"
        )

    def raw_request(self, raw):
        connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        connection.settimeout(2)
        try:
            connection.connect(self.socket_path)
            connection.sendall(raw)
            response = b""
            while not response.endswith(b"\n"):
                chunk = connection.recv(65536)
                if not chunk:
                    break
                response += chunk
            return json.loads(response.decode() or "{}")
        finally:
            connection.close()

    def restart_with_policy(self, policy):
        self.gateway.close()
        os.unlink(self.socket_path)
        self.gateway = server.ExecutionGateway(
            self.socket_path,
            "llm-contract-token",
            self.identity,
            policy,
            self.budget,
        )
        self.gateway.start()

    def assert_rejected_without_provider_or_budget(self, response):
        self.assertFalse(response["ok"])
        self.assertEqual(self.provider.calls, [])
        self.assertEqual(self.budget["llm_calls"], 0)

    def test_valid_authorized_request_reaches_provider(self):
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {"op": "llm", "prompt": "hello", "max_tokens": 100}
            )

        self.assertEqual(response, {"ok": True, "value": "recorded response"})
        self.assertEqual(self.provider.calls, [("hello", 100)])
        self.assertEqual(self.budget["llm_calls"], 1)

    def test_missing_prompt_is_rejected_before_provider_and_budget(self):
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request({"op": "llm", "max_tokens": 100})

        self.assert_rejected_without_provider_or_budget(response)
        self.assertEqual(response["error"], "prompt is required")

    def test_prompt_must_be_a_string(self):
        for value in (None, [], {}, 123, True):
            with self.subTest(prompt=value), patch.object(
                server, "provider", return_value=self.provider
            ):
                response = self.request(
                    {"op": "llm", "prompt": value, "max_tokens": 100}
                )

            self.assert_rejected_without_provider_or_budget(response)
            self.assertEqual(response["error"], "prompt must be a string")

    def test_empty_and_whitespace_prompt_are_rejected(self):
        for value in ("", "   \t\n"):
            with self.subTest(prompt=repr(value)), patch.object(
                server, "provider", return_value=self.provider
            ):
                response = self.request(
                    {"op": "llm", "prompt": value, "max_tokens": 100}
                )

            self.assert_rejected_without_provider_or_budget(response)
            self.assertEqual(response["error"], "prompt must not be empty")

    def test_prompt_size_limit_accepts_limit_and_rejects_limit_plus_one(self):
        with patch.object(server, "provider", return_value=self.provider):
            accepted = self.request(
                {
                    "op": "llm",
                    "prompt": "x" * server.MAX_LLM_PROMPT_CHARS,
                    "max_tokens": 100,
                }
            )

        self.assertTrue(accepted["ok"])
        self.assertEqual(self.budget["llm_calls"], 1)

        self.provider.calls.clear()
        self.budget["llm_calls"] = 0
        with patch.object(server, "provider", return_value=self.provider):
            rejected = self.request(
                {
                    "op": "llm",
                    "prompt": "x" * (server.MAX_LLM_PROMPT_CHARS + 1),
                    "max_tokens": 100,
                }
            )

        self.assert_rejected_without_provider_or_budget(rejected)
        self.assertEqual(rejected["error"], "prompt exceeds maximum length")

    def test_max_tokens_must_be_a_strict_positive_integer(self):
        invalid_values = (-1, 0, True, False, "100", "abc", 1.5, None, [], {})
        for value in invalid_values:
            with self.subTest(max_tokens=value), patch.object(
                server, "provider", return_value=self.provider
            ):
                response = self.request(
                    {"op": "llm", "prompt": "hello", "max_tokens": value}
                )

            self.assert_rejected_without_provider_or_budget(response)
            self.assertEqual(response["error"], "max_tokens must be a positive integer")

    def test_max_tokens_above_server_maximum_is_rejected(self):
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {
                    "op": "llm",
                    "prompt": "hello",
                    "max_tokens": server.MAX_TOKENS + 1,
                }
            )

        self.assert_rejected_without_provider_or_budget(response)
        self.assertEqual(response["error"], "max_tokens exceeds maximum")

    def test_max_tokens_at_server_maximum_is_accepted(self):
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {
                    "op": "llm",
                    "prompt": "hello",
                    "max_tokens": server.MAX_TOKENS,
                }
            )

        self.assertTrue(response["ok"])
        self.assertEqual(self.provider.calls, [("hello", server.MAX_TOKENS)])

    def test_missing_max_tokens_preserves_current_default(self):
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request({"op": "llm", "prompt": "hello"})

        self.assertTrue(response["ok"])
        self.assertEqual(self.provider.calls, [("hello", server.MAX_TOKENS)])

    def test_manual_rpc_cannot_bypass_disabled_llm_policy(self):
        self.restart_with_policy(ChallengePolicy(False, frozenset()))

        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {"op": "llm", "prompt": "hello", "max_tokens": 100}
            )

        self.assert_rejected_without_provider_or_budget(response)
        self.assertEqual(response["error"], "llm is not allowed for this challenge")

    def test_candidate_policy_fields_cannot_grant_llm_access(self):
        self.restart_with_policy(ChallengePolicy(False, frozenset()))

        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {
                    "op": "llm",
                    "prompt": "hello",
                    "max_tokens": 100,
                    "llm_enabled": True,
                    "policy": {"llm_enabled": True},
                }
            )

        self.assert_rejected_without_provider_or_budget(response)
        self.assertEqual(response["error"], "llm is not allowed for this challenge")

    def test_provider_configuration_fields_are_not_accepted_from_candidate(self):
        injection_fields = {
            "provider": "huggingface",
            "model": "attacker-model",
            "base_url": "https://example.invalid",
            "api_key": "attacker-value",
            "hf_token": "attacker-value",
            "headers": {"Authorization": "Bearer attacker-value"},
            "timeout": 999,
        }
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {"op": "llm", "prompt": "hello", "max_tokens": 100, **injection_fields}
            )

        self.assert_rejected_without_provider_or_budget(response)
        self.assertIn("unknown", response["error"])

    def test_execution_token_field_remains_authentication_only(self):
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                {
                    "op": "llm",
                    "prompt": "hello",
                    "max_tokens": 100,
                    "hf_token": "attacker-value",
                }
            )

        self.assert_rejected_without_provider_or_budget(response)
        self.assertNotIn("invalid execution credential", response["error"])

    def test_oversized_rpc_frame_is_rejected_before_provider(self):
        request = {
            "op": "llm",
            "prompt": "hello",
            "max_tokens": 100,
            "padding": "x" * server.MAX_RPC_FRAME_BYTES,
            "token": "llm-contract-token",
        }
        raw = json.dumps(request).encode() + b"\n"
        self.assertGreater(len(raw), server.MAX_RPC_FRAME_BYTES)

        with patch.object(server, "provider", return_value=self.provider):
            connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            connection.settimeout(2)
            try:
                connection.connect(self.socket_path)

                def send_oversized_frame():
                    try:
                        connection.sendall(raw)
                    except BrokenPipeError:
                        pass

                sender = threading.Thread(target=send_oversized_frame)
                sender.start()
                response_bytes = b""
                while not response_bytes.endswith(b"\n"):
                    chunk = connection.recv(65536)
                    if not chunk:
                        break
                    response_bytes += chunk
                sender.join(timeout=2)
                response = json.loads(response_bytes.decode() or "{}")
            finally:
                connection.close()

        self.assert_rejected_without_provider_or_budget(response)
        self.assertEqual(response["error"], "gateway request frame too large")


if __name__ == "__main__":
    unittest.main()
