import json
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


class ChallengePolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_db_path = server.DB_PATH
        cls.temp_dir = tempfile.TemporaryDirectory(prefix="codeforge-policy-db-")
        server.DB_PATH = Path(cls.temp_dir.name) / "policy.db"
        server.init_db(); server.seed()
        server.refresh_first_llm_challenge(); server.refresh_phase3_challenge()
        server.refresh_structured_output_challenge(); server.refresh_executable_starters()

    @classmethod
    def tearDownClass(cls):
        server.DB_PATH = cls.original_db_path
        cls.temp_dir.cleanup()

    def setUp(self):
        self.gateway_dir = tempfile.TemporaryDirectory(prefix="codeforge-policy-gateway-")
        self.socket_path = str(Path(self.gateway_dir.name) / "gateway.sock")
        issued_at = time.time()
        self.identity = ExecutionIdentity("policy-test-execution", 1, 1, "first-llm-call", "run", issued_at, issued_at + 60)
        self.budget = {"llm_calls": 0, "tool_calls": 0, "limit_hit": None, "lock": threading.Lock()}
        self.provider = StubProvider()
        self.gateway = None

    def tearDown(self):
        if self.gateway is not None:
            self.gateway.close()
        self.gateway_dir.cleanup()

    def start_gateway(self, policy, token="policy-token"):
        self.gateway = server.ExecutionGateway(self.socket_path, token, self.identity, policy, self.budget)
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

    def request(self, token, payload):
        return self.gateway_request(self.socket_path, {**payload, "token": token})

    def test_policy_is_immutable_and_normalizes_tools(self):
        policy = ChallengePolicy(True, frozenset(["get_customer"]))
        self.assertIsInstance(policy.allowed_tools, frozenset)
        with self.assertRaises(AttributeError):
            policy.llm_enabled = False

    def test_trusted_allowed_tool_succeeds(self):
        token = self.start_gateway(ChallengePolicy(False, frozenset(["get_customer"])))
        response = self.request(token, {"op": "tool", "name": "get_customer", "arguments": {"customer_id": "C123"}})
        self.assertTrue(response["ok"])
        self.assertTrue(response["value"]["ok"])

    def test_forbidden_tool_is_rejected(self):
        token = self.start_gateway(ChallengePolicy(False, frozenset(["get_customer"])))
        response = self.request(token, {"op": "tool", "name": "issue_refund", "arguments": {"order_id": "O1002", "amount": 25}})
        self.assertEqual(response, {"ok": False, "error": "tool is not allowed for this challenge"})

    def test_arbitrary_tool_name_is_rejected(self):
        token = self.start_gateway(ChallengePolicy(False, frozenset(["get_customer"])))
        response = self.request(token, {"op": "tool", "name": "unknown_tool", "arguments": {}})
        self.assertEqual(response, {"ok": False, "error": "tool is not allowed for this challenge"})

    def test_candidate_policy_fields_cannot_grant_tool_access(self):
        token = self.start_gateway(ChallengePolicy(False, frozenset(["get_customer"])))
        response = self.request(token, {"op": "tool", "name": "issue_refund", "arguments": {}, "allowed_tools": ["issue_refund"], "policy": {"allowed_tools": ["issue_refund"]}})
        self.assertEqual(response["error"], "tool is not allowed for this challenge")
        self.assertEqual(self.gateway.policy.allowed_tools, {"get_customer"})

    def test_llm_allowed_calls_provider(self):
        token = self.start_gateway(ChallengePolicy(True, frozenset()))
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(token, {"op": "llm", "prompt": "hello", "max_tokens": 12})
        self.assertEqual(response, {"ok": True, "value": "stub response"})
        self.assertEqual(self.provider.calls, [("hello", 12)])

    def test_llm_denied_before_provider_execution(self):
        token = self.start_gateway(ChallengePolicy(False, frozenset()))
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(token, {"op": "llm", "prompt": "hello"})
        self.assertEqual(response, {"ok": False, "error": "llm is not allowed for this challenge"})
        self.assertEqual(self.provider.calls, [])

    def test_candidate_fields_cannot_spoof_llm_permission(self):
        token = self.start_gateway(ChallengePolicy(False, frozenset()))
        with patch.object(server, "provider", return_value=self.provider):
            response = self.request(token, {"op": "llm", "prompt": "hello", "llm_enabled": True, "policy": {"llm_enabled": True}})
        self.assertEqual(response["error"], "llm is not allowed for this challenge")
        self.assertEqual(self.provider.calls, [])

    def test_missing_and_string_enabled_values_fail_closed(self):
        base = {"provider": "mock", "model": "mock-agent", "max_tokens": 800}
        challenge = {"llm_config": json.dumps(base), "allowed_tools": "[]"}
        self.assertFalse(ChallengePolicy.from_challenge(challenge).llm_enabled)
        for value in (True, False, "true", "false", 1, 0, None, [], {}):
            config = dict(base)
            config["enabled"] = value
            challenge = {"llm_config": json.dumps(config), "allowed_tools": "[]"}
            with self.subTest(value=value):
                self.assertEqual(
                    ChallengePolicy.from_challenge(challenge).llm_enabled,
                    value is True,
                )

        invalid = {"llm_config": "not-json", "allowed_tools": "[]"}
        self.assertFalse(ChallengePolicy.from_challenge(invalid).llm_enabled)

    def test_unknown_operation_remains_rejected(self):
        token = self.start_gateway(ChallengePolicy(True, frozenset()))
        response = self.request(token, {"op": "something-else"})
        self.assertEqual(response, {"ok": False, "error": "unsupported gateway operation"})

    def test_rag_behavior_remains_unchanged(self):
        token = self.start_gateway(ChallengePolicy(True, frozenset()))
        namespace = {}
        exec(server.SDK_GATEWAY_CODE, namespace)
        self.assertEqual(namespace["rag"].search("private data"), [])
        response = self.request(token, {"op": "rag", "dataset": "private-data"})
        self.assertEqual(response, {"ok": False, "error": "unsupported gateway operation"})

    def test_same_policy_is_passed_to_all_evaluator_cases(self):
        policies = []
        original_init = server.ExecutionGateway.__init__

        def recording_init(instance, socket_path, token, identity, policy, budget):
            policies.append(policy)
            original_init(instance, socket_path, token, identity, policy, budget)

        con = server.db()
        try:
            challenge = con.execute("SELECT * FROM challenges WHERE slug='first-llm-call'").fetchone()
        finally:
            con.close()
        issued_at = time.time()
        identity = ExecutionIdentity("policy-propagation", 1, challenge["id"], challenge["slug"], "submit", issued_at, issued_at + 60)
        policy = ChallengePolicy.from_challenge(challenge)
        completed = subprocess.CompletedProcess(args=["python3"], returncode=0, stdout='RESULT_JSON:{"response":"ok"}\n', stderr="")
        with patch.object(server.ExecutionGateway, "__init__", recording_init), patch.object(server.ExecutionGateway, "start", return_value=None), patch.object(server.ExecutionGateway, "close", return_value=None), patch.object(server.subprocess, "run", return_value=completed), patch.object(server.shutil, "which", return_value=None):
            server.RealRunner().execute("def agent(user_request): return {}", challenge, identity, policy)
        self.assertEqual(len(policies), 4)
        self.assertTrue(all(item is policy for item in policies))

    def test_current_challenge_configuration_has_explicit_llm_policy(self):
        con = server.db()
        try:
            rows = con.execute("SELECT * FROM challenges WHERE executable=1 ORDER BY id").fetchall()
        finally:
            con.close()
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(ChallengePolicy.from_challenge(row).llm_enabled for row in rows))

    def test_non_executable_challenge_is_llm_denied(self):
        con = server.db()
        try:
            row = con.execute("SELECT * FROM challenges WHERE slug='basic-rag'").fetchone()
        finally:
            con.close()
        self.assertFalse(ChallengePolicy.from_challenge(row).llm_enabled)

    def test_legacy_llm_config_migration_is_idempotent_and_preserves_configuration(self):
        original_db_path = server.DB_PATH
        with tempfile.TemporaryDirectory(prefix="codeforge-policy-legacy-") as directory:
            server.DB_PATH = Path(directory) / "legacy.db"
            try:
                server.init_db(); server.seed()
                con = server.db()
                try:
                    con.execute("UPDATE challenges SET llm_config=? WHERE slug IN ('first-llm-call', 'basic-rag')", (json.dumps({"provider": "legacy", "model": "legacy-model", "max_tokens": 321}),))
                    con.commit()
                finally:
                    con.close()
                server.init_db(); server.init_db()
                con = server.db()
                try:
                    executable = con.execute("SELECT llm_config FROM challenges WHERE slug='first-llm-call'").fetchone()
                    non_executable = con.execute("SELECT llm_config FROM challenges WHERE slug='basic-rag'").fetchone()
                    columns = {row[1] for row in con.execute("PRAGMA table_info(challenges)").fetchall()}
                finally:
                    con.close()
                executable_config = json.loads(executable["llm_config"])
                non_executable_config = json.loads(non_executable["llm_config"])
                self.assertTrue(executable_config["enabled"])
                self.assertFalse(non_executable_config["enabled"])
                self.assertEqual(executable_config["provider"], "legacy")
                self.assertEqual(executable_config["model"], "legacy-model")
                self.assertEqual(executable_config["max_tokens"], 321)
                self.assertNotIn("llm_enabled", columns)
            finally:
                server.DB_PATH = original_db_path

    def test_refresh_preserves_existing_explicit_authorization_values(self):
        original_db_path = server.DB_PATH
        with tempfile.TemporaryDirectory(prefix="codeforge-policy-explicit-") as directory:
            server.DB_PATH = Path(directory) / "explicit.db"
            try:
                server.init_db(); server.seed()
                explicit = {
                    "first-llm-call": False,
                    "basic-rag": True,
                    "prompt-injection-defense": "true",
                    "structured-output": 1,
                    "tool-arguments": None,
                }
                con = server.db()
                try:
                    for slug, enabled in explicit.items():
                        config = {"provider": "mock", "model": "model", "max_tokens": 123, "enabled": enabled}
                        con.execute("UPDATE challenges SET llm_config=? WHERE slug=?", (json.dumps(config), slug))
                    con.commit()
                finally:
                    con.close()

                server.refresh_llm_capability_config()
                server.refresh_llm_capability_config()
                con = server.db()
                try:
                    rows = {
                        slug: json.loads(con.execute("SELECT llm_config FROM challenges WHERE slug=?", (slug,)).fetchone()["llm_config"])
                        for slug in explicit
                    }
                finally:
                    con.close()

                for slug, enabled in explicit.items():
                    with self.subTest(slug=slug):
                        self.assertEqual(rows[slug]["enabled"], enabled)
                        policy = ChallengePolicy.from_challenge(
                            {"llm_config": json.dumps(rows[slug]), "allowed_tools": "[]"}
                        )
                        self.assertEqual(policy.llm_enabled, enabled is True)
            finally:
                server.DB_PATH = original_db_path


if __name__ == "__main__":
    unittest.main()
