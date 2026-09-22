import json
import os
import subprocess
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import server
from execution import ChallengePolicy, ExecutionIdentity


PROVIDER_SECRETS = {
    "HF_TOKEN": "test-hf-secret-do-not-expose",
    "OPENAI_API_KEY": "test-openai-secret-do-not-expose",
    "ANTHROPIC_API_KEY": "test-anthropic-secret-do-not-expose",
    "GOOGLE_API_KEY": "test-google-secret-do-not-expose",
    "AWS_ACCESS_KEY_ID": "test-aws-access-key-do-not-expose",
    "AWS_SECRET_ACCESS_KEY": "test-aws-secret-do-not-expose",
    "AWS_SESSION_TOKEN": "test-aws-session-do-not-expose",
}


class FakeProviderResponse:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    @staticmethod
    def read():
        return b'[{"generated_text":"trusted response"}]'


class ProviderCredentialIsolationTests(unittest.TestCase):
    """Characterize the provider-credential trust boundary without changing production code."""

    @staticmethod
    def challenge():
        return {
            "id": 1,
            "slug": "structured-output",
            "entry_point": "agent",
            "entry_signature": "agent(user_request: str) -> dict",
        }

    @classmethod
    def identity(cls):
        issued_at = time.time()
        return ExecutionIdentity(
            execution_id=f"provider-isolation-{time.time_ns()}",
            user_id=1,
            challenge_id=1,
            challenge_slug="structured-output",
            mode="run",
            issued_at=issued_at,
            expires_at=issued_at + 60,
        )

    @classmethod
    def run_local(cls, code):
        with patch.object(server.shutil, "which", return_value=None):
            return server.RealRunner().execute(
                code,
                cls.challenge(),
                cls.identity(),
                ChallengePolicy(llm_enabled=False, allowed_tools=frozenset()),
            )

    @staticmethod
    def serialized(result):
        return json.dumps(result, sort_keys=True)

    def test_local_candidate_environment_excludes_provider_credentials(self):
        code = """
import os

PROVIDER_NAMES = (
    "HF_TOKEN", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY",
    "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN",
)

def agent(user_request):
    values = set(os.environ.values())
    return {
        "category": "general",
        "priority": "medium",
        "summary": "environment inspected",
        "provider_value_present": any(os.environ.get(name) in values for name in PROVIDER_NAMES),
        "execution_token_present": bool(os.environ.get("CODEFORGE_EXECUTION_TOKEN")),
        "gateway_socket_present": bool(os.environ.get("CODEFORGE_GATEWAY_SOCKET")),
        "input_present": bool(os.environ.get("CF_INPUT")),
    }
"""
        with patch.dict(os.environ, PROVIDER_SECRETS, clear=False):
            result = self.run_local(code)

        self.assertEqual(result["status"], "COMPLETED")
        serialized = self.serialized(result)
        self.assertIn('\\"provider_value_present\\": false', serialized)
        self.assertIn('\\"execution_token_present\\": true', serialized)
        self.assertIn('\\"gateway_socket_present\\": true', serialized)
        self.assertIn('\\"input_present\\": true', serialized)
        for value in PROVIDER_SECRETS.values():
            self.assertNotIn(value, self.serialized(result))

    def test_child_process_does_not_inherit_provider_credentials(self):
        code = """
import json
import os
import subprocess
import sys

child = subprocess.check_output([
    sys.executable, "-c",
    "import json, os; print(json.dumps(list(os.environ.values())))",
], text=True)
child_values = set(json.loads(child))
provider_values = {
    os.environ.get(name) for name in (
        "HF_TOKEN", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY",
        "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN",
    )
}

def agent(user_request):
    return {
        "category": "general",
        "priority": "medium",
        "summary": "child environment inspected",
        "child_provider_value_present": bool(provider_values & child_values),
    }
"""
        with patch.dict(os.environ, PROVIDER_SECRETS, clear=False):
            result = self.run_local(code)

        self.assertEqual(result["status"], "COMPLETED")
        self.assertIn('\\"child_provider_value_present\\": false', self.serialized(result))
        for value in PROVIDER_SECRETS.values():
            self.assertNotIn(value, self.serialized(result))

    def test_generated_sdk_contains_no_provider_credential_value(self):
        captured = {}

        def fake_run(command, **kwargs):
            captured["source"] = Path(kwargs["cwd"], "platform_sdk", "__init__.py").read_text()
            return subprocess.CompletedProcess(command, 0, 'RESULT_JSON:{"category":"general","priority":"medium","summary":"ok"}\n', "")

        with patch.dict(os.environ, PROVIDER_SECRETS, clear=False), \
             patch.object(server.shutil, "which", return_value=None), \
             patch.object(server.subprocess, "run", side_effect=fake_run):
            result = server.RealRunner().execute(
                "def agent(user_request): return {'category':'general','priority':'medium','summary':'ok'}",
                self.challenge(),
                self.identity(),
                ChallengePolicy(False, frozenset()),
            )

        self.assertEqual(result["status"], "COMPLETED")
        for value in PROVIDER_SECRETS.values():
            self.assertNotIn(value, captured["source"])

    def test_workspace_contains_no_provider_secret_or_provider_file(self):
        captured = {}
        original_rmtree = server.shutil.rmtree

        def inspect_before_cleanup(path, *args, **kwargs):
            path = Path(path)
            if path.name.startswith("codeforge-") and path.is_dir() and "gateway" not in path.name:
                captured["files"] = {
                    str(item.relative_to(path)): item.read_text(errors="replace")
                    for item in path.rglob("*")
                    if item.is_file()
                }
            return original_rmtree(path, *args, **kwargs)

        with patch.dict(os.environ, PROVIDER_SECRETS, clear=False), \
             patch.object(server.shutil, "which", return_value=None), \
             patch.object(server.shutil, "rmtree", side_effect=inspect_before_cleanup):
            result = self.run_local(
                "def agent(user_request): return {'category':'general','priority':'medium','summary':'ok'}"
            )

        self.assertEqual(result["status"], "COMPLETED")
        self.assertIn("candidate.py", captured["files"])
        self.assertIn("platform_sdk/__init__.py", captured["files"])
        for relative_path, content in captured["files"].items():
            expected = relative_path in {"candidate.py", "platform_sdk/__init__.py"}
            generated_cache = "/__pycache__/" in f"/{relative_path}/"
            self.assertTrue(expected or generated_cache, relative_path)
            self.assertFalse(relative_path == ".env" or relative_path.endswith("/.env"))
            self.assertNotIn("provider", relative_path.lower())
            for value in PROVIDER_SECRETS.values():
                self.assertNotIn(value, content)

    def test_docker_command_contains_no_provider_credentials(self):
        captured = {}

        class FakeRuntime:
            def __init__(self, *args, **kwargs):
                self.docker = "/usr/local/bin/docker"
            def start(self):
                return None
            def start_case(self, *args):
                return "agentdojo-test-network", "agentdojo-test-sidecar"
            def stats(self):
                return {"llm_calls": 0, "tool_calls": 0, "limit_hit": None}
            def close_case(self, *args):
                return None
            def remove_container(self, *args):
                return None
            def close(self):
                return None

        def fake_run(command, **kwargs):
            captured["command"] = command
            captured["env"] = kwargs["env"]
            return subprocess.CompletedProcess(command, 0, 'RESULT_JSON:{"category":"general","priority":"medium","summary":"ok"}\n', "")

        with patch.dict(os.environ, PROVIDER_SECRETS, clear=False), \
             patch.object(server.shutil, "which", return_value="/usr/local/bin/docker"), \
             patch.object(server, "DockerNetworkRuntime", FakeRuntime), \
             patch.object(server.subprocess, "run", side_effect=fake_run):
            result = server.RealRunner().execute(
                "def agent(user_request): return {'category':'general','priority':'medium','summary':'ok'}",
                self.challenge(),
                self.identity(),
                ChallengePolicy(False, frozenset()),
            )

        serialized_command = json.dumps(captured["command"])
        serialized_env = json.dumps(captured["env"])
        self.assertEqual(result["status"], "COMPLETED")
        for name, value in PROVIDER_SECRETS.items():
            self.assertNotIn(name, serialized_command)
            self.assertNotIn(value, serialized_command)
            self.assertNotIn(name, serialized_env)
            self.assertNotIn(value, serialized_env)
        self.assertNotIn("--env-file", captured["command"])

    def test_backend_huggingface_provider_can_read_token(self):
        with patch.dict(os.environ, {"HF_TOKEN": PROVIDER_SECRETS["HF_TOKEN"]}, clear=False), \
             patch.object(server.urllib.request, "urlopen", return_value=FakeProviderResponse()) as urlopen:
            response = server.HuggingFaceProvider().generate("hello", max_tokens=12)

        self.assertEqual(response, "trusted response")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer " + PROVIDER_SECRETS["HF_TOKEN"])
        self.assertNotIn(PROVIDER_SECRETS["HF_TOKEN"], request.data.decode())


if __name__ == "__main__":
    unittest.main()
