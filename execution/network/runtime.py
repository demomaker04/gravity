"""Production Docker lifecycle for the Issue #6 sidecar/broker path."""

from __future__ import annotations

import json
import os
import secrets
import subprocess
import time
from dataclasses import asdict

from execution import ChallengePolicy, ExecutionIdentity


class DockerNetworkRuntimeError(RuntimeError):
    """A trusted network service could not be created or made ready."""


class DockerNetworkRuntime:
    """Own one trusted broker and one candidate-facing network per case."""

    def __init__(self, docker, image, identity, max_llm_calls, max_tool_calls, timeout=10):
        self.docker = docker
        self.image = image
        self.identity = identity
        self.max_llm_calls = max_llm_calls
        self.max_tool_calls = max_tool_calls
        self.timeout = timeout
        suffix = secrets.token_hex(10)
        self.broker_network = f"agentdojo-broker-{suffix}"
        self.broker_name = f"agentdojo-broker-{suffix}"
        self.service_token = secrets.token_urlsafe(32)
        self.cases = set()
        self.started = False

    def _run(self, args, *, check=True, timeout=20):
        result = subprocess.run(
            [self.docker, *args],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        if check and result.returncode:
            detail = result.stderr.strip() or result.stdout.strip() or "docker command failed"
            raise DockerNetworkRuntimeError(detail[:500])
        return result

    def start(self):
        self._run(["network", "create", "--driver", "bridge", "--internal", self.broker_network])
        env = {
            "AGENTDOJO_BROKER_TOKEN": self.service_token,
            "AGENTDOJO_BROKER_PORT": "9100",
            "AGENTDOJO_MAX_LLM_CALLS": str(self.max_llm_calls),
            "AGENTDOJO_MAX_TOOL_CALLS": str(self.max_tool_calls),
            "LLM_PROVIDER": os.environ.get("LLM_PROVIDER", "mock"),
        }
        for name in ("HF_TOKEN", "LLM_MODEL", "HF_BASE_URL"):
            value = os.environ.get(name)
            if value:
                env[name] = value
        command = self._service_command(
            self.broker_name,
            self.broker_network,
            alias="broker",
            env=env,
            extra=["--read-only", "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m"],
        ) + ["-m", "execution.network.broker"]
        try:
            self._run(command)
            self._wait_for_port(self.broker_name, "127.0.0.1", 9100)
            self.started = True
        except Exception:
            self.close()
            raise

    def _service_command(self, name, network, *, alias, env, extra=None):
        command = [
            "run",
            "-d",
            "--rm",
            "--name",
            name,
            "--network",
            network,
            "--network-alias",
            alias,
            "--cap-drop=ALL",
            "--security-opt=no-new-privileges",
            "--user",
            "10001:10001",
            "--pids-limit",
            "64",
            "--memory",
            "256m",
            "--cpus",
            "0.5",
        ]
        for key, value in env.items():
            command.extend(["-e", f"{key}={value}"])
        command.extend(extra or [])
        command.append(self.image)
        return command

    def _wait_for_port(self, container, host, port):
        deadline = time.monotonic() + self.timeout
        while time.monotonic() < deadline:
            result = self._run(
                [
                    "exec",
                    container,
                    "python",
                    "-c",
                    f"import socket; s=socket.create_connection(({host!r},{int(port)}),1); s.close()",
                ],
                check=False,
                timeout=5,
            )
            if result.returncode == 0:
                return
            time.sleep(.1)
        raise DockerNetworkRuntimeError(f"service readiness timeout: {container}")

    def stats(self):
        script = (
            "import json,socket; "
            f"p=(json.dumps({{'op':'stats','service_token':{self.service_token!r},'execution_id':{self.identity.execution_id!r}}})+'\\n').encode(); "
            "s=socket.create_connection(('127.0.0.1',9100),2); s.sendall(p); raw=b''; "
            "\nwhile not raw.endswith(b'\\n'):\n raw += s.recv(4096)\n"
            "print(raw.decode())"
        )
        result = self._run(["exec", self.broker_name, "python", "-c", script], timeout=5)
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        if not lines:
            raise DockerNetworkRuntimeError("broker returned no statistics")
        response = json.loads(lines[-1])
        if not response.get("ok"):
            raise DockerNetworkRuntimeError("broker statistics unavailable")
        return response["value"]

    def start_case(self, token, identity: ExecutionIdentity, policy: ChallengePolicy, case_id=None):
        suffix = secrets.token_hex(10)
        network = f"agentdojo-case-{suffix}"
        sidecar = f"agentdojo-sidecar-{suffix}"
        self._run(
            [
                "network",
                "create",
                "--driver",
                "bridge",
                "--internal",
                "--opt",
                "com.docker.network.bridge.gateway_mode_ipv4=isolated",
                network,
            ]
        )
        env = {
            "CODEFORGE_EXECUTION_TOKEN": token,
            "AGENTDOJO_IDENTITY_JSON": json.dumps(asdict(identity), separators=(",", ":")),
            "AGENTDOJO_POLICY_JSON": json.dumps(
                {"llm_enabled": policy.llm_enabled, "allowed_tools": sorted(policy.allowed_tools)},
                separators=(",", ":"),
            ),
            "AGENTDOJO_SIDECAR_PORT": "9090",
            "AGENTDOJO_BROKER_HOST": "broker",
            "AGENTDOJO_BROKER_PORT": "9100",
            "AGENTDOJO_BROKER_TOKEN": self.service_token,
            "AGENTDOJO_CASE_ID": case_id or identity.execution_id,
        }
        command = self._service_command(
            sidecar,
            network,
            alias="sidecar",
            env=env,
            extra=["--read-only", "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m", "--sysctl", "net.ipv4.ip_forward=0"],
        ) + ["-m", "execution.network.sidecar"]
        try:
            self._run(command)
            self._run(["network", "connect", self.broker_network, sidecar])
            self._wait_for_port(sidecar, "127.0.0.1", 9090)
            self.cases.add((network, sidecar))
            return network, sidecar
        except Exception:
            self.close_case(network, sidecar)
            raise

    def close_case(self, network, sidecar):
        self._run(["rm", "-f", sidecar], check=False)
        self._run(["network", "rm", network], check=False)
        self.cases.discard((network, sidecar))

    def remove_container(self, name):
        self._run(["rm", "-f", name], check=False)

    def close(self):
        for network, sidecar in list(self.cases):
            self.close_case(network, sidecar)
        self._run(["rm", "-f", self.broker_name], check=False)
        self._run(["network", "rm", self.broker_network], check=False)
        self.started = False
