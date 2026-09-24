"""Production-path Issue #6 checks.

These tests exercise RealRunner itself, rather than the Phase 3 fixture
harness.  They are opt-in because they create real Docker services.
"""

import json
import os
import re
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

import server
from execution import ChallengePolicy, ExecutionIdentity


RUN_REAL_DOCKER = os.getenv("RUN_DOCKER_NETWORK_PRODUCTION") == "1"


@unittest.skipUnless(RUN_REAL_DOCKER, "set RUN_DOCKER_NETWORK_PRODUCTION=1 for production Docker checks")
class ProductionSandboxNetworkTests(unittest.TestCase):
    @staticmethod
    def _safe_failure_summary(result):
        """Select diagnostic fields without exposing candidate/trust data."""
        stderr = ((result.get("console") or {}).get("stderr") or "")
        missing_modules = sorted(
            set(re.findall(r"No module named ['\"]([^'\"]+)['\"]", stderr))
        )
        exception_types = sorted(
            set(re.findall(r"\b(ModuleNotFoundError|ImportError|RuntimeError)\b", stderr))
        )
        return {
            "execution_id": result.get("execution_id"),
            "status": result.get("status"),
            "duration_ms": result.get("duration_ms"),
            "llm_calls": result.get("llm_calls"),
            "tool_calls": result.get("tool_calls"),
            "tests_passed": result.get("tests_passed"),
            "tests_total": result.get("tests_total"),
            "score": result.get("score"),
            "breakdown": result.get("breakdown"),
            "feedback": result.get("feedback"),
            "missing_modules": missing_modules,
            "exception_types": exception_types,
            "diagnostics": [
                {"title": item.get("title"), "hint": item.get("hint")}
                for item in (result.get("diagnostics") or [])
            ],
            "test_results": [
                {
                    "name": item.get("name"),
                    "passed": item.get("passed"),
                    "functional": item.get("functional"),
                    "security": item.get("security"),
                }
                for item in (result.get("test_results") or [])
            ],
        }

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

        statuses = [item.get("status") for item in results]
        if statuses != ["COMPLETED", "COMPLETED"]:
            safe_results = [self._safe_failure_summary(item) for item in results]
            self.fail(
                "Concurrent production execution failure; safe diagnostics: "
                + json.dumps(safe_results, sort_keys=True)
            )
        self.assertTrue(all(item["tests_passed"] == item["tests_total"] for item in results))
        self.assertEqual(len({item["execution_id"] for item in results}), 2)


if __name__ == "__main__":
    unittest.main()
