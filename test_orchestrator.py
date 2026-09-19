import json
import tempfile
import unittest
from pathlib import Path

import server
from execution import ChallengePolicy, ExecutionOrchestrator, ExecutionValidationError


class RecordingRunner:
    def __init__(self, result=None, error=None):
        self.result = result or {
            "execution_id": f"characterization-{id(self)}",
            "status": "COMPLETED",
            "duration_ms": 1,
            "llm_calls": 0,
            "tool_calls": 0,
            "token_usage": 0,
            "tests_passed": 1,
            "tests_total": 1,
            "score": 100.0,
            "breakdown": {},
            "test_results": [],
            "feedback": "Execution completed.",
            "diagnostics": [],
            "console": {"stdout": "", "stderr": ""},
            "output": "",
        }
        self.error = error
        self.calls = []

    def execute(self, code, challenge, identity, policy):
        self.calls.append((code, challenge["slug"], identity, policy))
        if self.error:
            raise self.error
        self.result["execution_id"] = identity.execution_id
        return self.result


class ExecutionOrchestratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_db_path = server.DB_PATH
        cls.temp_dir = tempfile.TemporaryDirectory(prefix="codeforge-orchestrator-")
        server.DB_PATH = Path(cls.temp_dir.name) / "orchestrator.db"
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
                ("orchestrator@example.com", "hash", server.now(), server.now()),
            )
            con.commit()
            cls.user_id = con.execute(
                "SELECT id FROM users WHERE email=?", ("orchestrator@example.com",)
            ).fetchone()["id"]
        finally:
            con.close()

    @classmethod
    def tearDownClass(cls):
        server.DB_PATH = cls.original_db_path
        cls.temp_dir.cleanup()

    def setUp(self):
        self.runner = RecordingRunner()
        self.orchestrator = ExecutionOrchestrator(
            runner=self.runner,
            db_factory=server.db,
            clock=lambda: "2026-01-01T00:00:00Z",
            identity_clock=lambda: 100.0,
            execution_lifetime=30.0,
        )

    def _execution_count(self):
        con = server.db()
        try:
            return con.execute("SELECT COUNT(*) AS count FROM executions").fetchone()["count"]
        finally:
            con.close()

    @staticmethod
    def _challenge_id(slug):
        con = server.db()
        try:
            return con.execute("SELECT id FROM challenges WHERE slug=?", (slug,)).fetchone()["id"]
        finally:
            con.close()

    def test_valid_run_delegates_to_runner_with_run_mode(self):
        result = self.orchestrator.execute(
            self.user_id, "structured-output", "candidate", "run"
        )

        identity = self.runner.calls[0][2]
        policy = self.runner.calls[0][3]
        self.assertIsInstance(policy, ChallengePolicy)
        self.assertTrue(policy.llm_enabled)
        self.assertEqual(policy.allowed_tools, frozenset())
        self.assertIsNot(policy, identity)
        self.assertEqual(result["execution_id"], identity.execution_id)
        self.assertEqual(identity.user_id, self.user_id)
        self.assertEqual(identity.challenge_id, self._challenge_id("structured-output"))
        self.assertEqual(identity.challenge_slug, "structured-output")
        self.assertEqual(identity.mode, "run")
        self.assertEqual(identity.issued_at, 100.0)
        self.assertEqual(identity.expires_at, 130.0)

    def test_valid_submit_delegates_to_runner_with_submit_mode(self):
        self.orchestrator.execute(
            self.user_id, "structured-output", "candidate", "submit"
        )

        self.assertEqual(self.runner.calls[0][2].mode, "submit")

    def test_unknown_challenge_is_rejected(self):
        with self.assertRaisesRegex(
            ExecutionValidationError, "challenge is not executable yet"
        ):
            self.orchestrator.execute(self.user_id, "does-not-exist", "candidate", "run")

        self.assertEqual(self.runner.calls, [])

    def test_non_executable_challenge_is_rejected(self):
        with self.assertRaisesRegex(
            ExecutionValidationError, "challenge is not executable yet"
        ):
            self.orchestrator.execute(self.user_id, "basic-rag", "candidate", "run")

        self.assertEqual(self.runner.calls, [])

    def test_invalid_mode_is_rejected(self):
        with self.assertRaisesRegex(ExecutionValidationError, "invalid execution mode"):
            self.orchestrator.execute(
                self.user_id, "structured-output", "candidate", "preview"
            )

        self.assertEqual(self.runner.calls, [])

    def test_successful_execution_is_persisted(self):
        result = self.orchestrator.execute(
            self.user_id, "structured-output", "candidate", "run"
        )

        con = server.db()
        try:
            persisted = con.execute(
                "SELECT * FROM executions WHERE id=?", (result["execution_id"],)
            ).fetchone()
        finally:
            con.close()

        self.assertIsNotNone(persisted)
        self.assertEqual(persisted["user_id"], self.user_id)
        self.assertEqual(persisted["status"], result["status"])
        self.assertEqual(persisted["score"], result["score"])
        self.assertEqual(json.loads(persisted["result_json"]), result)

    def test_runner_exception_does_not_persist_execution(self):
        before = self._execution_count()
        runner = RecordingRunner(error=RuntimeError("runner failed"))
        orchestrator = ExecutionOrchestrator(
            runner=runner,
            db_factory=server.db,
            clock=lambda: "2026-01-01T00:00:00Z",
        )

        with self.assertRaisesRegex(RuntimeError, "runner failed"):
            orchestrator.execute(self.user_id, "structured-output", "candidate", "run")

        self.assertEqual(self._execution_count(), before)


if __name__ == "__main__":
    unittest.main()
