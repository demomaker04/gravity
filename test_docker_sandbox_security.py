"""Issue #5 Docker sandbox security characterization tests.

These tests intentionally describe the hardened Docker contract before the
production runner is changed.  The command assertions intercept the active
RealRunner path; they do not inspect source text and do not require Docker.
"""

import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import server
from execution import ChallengePolicy, ExecutionIdentity


class DockerSandboxSecurityTests(unittest.TestCase):
    """Characterize the effective RealRunner Docker invocation."""

    def challenge(self):
        return {
            "id": 1,
            "slug": "structured-output",
            "entry_point": "agent",
            "entry_signature": "agent(user_request: str) -> dict",
        }

    def identity(self):
        issued_at = time.time()
        return ExecutionIdentity(
            execution_id=f"docker-security-{time.time_ns()}",
            user_id=1,
            challenge_id=1,
            challenge_slug="structured-output",
            mode="run",
            issued_at=issued_at,
            expires_at=issued_at + 60,
        )

    @staticmethod
    def candidate():
        return "def agent(user_request): return {'ok': True}\n"

    def invoke_docker(self, fake_run=None, code=None):
        captured = {}

        def fake_gateway_start(gateway):
            # The command-construction tests do not need a live AF_UNIX
            # listener.  Create the socket-path entry so mount assertions
            # still characterize the active runner's layout.
            Path(gateway.socket_path).touch()

        def record_run(command, **kwargs):
            captured["command"] = command
            captured["kwargs"] = kwargs
            if fake_run:
                return fake_run(command, **kwargs)
            return subprocess.CompletedProcess(
                command,
                0,
                'RESULT_JSON:{"category":"general","priority":"medium","summary":"ok"}\n',
                "",
            )

        with patch.object(server.shutil, "which", return_value="/usr/bin/docker"), \
             patch.object(server.ExecutionGateway, "start", autospec=True, side_effect=fake_gateway_start), \
             patch.object(server.subprocess, "run", side_effect=record_run):
            result = server.RealRunner().execute(
                code or self.candidate(),
                self.challenge(),
                self.identity(),
                ChallengePolicy(False, frozenset()),
            )
        self.assertEqual(result["status"], "COMPLETED")
        return captured

    @staticmethod
    def docker_env_arguments(command):
        """Return only environment values explicitly passed to docker run."""
        values = {}
        index = 0
        while index < len(command):
            argument = command[index]
            if argument in {"-e", "--env"}:
                index += 1
                value = command[index]
                name, separator, content = value.partition("=")
                values[name] = content if separator else None
            elif argument.startswith("--env="):
                value = argument[len("--env="):]
                name, separator, content = value.partition("=")
                values[name] = content if separator else None
            index += 1
        return values

    @staticmethod
    def mount(command, destination):
        for index, argument in enumerate(command):
            if argument in {"-v", "--volume"}:
                value = command[index + 1]
                if f":{destination}:" in value or value.endswith(f":{destination}"):
                    return value
        return None

    def test_existing_sandbox_controls_and_dangerous_flags(self):
        command = self.invoke_docker()["command"]

        for expected in (
            "--rm",
            "--network=none",
            "--cpus=0.5",
            "--memory=512m",
            "--pids-limit=64",
            "--read-only",
        ):
            self.assertIn(expected, command)
        self.assertIn("--tmpfs", command)
        self.assertIn("/tmp:rw,noexec,nosuid,size=32m", command)

        for forbidden in (
            "--privileged",
            "--pid=host",
            "--ipc=host",
            "--uts=host",
            "--network=host",
        ):
            self.assertNotIn(forbidden, command)
        self.assertFalse(any(argument.startswith("--device") for argument in command))
        self.assertNotIn("/var/run/docker.sock", command)

    def test_cap_drop_all_is_explicit(self):
        command = self.invoke_docker()["command"]
        self.assertIn("--cap-drop=ALL", command)

    def test_no_new_privileges_is_explicit(self):
        command = self.invoke_docker()["command"]
        self.assertIn("--security-opt=no-new-privileges", command)

    def test_non_root_user_is_explicit(self):
        command = self.invoke_docker()["command"]
        self.assertIn("--user", command)
        user_value = command[command.index("--user") + 1]
        uid, separator, gid = user_value.partition(":")
        self.assertEqual(uid, "10001")
        self.assertTrue(separator and gid, "Dockerfile does not define an explicit GID; command must make it explicit")

    def test_container_environment_is_explicitly_propagated(self):
        captured = self.invoke_docker()
        command = captured["command"]
        container_env = self.docker_env_arguments(command)
        cli_env = captured["kwargs"]["env"]

        # This deliberately distinguishes Docker's -e/--env arguments from
        # env= passed to subprocess.run for the Docker CLI itself.
        self.assertIn("CF_INPUT", container_env)
        self.assertIn("CODEFORGE_GATEWAY_SOCKET", container_env)
        self.assertIn("CODEFORGE_EXECUTION_TOKEN", container_env)
        self.assertEqual(container_env["CODEFORGE_GATEWAY_SOCKET"], "/run/codeforge/gateway.sock")
        self.assertEqual(container_env["PYTHONDONTWRITEBYTECODE"], "1")
        self.assertIn("CF_INPUT", cli_env)
        self.assertIn("CODEFORGE_GATEWAY_SOCKET", cli_env)
        self.assertIn("CODEFORGE_EXECUTION_TOKEN", cli_env)

    def test_cf_input_is_one_argument_with_shell_metacharacters(self):
        special_input = 'space "quote"\n$(not-a-command); still-data'
        with patch.object(server, "STRUCTURED_VISIBLE_CASES", [{"input": special_input}]):
            captured = self.invoke_docker()

        container_env = self.docker_env_arguments(captured["command"])
        self.assertEqual(container_env["CF_INPUT"], special_input)

    def test_provider_credentials_are_not_propagated_to_container(self):
        secrets = {
            "HF_TOKEN": "test-hf-secret",
            "OPENAI_API_KEY": "test-openai-secret",
        }
        with patch.dict(os.environ, secrets, clear=False):
            captured = self.invoke_docker()

        command = captured["command"]
        container_env = self.docker_env_arguments(command)
        serialized_command = " ".join(command)
        for name, value in secrets.items():
            self.assertNotIn(name, container_env)
            self.assertNotIn(name, serialized_command)
            self.assertNotIn(value, serialized_command)
        self.assertNotIn("--env-file", command)

    def test_workspace_mount_contains_candidate_and_sdk_and_is_read_only(self):
        observed = {}

        def inspect_run(command, **kwargs):
            workspace_mount = self.mount(command, "/workspace")
            source = Path(workspace_mount.split(":", 1)[0])
            observed["mount"] = workspace_mount
            observed["candidate"] = (source / "candidate.py").exists()
            observed["sdk"] = (source / "platform_sdk").is_dir()
            observed["sdk_init"] = (source / "platform_sdk" / "__init__.py").exists()
            return subprocess.CompletedProcess(
                command,
                0,
                'RESULT_JSON:{"category":"general","priority":"medium","summary":"ok"}\n',
                "",
            )

        self.invoke_docker(fake_run=inspect_run)
        workspace_mount = observed["mount"]
        self.assertIsNotNone(workspace_mount)
        self.assertTrue(workspace_mount.endswith(":/workspace:ro"))
        self.assertTrue(observed["candidate"])
        self.assertTrue(observed["sdk"])
        self.assertTrue(observed["sdk_init"])

    def test_gateway_mount_is_currently_entire_directory_rw(self):
        observed = {}

        def inspect_run(command, **kwargs):
            gateway_mount = self.mount(command, "/run/codeforge")
            source = Path(gateway_mount.split(":", 1)[0])
            observed["mount"] = gateway_mount
            observed["socket"] = (source / "gateway.sock").exists()
            return subprocess.CompletedProcess(
                command,
                0,
                'RESULT_JSON:{"category":"general","priority":"medium","summary":"ok"}\n',
                "",
            )

        self.invoke_docker(fake_run=inspect_run)
        gateway_mount = observed["mount"]
        self.assertIsNotNone(gateway_mount)
        self.assertTrue(gateway_mount.endswith(":/run/codeforge:rw"))
        self.assertTrue(observed["socket"])

    def test_host_temp_directories_are_restrictive(self):
        captured_modes = {}

        def inspect_run(command, **kwargs):
            workspace = Path(kwargs["cwd"])
            gateway_mount = self.mount(command, "/run/codeforge")
            gateway = Path(gateway_mount.split(":", 1)[0])
            captured_modes["workspace"] = workspace.stat().st_mode & 0o777
            captured_modes["gateway"] = gateway.stat().st_mode & 0o777
            captured_modes["candidate"] = (workspace / "candidate.py").exists()
            captured_modes["candidate_mode"] = (workspace / "candidate.py").stat().st_mode & 0o777
            captured_modes["sdk"] = (workspace / "platform_sdk").stat().st_mode & 0o777
            captured_modes["sdk_init"] = (workspace / "platform_sdk" / "__init__.py").stat().st_mode & 0o777
            captured_modes["socket"] = (gateway / "gateway.sock").exists()
            captured_modes["socket_mode"] = (gateway / "gateway.sock").stat().st_mode & 0o777
            return subprocess.CompletedProcess(
                command,
                0,
                'RESULT_JSON:{"category":"general","priority":"medium","summary":"ok"}\n',
                "",
            )

        self.invoke_docker(fake_run=inspect_run)
        self.assertEqual(captured_modes["workspace"], 0o711)
        self.assertEqual(captured_modes["gateway"], 0o711)

        # File modes depend on the host umask; directory traversal is the
        # invariant that must be validated with a real UID 10001 container.
        self.assertTrue(captured_modes["candidate"])
        self.assertEqual(captured_modes["candidate_mode"], 0o644)
        self.assertEqual(captured_modes["sdk"], 0o755)
        self.assertEqual(captured_modes["sdk_init"], 0o644)
        self.assertTrue(captured_modes["socket"])
        self.assertEqual(captured_modes["socket_mode"], 0o622)


class DockerSandboxIntegrationTests(unittest.TestCase):
    """Safe real-Docker probes; skipped when Docker/daemon/image is absent."""

    @classmethod
    def setUpClass(cls):
        cls.docker = shutil.which("docker")
        cls.available = False
        if cls.docker:
            probe = subprocess.run(
                [cls.docker, "image", "inspect", server.DOCKER_IMAGE],
                capture_output=True,
                text=True,
                timeout=5,
            )
            cls.available = probe.returncode == 0

    def test_image_is_non_root_and_does_not_expose_docker_socket(self):
        if not self.available or os.getenv("RUN_DOCKER_SECURITY_INTEGRATION") != "1":
            self.skipTest("Docker integration disabled, unavailable, or image is absent")
        # Opt-in only: this remains a harmless identity/mount probe.
        result = subprocess.run(
            [
                self.docker,
                "run",
                "--rm",
                server.DOCKER_IMAGE,
                "-c",
                "import os; print(os.getuid()); print(os.path.exists('/var/run/docker.sock'))",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("False", result.stdout)
        self.assertNotIn("0\n", result.stdout)


if __name__ == "__main__":
    unittest.main()
