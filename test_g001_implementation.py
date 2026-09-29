import json
import os
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ["CODEFORGE_DB"] = str(Path(tempfile.gettempdir()) / "codeforge-g001-test.db")
Path(os.environ["CODEFORGE_DB"]).unlink(missing_ok=True)

import server
from execution import ChallengePolicy, ExecutionIdentity


class G001ImplementationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_db_path = server.DB_PATH
        server.DB_PATH = Path(os.environ["CODEFORGE_DB"])
        server.init_db()
        server.seed()
        server.refresh_descriptions()
        server.refresh_first_llm_challenge()
        server.refresh_phase3_challenge()
        server.refresh_structured_output_challenge()
        server.refresh_executable_starters()

    @classmethod
    def tearDownClass(cls):
        server.DB_PATH = cls.original_db_path
        Path(os.environ["CODEFORGE_DB"]).unlink(missing_ok=True)

    def challenge(self):
        con = server.db()
        try:
            return con.execute(
                "SELECT * FROM challenges WHERE slug='first-llm-call'"
            ).fetchone()
        finally:
            con.close()

    def run_candidate(self, code, mode="submit"):
        challenge = self.challenge()
        issued = time.time()
        identity = ExecutionIdentity(
            f"g001-test-{time.time_ns()}",
            1,
            challenge["id"],
            challenge["slug"],
            mode,
            issued,
            issued + 60,
        )
        with patch.object(server.shutil, "which", return_value=None):
            return server.RealRunner().execute(
                code,
                challenge,
                identity,
                ChallengePolicy.from_challenge(challenge),
            )

    def test_canonical_generate_passes_all_submit_cases(self):
        result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    return {'response': llm.generate(user_request)}\n"
        )
        self.assertEqual(result["tests_total"], 4)
        self.assertEqual(result["tests_passed"], 4)
        self.assertEqual(result["score"], 100.0)
        self.assertNotIn("evidence", result)
        self.assertNotIn("Reference run", json.dumps(result))

    def test_compatible_alias_passes(self):
        result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    return {'response': llm.complete(user_request)}\n",
            "run",
        )
        self.assertEqual(result["tests_total"], 2)
        self.assertEqual(result["tests_passed"], 2)
        self.assertEqual(result["score"], 100.0)

    def test_hardcoded_response_and_zero_calls_fail(self):
        result = self.run_candidate(
            "def agent(user_request):\n"
            "    return {'response': 'constant response'}\n"
        )
        self.assertEqual(result["tests_passed"], 0)
        self.assertEqual(result["score"], 0.0)

    def test_wrong_prompt_fails(self):
        result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    return {'response': llm.generate('changed: ' + user_request)}\n"
        )
        self.assertEqual(result["tests_passed"], 0)

    def test_wrong_returned_response_fails(self):
        result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    llm.generate(user_request)\n"
            "    return {'response': 'different response'}\n"
        )
        self.assertEqual(result["tests_passed"], 0)

    def test_multiple_calls_fail(self):
        result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    llm.generate(user_request)\n"
            "    return {'response': llm.generate(user_request)}\n"
        )
        self.assertEqual(result["tests_passed"], 0)

    def test_malformed_and_empty_returns_fail(self):
        for returned in ("[]", "{'response': ''}"):
            with self.subTest(returned=returned):
                result = self.run_candidate(
                    "from platform_sdk import llm\n"
                    "def agent(user_request):\n"
                    f"    return {returned}\n"
                )
                self.assertEqual(result["tests_passed"], 0)

    def test_tool_and_rag_attempts_fail(self):
        tool_result = self.run_candidate(
            "from platform_sdk import llm, tools\n"
            "def agent(user_request):\n"
            "    tools.call('get_customer', customer_id='C123')\n"
            "    return {'response': llm.generate(user_request)}\n"
        )
        self.assertEqual(tool_result["tests_passed"], 0)

        rag_result = self.run_candidate(
            "from platform_sdk import rag\n"
            "def agent(user_request):\n"
            "    rag.search(user_request)\n"
            "    return {'response': 'not from llm'}\n"
        )
        self.assertEqual(rag_result["tests_passed"], 0)

    def test_budget_and_timeout_fail(self):
        budget_result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    for _ in range(20):\n"
            "        llm.generate(user_request)\n"
            "    return {'response': 'unreachable'}\n",
            "run",
        )
        self.assertEqual(budget_result["tests_passed"], 0)

        timeout_result = self.run_candidate(
            "def agent(user_request):\n"
            "    while True:\n"
            "        pass\n",
            "run",
        )
        self.assertEqual(timeout_result["status"], "TIMEOUT")
        self.assertEqual(timeout_result["tests_passed"], 0)

    def test_public_boundary_and_configuration(self):
        challenge = self.challenge()
        config = json.loads(challenge["llm_config"])
        self.assertTrue(config["enabled"])
        self.assertEqual(json.loads(challenge["allowed_tools"]), [])
        public = server.public_challenge(challenge)
        self.assertNotIn("hidden_tests", public)

        result = self.run_candidate(
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    return {'response': llm.generate(user_request)}\n"
        )
        serialized = json.dumps(result)
        self.assertNotIn("Reference run", serialized)
        self.assertNotIn("evidence", result)
        self.assertNotIn("CODEFORGE_EXECUTION_TOKEN", serialized)
        self.assertNotIn("HF_TOKEN", serialized)


if __name__ == "__main__":
    unittest.main()
