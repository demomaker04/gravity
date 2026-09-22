"""Production-path Issue #6 checks.

These tests exercise RealRunner itself, rather than the Phase 3 fixture
harness.  They are opt-in because they create real Docker services.
"""

import os
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

import server
from execution import ChallengePolicy, ExecutionIdentity


RUN_REAL_DOCKER = os.getenv("RUN_DOCKER_NETWORK_PRODUCTION") == "1"


@unittest.skipUnless(RUN_REAL_DOCKER, "set RUN_DOCKER_NETWORK_PRODUCTION=1 for production Docker checks")
class ProductionSandboxNetworkTests(unittest.TestCase):
    def _identity(self, suffix):
        issued = time.time()
        return ExecutionIdentity(
            f"issue6-production-{suffix}-{time.time_ns()}",
            1,
            1,
            "first-llm-call",
            "run",
            issued,
            issued + 60,
        )

    @staticmethod
    def _challenge():
        return {
            "id": 1,
            "slug": "first-llm-call",
            "entry_point": "agent",
            "entry_signature": "agent(user_request: str) -> dict",
        }

    def test_concurrent_executions_use_independent_production_topologies(self):
        code = (
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    return {'response': llm.generate(user_request)}\n"
        )
        challenge = self._challenge()
        policy = ChallengePolicy(True, frozenset())

        def run(suffix):
            return server.RealRunner().execute(code, challenge, self._identity(suffix), policy)

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(run, ("a", "b")))

        self.assertEqual([item["status"] for item in results], ["COMPLETED", "COMPLETED"])
        self.assertTrue(all(item["tests_passed"] == item["tests_total"] for item in results))
        self.assertEqual(len({item["execution_id"] for item in results}), 2)


if __name__ == "__main__":
    unittest.main()
