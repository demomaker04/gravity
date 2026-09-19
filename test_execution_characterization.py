import http.cookiejar
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from urllib.request import HTTPCookieProcessor, Request, build_opener

import server
from execution import ChallengePolicy


class ExecutionCharacterizationTests(unittest.TestCase):
    """Characterize the execution contract before extracting an orchestrator."""

    @classmethod
    def setUpClass(cls):
        cls.original_db_path = server.DB_PATH
        cls.temp_dir = tempfile.TemporaryDirectory(prefix="codeforge-characterization-")
        server.DB_PATH = Path(cls.temp_dir.name) / "characterization.db"
        server.init_db()
        server.seed()
        server.refresh_first_llm_challenge()
        server.refresh_phase3_challenge()
        server.refresh_structured_output_challenge()
        server.refresh_executable_starters()

        cls.http = server.ThreadingHTTPServer(("127.0.0.1", 0), server.API)
        cls.port = cls.http.server_address[1]
        cls.http_thread = threading.Thread(target=cls.http.serve_forever, daemon=True)
        cls.http_thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.http.shutdown()
        cls.http.server_close()
        cls.http_thread.join(timeout=2)
        server.DB_PATH = cls.original_db_path
        cls.temp_dir.cleanup()

    def setUp(self):
        self.client = build_opener(
            HTTPCookieProcessor(http.cookiejar.CookieJar()),
        )
        self.base = f"http://127.0.0.1:{self.port}"

    @staticmethod
    def _challenge(slug):
        con = server.db()
        try:
            return con.execute("SELECT * FROM challenges WHERE slug=?", (slug,)).fetchone()
        finally:
            con.close()

    @staticmethod
    def _candidate():
        return (
            "def agent(user_request: str) -> dict:\n"
            "    return {'category': 'general', 'priority': 'medium', "
            "'summary': 'support request'}\n"
        )

    @staticmethod
    def _identity(challenge, mode="run"):
        issued_at = time.time()
        return server.ExecutionIdentity(
            execution_id=f"characterization-{time.time_ns()}",
            user_id=1,
            challenge_id=challenge["id"],
            challenge_slug=challenge["slug"],
            mode=mode,
            issued_at=issued_at,
            expires_at=issued_at + 60,
        )

    @staticmethod
    def _policy(challenge):
        return ChallengePolicy.from_challenge(challenge)

    def _request(self, path, body=None):
        request = Request(
            self.base + path,
            data=json.dumps(body).encode() if body is not None else None,
            headers={"Content-Type": "application/json"},
            method="POST" if body is not None else "GET",
        )
        try:
            with self.client.open(request) as response:
                return response.status, json.loads(response.read())
        except Exception as exc:
            return exc.code, json.loads(exc.read())

    def _authenticated_request(self, body):
        email = f"characterization-{id(self)}@example.com"
        status, signup = self._request(
            "/api/auth/signup", {"email": email, "password": "password-123"}
        )
        self.assertEqual(status, 200, signup)
        return self._request("/api/executions", body)

    def test_run_mode_uses_public_cases_only(self):
        challenge = self._challenge("structured-output")
        visible_tests = json.loads(challenge["visible_tests"])
        result = server.Runner().execute(self._candidate(), challenge, self._identity(challenge, "run"), self._policy(challenge))

        self.assertEqual(result["status"], "COMPLETED")
        self.assertEqual(result["tests_total"], len(visible_tests))
        self.assertEqual(len(result["test_results"]), len(visible_tests))
        self.assertEqual(
            [test["name"] for test in result["test_results"]],
            [test["name"] for test in visible_tests],
        )

    def test_submit_mode_evaluates_all_cases_but_returns_public_results_only(self):
        challenge = self._challenge("structured-output")
        visible_tests = json.loads(challenge["visible_tests"])
        hidden_tests = json.loads(challenge["hidden_tests"])
        result = server.Runner().execute(self._candidate(), challenge, self._identity(challenge, "submit"), self._policy(challenge))

        self.assertEqual(result["status"], "COMPLETED")
        self.assertEqual(result["tests_total"], len(visible_tests) + len(hidden_tests))
        self.assertEqual(len(result["test_results"]), len(visible_tests))
        self.assertEqual(
            [test["name"] for test in result["test_results"]],
            [test["name"] for test in visible_tests],
        )

    def test_submit_public_hidden_test_boundary(self):
        """Hidden tests may affect aggregates, but never appear in test_results."""
        challenge = self._challenge("structured-output")
        visible_tests = json.loads(challenge["visible_tests"])
        hidden_tests = json.loads(challenge["hidden_tests"])
        result = server.Runner().execute(self._candidate(), challenge, self._identity(challenge, "submit"), self._policy(challenge))

        public_names = {test["name"] for test in visible_tests}
        hidden_names = {test["name"] for test in hidden_tests}
        returned_names = {test["name"] for test in result["test_results"]}

        self.assertTrue(hidden_names)
        self.assertEqual(returned_names, public_names)
        self.assertTrue(hidden_names.isdisjoint(returned_names))
        self.assertEqual(result["tests_total"], len(visible_tests) + len(hidden_tests))

    def test_execution_result_public_contract(self):
        challenge = self._challenge("structured-output")
        result = server.Runner().execute(self._candidate(), challenge, self._identity(challenge, "run"), self._policy(challenge))
        expected_fields = {
            "execution_id",
            "status",
            "duration_ms",
            "llm_calls",
            "tool_calls",
            "token_usage",
            "tests_passed",
            "tests_total",
            "score",
            "breakdown",
            "test_results",
            "feedback",
            "diagnostics",
            "console",
            "output",
        }

        self.assertEqual(set(result), expected_fields)
        self.assertIsInstance(result["execution_id"], str)
        self.assertTrue(result["execution_id"])
        self.assertIn(result["status"], {"COMPLETED", "FAILED", "TIMEOUT"})
        for field in (
            "duration_ms",
            "llm_calls",
            "tool_calls",
            "token_usage",
            "tests_passed",
            "tests_total",
        ):
            self.assertIsInstance(result[field], int)
        self.assertIsInstance(result["score"], (int, float))
        self.assertIsInstance(result["breakdown"], dict)
        self.assertIsInstance(result["test_results"], list)
        self.assertIsInstance(result["feedback"], str)
        self.assertIsInstance(result["diagnostics"], list)
        self.assertEqual(set(result["console"]), {"stdout", "stderr"})
        self.assertIsInstance(result["output"], str)

    def test_candidate_runtime_failure_is_returned_as_failed_result(self):
        challenge = self._challenge("structured-output")
        code = (
            "def agent(user_request: str) -> dict:\n"
            "    raise RuntimeError('candidate failure')\n"
        )
        result = server.Runner().execute(code, challenge, self._identity(challenge, "run"), self._policy(challenge))

        self.assertEqual(result["status"], "FAILED")
        self.assertIsInstance(result["feedback"], str)
        self.assertIsInstance(result["console"], dict)
        self.assertIn("candidate failure", result["console"]["stderr"])
        self.assertNotIn(str(Path(tempfile.gettempdir())), result["output"])
        self.assertNotIn("gateway.sock", result["output"])

    def test_execution_timeout_is_returned_as_timeout_result(self):
        challenge = self._challenge("structured-output")
        old_max_seconds = server.MAX_SECONDS
        server.MAX_SECONDS = 1
        try:
            result = server.Runner().execute(
                "def agent(user_request: str) -> dict:\n    while True: pass\n",
                challenge,
                self._identity(challenge, "run"),
                self._policy(challenge),
            )
        finally:
            server.MAX_SECONDS = old_max_seconds

        self.assertEqual(result["status"], "TIMEOUT")
        self.assertEqual(result["feedback"], "Some test executions failed.")
        self.assertIn("timed out", result["console"]["stderr"].lower())

    def test_post_execution_persists_completed_execution(self):
        status, result = self._authenticated_request(
            {
                "slug": "structured-output",
                "code": self._candidate(),
                "mode": "run",
            }
        )

        self.assertEqual(status, 200)
        con = server.db()
        try:
            persisted = con.execute(
                "SELECT * FROM executions WHERE id=?", (result["execution_id"],)
            ).fetchone()
        finally:
            con.close()

        self.assertIsNotNone(persisted)
        self.assertEqual(persisted["status"], result["status"])
        self.assertEqual(persisted["duration_ms"], result["duration_ms"])
        self.assertEqual(persisted["tests_passed"], result["tests_passed"])
        self.assertEqual(persisted["tests_total"], result["tests_total"])
        self.assertEqual(persisted["score"], result["score"])
        self.assertEqual(json.loads(persisted["result_json"]), result)

    def test_post_execution_returns_current_result_contract(self):
        status, result = self._authenticated_request(
            {
                "slug": "structured-output",
                "code": self._candidate(),
                "mode": "run",
            }
        )

        self.assertEqual(status, 200)
        for field in (
            "execution_id",
            "status",
            "duration_ms",
            "llm_calls",
            "tool_calls",
            "token_usage",
            "tests_passed",
            "tests_total",
            "score",
            "breakdown",
            "test_results",
            "feedback",
            "diagnostics",
            "console",
            "output",
        ):
            self.assertIn(field, result)


if __name__ == "__main__":
    unittest.main()
