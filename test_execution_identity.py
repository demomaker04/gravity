import json
import os
import socket
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import server
from execution import ChallengePolicy, ExecutionIdentity


class StubProvider:
    def __init__(self):
        self.calls = []

    def generate(self, prompt, max_tokens=server.MAX_TOKENS):
        self.calls.append((prompt, max_tokens))
        return "stub response"


class ExecutionIdentityCharacterizationTests(unittest.TestCase):
    """Characterize trusted execution identity and gateway credential behavior."""

    @classmethod
    def setUpClass(cls):
        cls.original_db_path = server.DB_PATH
        cls.temp_dir = tempfile.TemporaryDirectory(prefix="codeforge-identity-")
        server.DB_PATH = Path(cls.temp_dir.name) / "identity.db"
        server.init_db()
        server.seed()
        server.refresh_first_llm_challenge()
        server.refresh_phase3_challenge()
        server.refresh_structured_output_challenge()
        server.refresh_executable_starters()
        con = server.db()
        try:
            con.execute(
                "INSERT INTO users(email,password_hash,created_at,updated_at) VALUES(?,?,?,?)",
                ("identity@example.com", "test-hash", server.now(), server.now()),
            )
            con.commit()
        finally:
            con.close()

    @classmethod
    def tearDownClass(cls):
        server.DB_PATH = cls.original_db_path
        cls.temp_dir.cleanup()

    def setUp(self):
        self.gateway_dir = tempfile.TemporaryDirectory(prefix="codeforge-gateway-test-")
        self.socket_path = str(Path(self.gateway_dir.name) / "gateway.sock")
        self.budget = {
            "llm_calls": 0,
            "tool_calls": 0,
            "limit_hit": None,
            "lock": threading.Lock(),
        }
        self.provider = StubProvider()
        self.gateway = None
        issued_at = time.time()
        self.identity = ExecutionIdentity(
            execution_id="identity-test-execution",
            user_id=1,
            challenge_id=1,
            challenge_slug="structured-output",
            mode="run",
            issued_at=issued_at,
            expires_at=issued_at + 60,
        )

    def tearDown(self):
        if self.gateway is not None:
            self.gateway.close()
        self.gateway_dir.cleanup()

    def start_gateway(self, token="test-token-a", allowed_tools=None, identity=None, clock=None):
        self.gateway = server.ExecutionGateway(
            self.socket_path,
            token,
            identity or self.identity,
            ChallengePolicy(llm_enabled=True, allowed_tools=frozenset(allowed_tools or [])),
            self.budget,
            clock=clock,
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
            return json.loads(raw.decode() or "{}")
        finally:
            connection.close()

    @staticmethod
    def llm_request(token):
        return {
            "op": "llm",
            "prompt": "characterization prompt",
            "max_tokens": 12,
            "token": token,
        }

    def structured_challenge(self):
        con = server.db()
        try:
            return con.execute(
                "SELECT * FROM challenges WHERE slug='structured-output'"
            ).fetchone()
        finally:
            con.close()

    @staticmethod
    def parsed_result(stdout):
        for line in stdout.splitlines():
            if line.startswith("RESULT_JSON:"):
                return json.loads(line[len("RESULT_JSON:") :])
        raise AssertionError("candidate result marker was not captured")

    def run_local_candidate(self, code, mode="run"):
        challenge = self.structured_challenge()
        issued_at = time.time()
        identity = ExecutionIdentity(
            execution_id=f"identity-test-{time.time_ns()}",
            user_id=1,
            challenge_id=challenge["id"],
            challenge_slug=challenge["slug"],
            mode=mode,
            issued_at=issued_at,
            expires_at=issued_at + 60,
        )
        with patch.object(server.shutil, "which", return_value=None):
            return server.RealRunner().execute(
                code, challenge, identity, ChallengePolicy.from_challenge(challenge)
            )

    def test_valid_token_is_accepted_by_expected_operation(self):
        token = self.start_gateway()

        with patch.object(server, "provider", return_value=self.provider):
            response = self.gateway_request(self.socket_path, self.llm_request(token))

        self.assertEqual(response["ok"], True)
        self.assertEqual(response["value"], "stub response")
        self.assertEqual(self.provider.calls, [("characterization prompt", 12)])

    def test_missing_token_is_rejected_with_sanitized_error(self):
        self.start_gateway()

        with patch.object(server, "provider", return_value=self.provider):
            response = self.gateway_request(
                self.socket_path,
                {"op": "llm", "prompt": "prompt", "max_tokens": 12},
            )

        self.assertEqual(response, {"ok": False, "error": "invalid execution credential"})

    def test_invalid_token_is_rejected_without_returning_real_token(self):
        real_token = self.start_gateway()

        with patch.object(server, "provider", return_value=self.provider):
            response = self.gateway_request(
                self.socket_path,
                self.llm_request("definitely-not-the-token"),
            )

        self.assertEqual(response["ok"], False)
        self.assertEqual(response["error"], "invalid execution credential")
        self.assertNotIn(real_token, json.dumps(response))

    def test_token_from_gateway_a_is_rejected_by_gateway_b(self):
        token_a = "token-a"
        token_b = "token-b"
        gateway_a = server.ExecutionGateway(
            str(Path(self.gateway_dir.name) / "gateway-a.sock"),
            token_a,
            self.identity,
            ChallengePolicy(llm_enabled=True, allowed_tools=frozenset()),
            self.budget,
        )
        gateway_b = server.ExecutionGateway(
            str(Path(self.gateway_dir.name) / "gateway-b.sock"),
            token_b,
            self.identity,
            ChallengePolicy(llm_enabled=True, allowed_tools=frozenset()),
            self.budget,
        )
        with patch.object(server, "provider", return_value=self.provider):
            gateway_a.start()
            gateway_b.start()
            try:
                response = self.gateway_request(
                    str(Path(self.gateway_dir.name) / "gateway-b.sock"),
                    self.llm_request(token_a),
                )
            finally:
                gateway_a.close()
                gateway_b.close()

        self.assertEqual(response["ok"], False)
        self.assertEqual(response["error"], "invalid execution credential")

    def test_same_token_can_be_reused_while_gateway_is_active(self):
        token = self.start_gateway()

        with patch.object(server, "provider", return_value=self.provider):
            first = self.gateway_request(self.socket_path, self.llm_request(token))
            second = self.gateway_request(self.socket_path, self.llm_request(token))

        self.assertEqual(first["ok"], True)
        self.assertEqual(second["ok"], True)
        self.assertEqual(self.budget["llm_calls"], 2)
        self.assertEqual(len(self.provider.calls), 2)

    def test_closed_gateway_cannot_accept_old_credential(self):
        token = self.start_gateway()
        self.gateway.close()

        deadline = time.monotonic() + 2
        shutdown_observed = False
        while time.monotonic() < deadline:
            connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            connection.settimeout(0.05)
            try:
                connection.connect(self.socket_path)
            except OSError:
                shutdown_observed = True
                break
            finally:
                connection.close()
        self.assertTrue(shutdown_observed, "AF_UNIX listener did not shut down")

    def test_expired_gateway_credential_is_rejected(self):
        expired_identity = ExecutionIdentity(
            execution_id="expired-execution",
            user_id=1,
            challenge_id=1,
            challenge_slug="structured-output",
            mode="run",
            issued_at=100.0,
            expires_at=100.0,
        )
        token = self.start_gateway(
            token="expired-token",
            identity=expired_identity,
            clock=lambda: 100.0,
        )

        with patch.object(server, "provider", return_value=self.provider):
            response = self.gateway_request(self.socket_path, self.llm_request(token))

        self.assertEqual(response, {"ok": False, "error": "execution credential expired"})

    def test_candidate_identity_fields_cannot_override_gateway_identity(self):
        token = self.start_gateway()
        request = {
            **self.llm_request(token),
            "execution_id": "fake-execution",
            "user_id": 999,
            "challenge_id": 999,
            "challenge_slug": "fake-challenge",
            "mode": "submit",
            "issued_at": 9999999999,
            "expires_at": 9999999999,
        }

        with patch.object(server, "provider", return_value=self.provider):
            response = self.gateway_request(self.socket_path, request)

        self.assertEqual(response["ok"], False)
        self.assertIn("unknown", response["error"])
        self.assertEqual(self.provider.calls, [])
        self.assertEqual(self.budget["llm_calls"], 0)
        self.assertEqual(self.gateway.identity, self.identity)

    def test_orchestrator_redacts_token_from_result_and_persistence(self):
        tokens = []
        original_init = server.ExecutionGateway.__init__

        def recording_init(instance, socket_path, token, identity, policy, budget):
            tokens.append(token)
            original_init(instance, socket_path, token, identity, policy, budget)

        code = (
            "import os\n"
            "def agent(user_request):\n"
            "    token = os.environ[\"CODEFORGE_EXECUTION_TOKEN\"]\n"
            "    print(token)\n"
            "    return {\"response\": token}\n"
        )
        with patch.object(server.ExecutionGateway, "__init__", recording_init), \
             patch.object(server.shutil, "which", return_value=None):
            result = server.ExecutionOrchestrator(
                runner=server.RealRunner(),
                db_factory=server.db,
                clock=server.now,
            ).execute(1, "structured-output", code, "run")

        con = server.db()
        try:
            persisted = con.execute(
                "SELECT result_json FROM executions WHERE id=?",
                (result["execution_id"],),
            ).fetchone()["result_json"]
        finally:
            con.close()

        serialized = json.dumps(result)
        result_fields = [
            result["console"]["stdout"],
            result["console"]["stderr"],
            result["output"],
            result["test_results"],
            result["feedback"],
            result["diagnostics"],
            serialized,
            persisted,
        ]
        self.assertTrue(tokens)
        for token in tokens:
            self.assertTrue(all(token not in str(field) for field in result_fields))
        self.assertIn(server.REDACTED_EXECUTION_CREDENTIAL, serialized)
        self.assertIn(server.REDACTED_EXECUTION_CREDENTIAL, persisted)

    def test_candidate_environment_contains_gateway_values_but_not_provider_credential(self):
        result = self.run_local_candidate(
            "import os\n"
            "def agent(user_request):\n"
            "    return {\"token_present\": bool(os.environ.get(\"CODEFORGE_EXECUTION_TOKEN\")),\n"
            "            \"socket_present\": bool(os.environ.get(\"CODEFORGE_GATEWAY_SOCKET\")),\n"
            "            \"hf_token_present\": \"HF_TOKEN\" in os.environ}\n"
        )
        values = self.parsed_result(result["console"]["stdout"])

        self.assertTrue(values["token_present"])
        self.assertTrue(values["socket_present"])
        self.assertFalse(values["hf_token_present"])

    def test_candidate_printed_gateway_token_is_redacted_from_results(self):
        result = self.run_local_candidate(
            "import os\n"
            "def agent(user_request):\n"
            "    print(\"TOKEN_LEAK_MARKER:\" + os.environ[\"CODEFORGE_EXECUTION_TOKEN\"])\n"
            "    return {\"credential\": os.environ[\"CODEFORGE_EXECUTION_TOKEN\"]}\n"
        )
        stdout = result["console"]["stdout"]

        marker = "TOKEN_LEAK_MARKER:"
        self.assertIn(marker, stdout)
        self.assertIn(
            marker + server.REDACTED_EXECUTION_CREDENTIAL,
            stdout,
        )
        serialized = json.dumps(result)
        self.assertIn(server.REDACTED_EXECUTION_CREDENTIAL, serialized)

    def test_execution_id_is_returned_persisted_and_distinct_from_gateway_token(self):
        code = (
            "def agent(user_request):\n"
            "    return {\"category\": \"general\", \"priority\": \"medium\", \"summary\": \"ok\"}\n"
        )
        with patch.object(server.shutil, "which", return_value=None):
            result = server.ExecutionOrchestrator(
                runner=server.RealRunner(),
                db_factory=server.db,
                clock=server.now,
            ).execute(1, "structured-output", code, "run")

        self.assertIsInstance(result["execution_id"], str)
        self.assertTrue(result["execution_id"])
        self.assertNotIn(result["execution_id"], result["console"]["stdout"])

        con = server.db()
        try:
            persisted = con.execute(
                "SELECT * FROM executions WHERE id=?", (result["execution_id"],)
            ).fetchone()
        finally:
            con.close()

        self.assertIsNotNone(persisted)
        self.assertEqual(persisted["id"], result["execution_id"])

    def test_one_top_level_execution_uses_per_case_gateway_tokens(self):
        tokens = []
        identities = []
        original_init = server.ExecutionGateway.__init__

        def recording_init(instance, socket_path, token, identity, policy, budget):
            tokens.append(token)
            identities.append(identity)
            original_init(instance, socket_path, token, identity, policy, budget)

        completed = subprocess.CompletedProcess(
            args=["python3"],
            returncode=0,
            stdout=(
                'RESULT_JSON:{"category":"general","priority":"medium",'
                '"summary":"ok"}\n'
            ),
            stderr="",
        )
        with patch.object(server.ExecutionGateway, "__init__", recording_init), \
             patch.object(server.ExecutionGateway, "start", return_value=None), \
             patch.object(server.ExecutionGateway, "close", return_value=None), \
             patch.object(server.subprocess, "run", return_value=completed), \
             patch.object(server.shutil, "which", return_value=None):
            result = server.RealRunner().execute(
                "def agent(user_request): return {}",
                self.structured_challenge(),
                ExecutionIdentity(
                    execution_id=f"identity-test-{time.time_ns()}",
                    user_id=1,
                    challenge_id=self.structured_challenge()["id"],
                    challenge_slug="structured-output",
                    mode="submit",
                    issued_at=time.time(),
                    expires_at=time.time() + 60,
                ),
                ChallengePolicy.from_challenge(self.structured_challenge()),
            )

        self.assertTrue(result["execution_id"])
        self.assertEqual(len(tokens), 10)
        self.assertEqual(len(set(tokens)), 10)
        self.assertEqual(len({identity.execution_id for identity in identities}), 1)
        self.assertTrue(all(identity is identities[0] for identity in identities))
        self.assertNotIn(result["execution_id"], tokens)

    def test_candidate_environment_does_not_expose_hf_token_value(self):
        result = self.run_local_candidate(
            "import os\n"
            "def agent(user_request):\n"
            "    return {\"hf_token_present\": bool(os.environ.get(\"HF_TOKEN\"))}\n"
        )
        values = self.parsed_result(result["console"]["stdout"])

        self.assertFalse(values["hf_token_present"])


if __name__ == "__main__":
    unittest.main()
