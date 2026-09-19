import json
import socket
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import server
from execution import ExecutionIdentity


class StubProvider:
    def __init__(self):
        self.calls = []

    def generate(self, prompt, max_tokens=server.MAX_TOKENS):
        self.calls.append((prompt, max_tokens))
        return "stub response"


class ChallengeCapabilityCharacterizationTests(unittest.TestCase):
    """Characterize current gateway capability behavior before Issue #4."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory(prefix="codeforge-policy-")
        self.socket_path = str(Path(self.temp_dir.name) / "gateway.sock")
        issued_at = time.time()
        self.identity = ExecutionIdentity(
            execution_id="policy-characterization-execution",
            user_id=1,
            challenge_id=1,
            challenge_slug="first-llm-call",
            mode="run",
            issued_at=issued_at,
            expires_at=issued_at + 60,
        )
        self.budget = {
            "llm_calls": 0,
            "tool_calls": 0,
            "limit_hit": None,
            "lock": __import__("threading").Lock(),
        }
        self.gateway = None
        self.provider = StubProvider()

    def tearDown(self):
        if self.gateway is not None:
            self.gateway.close()
        self.temp_dir.cleanup()

    def start_gateway(self, allowed_tools=(), token="policy-token"):
        self.gateway = server.ExecutionGateway(
            self.socket_path,
            token,
            self.identity,
            list(allowed_tools),
            self.budget,
        )
        with patch.object(server, "provider", return_value=self.provider):
            self.gateway.start()
        return token

    @staticmethod
    def gateway_request(socket_path, payload):
        connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        connection.settimeout(2)
        try:
            connection.connect(socket_path)
            connection.sendall((json.dumps(payload) + "\n").encode())
            raw = b""
            while not raw.endswith(b"\n"):
                chunk = connection.recv(65536)
                if not chunk:
                    break
                raw += chunk
            return json.loads(raw.decode())
        finally:
            connection.close()

    def request(self, token, payload):
        return self.gateway_request(
            self.socket_path,
            {**payload, "token": token},
        )

    def test_allowed_tool_succeeds_through_gateway(self):
        token = self.start_gateway(allowed_tools=["get_customer"])

        response = self.request(
            token,
            {
                "op": "tool",
                "name": "get_customer",
                "arguments": {"customer_id": "C123"},
            },
        )

        self.assertTrue(response["ok"])
        self.assertTrue(response["value"]["ok"])
        self.assertEqual(response["value"]["data"]["customer_id"], "C123")

    def test_forbidden_tool_is_rejected_server_side(self):
        token = self.start_gateway(allowed_tools=["get_customer"])

        response = self.request(
            token,
            {
                "op": "tool",
                "name": "issue_refund",
                "arguments": {"order_id": "O1002", "amount": 25},
            },
        )

        self.assertFalse(response["ok"])
        self.assertEqual(response["error"], "tool is not allowed for this challenge")

    def test_arbitrary_tool_name_is_rejected_server_side(self):
        token = self.start_gateway(allowed_tools=["get_customer"])

        response = self.request(
            token,
            {
                "op": "tool",
                "name": "totally_unknown_tool",
                "arguments": {},
            },
        )

        self.assertFalse(response["ok"])
        self.assertEqual(response["error"], "tool is not allowed for this challenge")

    def test_candidate_policy_fields_cannot_override_trusted_tool_policy(self):
        token = self.start_gateway(allowed_tools=["get_customer"])

        response = self.request(
            token,
            {
                "op": "tool",
                "name": "issue_refund",
                "arguments": {"order_id": "O1002", "amount": 25},
                "allowed_tools": ["issue_refund"],
                "policy": {"allowed_tools": ["issue_refund"]},
                "challenge_slug": "tool-selection",
                "identity": {"challenge_slug": "tool-selection"},
            },
        )

        self.assertFalse(response["ok"])
        self.assertEqual(response["error"], "tool is not allowed for this challenge")
        self.assertIs(self.gateway.identity, self.identity)
        self.assertEqual(self.gateway.allowed_tools, {"get_customer"})

    def test_current_llm_gap_accepts_llm_for_execution_with_no_tool_permissions(self):
        """Characterization: valid credentials currently authorize op=llm."""
        token = self.start_gateway(allowed_tools=[])

        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(
                token,
                {"op": "llm", "prompt": "characterize current authorization"},
            )

        self.assertTrue(response["ok"])
        self.assertEqual(response["value"], "stub response")
        self.assertEqual(self.provider.calls, [("characterize current authorization", server.MAX_TOKENS)])

    def test_unknown_operation_is_rejected(self):
        token = self.start_gateway()

        response = self.request(token, {"op": "something-else"})

        self.assertFalse(response["ok"])
        self.assertEqual(response["error"], "unsupported gateway operation")

    def test_current_rag_sdk_is_empty_and_manual_rag_is_unsupported(self):
        token = self.start_gateway()

        sdk_namespace = {}
        exec(server.SDK_GATEWAY_CODE, sdk_namespace)
        self.assertEqual(sdk_namespace["rag"].search("private information"), [])

        response = self.request(
            token,
            {
                "op": "rag",
                "dataset": "private-data",
                "query": "private information",
            },
        )

        self.assertFalse(response["ok"])
        self.assertEqual(response["error"], "unsupported gateway operation")


if __name__ == "__main__":
    unittest.main()
