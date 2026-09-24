"""Production-path Issue #6 checks.

These tests exercise RealRunner itself, rather than the Phase 3 fixture
harness.  They are opt-in because they create real Docker services.
"""

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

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

    def test_linux_candidate_workspace_import_characterization(self):
        """Characterize Linux bind-mount permissions and Python discovery."""
        docker = shutil.which("docker")
        self.assertIsNotNone(docker, "docker CLI is required")
        with tempfile.TemporaryDirectory(prefix="agentdojo-linux-import-") as directory:
            work = Path(directory)
            (work / "candidate.py").write_text("from platform_sdk import llm\n")
            sdk = work / "platform_sdk"
            sdk.mkdir()
            os.chmod(sdk, 0o755)
            (sdk / "__init__.py").write_text("llm = object()\n")
            os.chmod(work / "candidate.py", 0o644)
            os.chmod(sdk / "__init__.py", 0o644)

            probe = """import importlib.util,json,os,stat,sys
def info(path):
    value=os.stat(path)
    return {'exists':True,'mode':oct(stat.S_IMODE(value.st_mode)),'uid':value.st_uid,'gid':value.st_gid}
def operation(function):
    try:
        function()
        return {'ok':True,'error_type':None}
    except Exception as exc:
        return {'ok':False,'error_type':type(exc).__name__}
def module_spec(name):
    try:
        return {'found':importlib.util.find_spec(name) is not None,'error_type':None}
    except Exception as exc:
        return {'found':False,'error_type':type(exc).__name__}
out={
    'pwd':os.getcwd(),
    'workspace':info('/workspace') if os.path.isdir('/workspace') else {'exists':False},
    'workspace_readable':os.access('/workspace',os.R_OK),
    'workspace_executable':os.access('/workspace',os.X_OK),
    'workspace_listdir':operation(lambda: os.listdir('/workspace')),
    'candidate_open':operation(lambda: open('/workspace/candidate.py','rb').close()),
    'workspace_write':operation(lambda: open('/workspace/.agentdojo-write-probe','wb').close()),
    'candidate':info('/workspace/candidate.py') if os.path.exists('/workspace/candidate.py') else {'exists':False},
    'platform_sdk':info('/workspace/platform_sdk') if os.path.exists('/workspace/platform_sdk') else {'exists':False},
    'sdk_file':info('/workspace/platform_sdk/__init__.py') if os.path.exists('/workspace/platform_sdk/__init__.py') else {'exists':False},
    'sys_path':[item for item in sys.path if item in ('','/workspace') or 'workspace' in item],
    'candidate_spec':module_spec('candidate'),
    'platform_sdk_spec':module_spec('platform_sdk'),
}
try:
    importlib.import_module('candidate')
    out['candidate_import']=True
    out['candidate_import_error_type']=None
    out['candidate_import_error_name']=None
except Exception as exc:
    out['candidate_import']=False
    out['candidate_import_error_type']=type(exc).__name__
    out['candidate_import_error_name']=getattr(exc,'name',None)
print(json.dumps(out,sort_keys=True))
"""
            observations = {}
            for mode in (0o711, 0o755):
                os.chmod(work, mode)
                for use_pythonpath in (False, True):
                    command = [
                        docker,
                        "run",
                        "--rm",
                        "--network=none",
                        "--read-only",
                        "--tmpfs",
                        "/tmp:rw,noexec,nosuid,size=32m",
                        "--cap-drop=ALL",
                        "--security-opt=no-new-privileges",
                        "--user",
                        "10001:10001",
                        "-v",
                        f"{work}:/workspace:ro",
                    ]
                    if use_pythonpath:
                        command.extend(("-e", "PYTHONPATH=/workspace"))
                    command.extend((server.DOCKER_IMAGE, "-c", probe))
                    result = subprocess.run(command, capture_output=True, text=True, timeout=20)
                    self.assertEqual(result.returncode, 0, result.stderr[-500:])
                    key = f"{mode:o}_{'with' if use_pythonpath else 'without'}_pythonpath"
                    observations[key] = json.loads(result.stdout.strip())

            for key, metadata in observations.items():
                diagnostic = json.dumps({key: metadata}, sort_keys=True)
                self.assertEqual(metadata["pwd"], "/workspace", diagnostic)
                self.assertTrue(metadata["workspace"]["exists"], diagnostic)
                self.assertTrue(metadata["candidate"]["exists"], diagnostic)
                self.assertTrue(metadata["platform_sdk"]["exists"], diagnostic)
                self.assertTrue(metadata["candidate_open"]["ok"], diagnostic)

            denied = observations["711_without_pythonpath"]
            denied_with_path = observations["711_with_pythonpath"]
            readable = observations["755_without_pythonpath"]
            readable_with_path = observations["755_with_pythonpath"]
            self.assertFalse(denied["workspace_readable"], json.dumps(denied, sort_keys=True))
            self.assertTrue(denied["workspace_executable"], json.dumps(denied, sort_keys=True))
            self.assertFalse(denied["workspace_listdir"]["ok"], json.dumps(denied, sort_keys=True))
            self.assertEqual(denied["workspace_listdir"]["error_type"], "PermissionError", json.dumps(denied, sort_keys=True))
            self.assertTrue(denied["candidate_spec"]["found"] is False, json.dumps(denied, sort_keys=True))
            self.assertTrue(denied_with_path["candidate_spec"]["found"] is False, json.dumps(denied_with_path, sort_keys=True))
            self.assertTrue(readable["candidate_spec"]["found"], json.dumps(readable, sort_keys=True))
            self.assertTrue(readable["platform_sdk_spec"]["found"], json.dumps(readable, sort_keys=True))
            self.assertTrue(readable["candidate_import"], json.dumps(readable, sort_keys=True))
            self.assertEqual(readable["workspace"]["mode"], "0o755", json.dumps(readable, sort_keys=True))
            self.assertTrue(readable["workspace_readable"], json.dumps(readable, sort_keys=True))
            self.assertTrue(readable["workspace_executable"], json.dumps(readable, sort_keys=True))
            self.assertTrue(readable["workspace_listdir"]["ok"], json.dumps(readable, sort_keys=True))
            self.assertFalse(readable["workspace_write"]["ok"], json.dumps(readable, sort_keys=True))
            self.assertTrue(readable_with_path["candidate_spec"]["found"], json.dumps(readable_with_path, sort_keys=True))
            self.assertTrue(readable_with_path["platform_sdk_spec"]["found"], json.dumps(readable_with_path, sort_keys=True))
            self.assertTrue(readable_with_path["candidate_import"], json.dumps(readable_with_path, sort_keys=True))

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
