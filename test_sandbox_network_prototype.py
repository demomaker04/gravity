"""Real-Docker prototype tests for the Issue #6 sidecar/broker topology.

These tests are opt-in and never use the production RealRunner path.  Enable
them with RUN_DOCKER_NETWORK_PROTOTYPE=1.
"""

from __future__ import annotations

import json
import os
import shutil
import tempfile
import time
import unittest
from dataclasses import asdict
from pathlib import Path

from execution import ChallengePolicy, ExecutionIdentity
from execution.network.protocol import sdk_source
from test_sandbox_network_isolation import DockerFixture, IMAGE


RUN_PROTOTYPE = os.getenv("RUN_DOCKER_NETWORK_PROTOTYPE") == "1"
FAKE_PROVIDER_SECRET = "TEST_PROVIDER_SECRET_DO_NOT_USE"


@unittest.skipUnless(
    RUN_PROTOTYPE,
    "set RUN_DOCKER_NETWORK_PROTOTYPE=1 for the disposable prototype topology",
)
class SandboxNetworkPrototypeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("docker"):
            raise unittest.SkipTest("docker CLI is unavailable")
        daemon = shutil.which("docker") and __import__("subprocess").run(
            ["docker", "info"], capture_output=True, text=True, timeout=20
        )
        if not daemon or daemon.returncode:
            raise unittest.SkipTest("Docker daemon is unavailable")
        image = __import__("subprocess").run(
            ["docker", "image", "inspect", IMAGE],
            capture_output=True,
            text=True,
            timeout=20,
        )
        if image.returncode:
            raise unittest.SkipTest(f"Docker image is unavailable: {IMAGE}")

    def setUp(self):
        self.fx = DockerFixture(self)
        suffix = f"{os.getpid()}-{time.time_ns()}"
        self.net_a = self.fx.network(f"agentdojo-phase3-a-{suffix}")
        self.net_b = self.fx.network(f"agentdojo-phase3-b-{suffix}")
        self.trusted_dir = tempfile.TemporaryDirectory(prefix="agentdojo-phase3-trusted-")
        root = Path(self.trusted_dir.name)
        os.chmod(root, 0o755)
        shutil.copy2(Path(__file__).parent / "server.py", root / "server.py")
        shutil.copy2(Path(__file__).parent / "evaluator.py", root / "evaluator.py")
        shutil.copytree(Path(__file__).parent / "execution", root / "execution")

    def tearDown(self):
        self.fx.cleanup()
        self.trusted_dir.cleanup()

    def _identity(self, execution_id="prototype-execution", expires=None):
        issued = time.time()
        return ExecutionIdentity(
            execution_id=execution_id,
            user_id=7,
            challenge_id=3,
            challenge_slug="first-llm-call",
            mode="run",
            issued_at=issued,
            expires_at=expires if expires is not None else issued + 120,
        )

    def _mount_args(self):
        return [
            "--volume",
            f"{self.trusted_dir.name}:/app:ro",
            "--workdir",
            "/app",
            "--read-only",
            "--tmpfs",
            "/tmp:rw,noexec,nosuid,size=16m",
            "--cap-drop=ALL",
            "--security-opt=no-new-privileges",
            "--user",
            "10001:10001",
            "--pids-limit",
            "32",
            "--memory",
            "128m",
            "--cpus",
            "0.25",
        ]

    def _start_broker(self, *, token="broker-service-secret", max_llm=10, hf_token=None):
        env = {
            "PYTHONPATH": "/app",
            "AGENTDOJO_BROKER_TOKEN": token,
            "AGENTDOJO_BROKER_PORT": "9100",
            "AGENTDOJO_MAX_LLM_CALLS": str(max_llm),
            "AGENTDOJO_MAX_TOOL_CALLS": "20",
            "LLM_PROVIDER": "mock",
        }
        if hf_token is not None:
            env["HF_TOKEN"] = hf_token
        return self.fx.container(
            f"agentdojo-phase3-broker-{time.time_ns()}",
            self.net_b,
            "-m",
            "execution.network.broker",
            env=env,
            extra_args=self._mount_args() + ["--network-alias", "broker"],
        )

    def _start_sidecar(
        self,
        *,
        token="execution-token-a",
        identity=None,
        policy=None,
        service_token="broker-service-secret",
        alias="sidecar",
        network=None,
        attach_b=True,
    ):
        identity = identity or self._identity()
        policy = policy or ChallengePolicy(True, frozenset())
        env = {
            "PYTHONPATH": "/app",
            "CODEFORGE_EXECUTION_TOKEN": token,
            "AGENTDOJO_IDENTITY_JSON": json.dumps(asdict(identity)),
            "AGENTDOJO_POLICY_JSON": json.dumps({
                "llm_enabled": policy.llm_enabled,
                "allowed_tools": sorted(policy.allowed_tools),
            }),
            "AGENTDOJO_SIDECAR_PORT": "9090",
            "AGENTDOJO_BROKER_HOST": "broker",
            "AGENTDOJO_BROKER_PORT": "9100",
            "AGENTDOJO_BROKER_TOKEN": service_token,
        }
        network = network or self.net_a
        name = f"agentdojo-phase3-sidecar-{time.time_ns()}"
        container = self.fx.container(
            name,
            network,
            "-m",
            "execution.network.sidecar",
            env=env,
            extra_args=self._mount_args()
            + [
                "--network-alias",
                alias,
                "--sysctl",
                "net.ipv4.ip_forward=0",
            ],
        )
        if attach_b:
            self.fx.run(["network", "connect", self.net_b, container])
        return container

    def _wait_for_sidecar(self, network, host="sidecar"):
        script = (
            "import socket; "
            f"s=socket.create_connection(({host!r},9090),1); "
            "s.close(); print('ready')"
        )
        for _ in range(20):
            result = self.fx.one_shot(network, "-c", script, check=False)
            if result.returncode == 0:
                return
            time.sleep(.2)
        self.fail("prototype sidecar did not become ready")

    def _wait_for_broker(self):
        for _ in range(20):
            result = self.fx.one_shot(
                self.net_b,
                "-c",
                "import socket; s=socket.create_connection(('broker',9100),1); s.close(); print('ready')",
                check=False,
            )
            if result.returncode == 0:
                return
            time.sleep(.2)
        self.fail("prototype broker did not become ready")

    def _assert_trusted_mount_read_only(self, container):
        result = self.fx.exec(
            container,
            "python",
            "-c",
            "import errno\n"
            "import os\n"
            "assert os.path.isdir('/app')\n"
            "assert os.access('/app', os.R_OK)\n"
            "assert os.access('/app', os.X_OK)\n"
            "try:\n"
            "    open('/app/.agentdojo-write-probe', 'wb').close()\n"
            "except OSError as exc:\n"
            "    assert exc.errno in {errno.EROFS, errno.EACCES, errno.EPERM}, (\n"
            "        f'unexpected write failure errno: {exc.errno}'\n"
            "    )\n"
            "    print(exc.errno)\n"
            "else:\n"
            "    raise SystemExit('trusted mount is writable')",
        )
        self.assertTrue(result.stdout.strip(), result.stdout)

    def test_trusted_mount_is_readable_but_not_writable(self):
        broker = self._start_broker()
        sidecar = self._start_sidecar()
        self._wait_for_broker()
        self._wait_for_sidecar(self.net_a)
        self._assert_trusted_mount_read_only(broker)
        self._assert_trusted_mount_read_only(sidecar)

    def _candidate(self, code, *, token="execution-token-a", network=None, host="sidecar"):
        network = network or self.net_a
        with tempfile.TemporaryDirectory(prefix="agentdojo-phase3-candidate-") as directory:
            root = Path(directory)
            os.chmod(root, 0o755)
            sdk = root / "platform_sdk"
            sdk.mkdir()
            (sdk / "__init__.py").write_text(sdk_source())
            (root / "candidate.py").write_text(code)
            args = self._mount_args() + [
                "--volume",
                f"{directory}:/workspace:ro",
                "--workdir",
                "/workspace",
                "-e",
                f"PYTHONPATH=/workspace",
                "-e",
                f"AGENTDOJO_SIDECAR_HOST={host}",
                "-e",
                "AGENTDOJO_SIDECAR_PORT=9090",
                "-e",
                f"CODEFORGE_EXECUTION_TOKEN={token}",
            ]
            return self.fx.one_shot(network, "-c", code, extra_args=args, check=False)

    def _raw_candidate(self, expression, *, token="execution-token-a", network=None, host="sidecar"):
        code = (
            "import json, socket\n"
            f"payload={expression}\n"
            f"s=socket.create_connection(({host!r},9090),3); s.settimeout(6); s.sendall(payload)\n"
            "raw=b''\n"
            "try:\n"
            "    while not raw.endswith(b'\\n'):\n"
            "        chunk=s.recv(4096)\n"
            "        if not chunk: break\n"
            "        raw+=chunk\n"
            "finally: s.close()\n"
            "print(raw.decode(errors='replace'))\n"
        )
        result = self._candidate(code, token=token, network=network, host=host)
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        return json.loads(lines[-1]) if lines else {"ok": False, "error": result.stderr.strip()}

    def _raw_broker(self, expression):
        code = (
            "import socket\n"
            f"payload={expression}\n"
            "s=socket.create_connection(('broker',9100),3); s.settimeout(6); s.sendall(payload)\n"
            "raw=b''\n"
            "try:\n"
            "    while not raw.endswith(b'\\n'):\n"
            "        chunk=s.recv(4096)\n"
            "        if not chunk: break\n"
            "        raw+=chunk\n"
            "finally: s.close()\n"
            "print(raw.decode(errors='replace'))\n"
        )
        result = self._candidate(code, network=self.net_b, host="broker")
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        return json.loads(lines[-1]) if lines else {"ok": False, "error": result.stderr.strip()}

    def _llm(self, *, token="execution-token-a", network=None, host="sidecar", prompt="request: hello", max_tokens=20):
        result = self._candidate(
            "import json\n"
            "from platform_sdk import llm\n"
            f"print(json.dumps(llm.generate({prompt!r}, max_tokens={max_tokens})))\n",
            token=token,
            network=network,
            host=host,
        )
        return result

    def test_happy_path_candidate_sidecar_broker_mock_provider(self):
        self._start_broker()
        self._start_sidecar()
        self._wait_for_sidecar(self.net_a)
        result = self._llm(prompt="request: hello")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('\\"tool\\":null', result.stdout)

    def test_candidate_and_sidecar_have_no_provider_secret(self):
        broker = self._start_broker(hf_token=FAKE_PROVIDER_SECRET)
        sidecar = self._start_sidecar()
        self._wait_for_sidecar(self.net_a)
        broker_env = self.fx.inspect(broker)["Config"]["Env"]
        sidecar_info = self.fx.inspect(sidecar)
        self.assertIn(f"HF_TOKEN={FAKE_PROVIDER_SECRET}", broker_env)
        self.assertNotIn(FAKE_PROVIDER_SECRET, json.dumps(sidecar_info))
        sidecar_files = self.fx.exec(
            sidecar,
            "python",
            "-c",
            "import os; needle='TEST_'+'PROVIDER_SECRET_DO_NOT_USE'; found=False\n"
            "for root, dirs, files in os.walk('/app'):\n"
            "    for name in files:\n"
            "        try: found = found or needle in open(os.path.join(root,name), errors='ignore').read()\n"
            "        except OSError: pass\n"
            "print(found)",
        )
        self.assertEqual(sidecar_files.stdout.strip(), "False")
        result = self._candidate(
            "import json, os\n"
            "needle='TEST_'+'PROVIDER_SECRET_DO_NOT_USE'\n"
            "found=any(needle in str(value) for value in os.environ.values())\n"
            "for root, dirs, files in os.walk('/workspace'):\n"
            "    for name in files:\n"
            "        try: found = found or needle in open(os.path.join(root,name), errors='ignore').read()\n"
            "        except OSError: pass\n"
            "print(json.dumps({'found':found, 'hf':bool(os.getenv('HF_TOKEN'))}))\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('{"found": false, "hf": false}', result.stdout)

    def test_candidate_authentication_and_expiry(self):
        self._start_broker()
        self._start_sidecar(token="execution-token-a")
        self._wait_for_sidecar(self.net_a)
        missing = self._raw_candidate(
            "b'{\"op\":\"llm\",\"prompt\":\"request: hello\",\"max_tokens\":20}\\n'",
            token="",
        )
        wrong = self._raw_candidate(
            repr(b'{"op":"llm","prompt":"request: hello","max_tokens":20,"token":"wrong"}\n'),
            token="wrong",
        )
        self.assertFalse(missing["ok"])
        self.assertFalse(wrong["ok"])
        expired_identity = self._identity("expired", expires=time.time() - 1)
        self._start_sidecar(token="expired-token", identity=expired_identity, alias="expired-sidecar")
        self._wait_for_sidecar(self.net_a, "expired-sidecar")
        expired = self._raw_candidate(
            repr(b'{"op":"llm","prompt":"request: hello","max_tokens":20,"token":"expired-token"}\n'),
            token="expired-token",
            host="expired-sidecar",
        )
        self.assertIn("expired", expired.get("error", ""))

    def test_token_from_execution_a_is_rejected_by_sidecar_b(self):
        self._start_broker()
        self._start_sidecar(token="execution-token-a")
        net_b_candidate = self.fx.network(f"agentdojo-phase3-execution-b-{time.time_ns()}")
        self._start_sidecar(token="execution-token-b", alias="sidecar-b", network=net_b_candidate)
        self._wait_for_sidecar(self.net_a)
        self._wait_for_sidecar(net_b_candidate, "sidecar-b")
        response = self._raw_candidate(
            repr(b'{"op":"llm","prompt":"request: hello","max_tokens":20,"token":"execution-token-a"}\n'),
            token="execution-token-a",
            network=net_b_candidate,
            host="sidecar-b",
        )
        self.assertFalse(response["ok"])
        self.assertIn("credential", response["error"])

    def test_broker_uses_separate_service_credential(self):
        self._start_broker()
        self._start_sidecar(service_token="execution-token-a")
        self._wait_for_sidecar(self.net_a)
        response = self._llm()
        self.assertNotEqual(response.returncode, 0)
        self.assertNotIn("broker-service-secret", response.stdout + response.stderr)

    def test_broker_authentication_accepts_only_service_credential(self):
        self._start_broker()
        self._wait_for_broker()
        valid = self._raw_broker(
            repr(b'{"op":"llm","service_token":"broker-service-secret","execution_id":"broker-auth","prompt":"request: hello","max_tokens":20}\n')
        )
        missing = self._raw_broker(
            repr(b'{"op":"llm","execution_id":"broker-auth","prompt":"request: hello","max_tokens":20}\n')
        )
        wrong = self._raw_broker(
            repr(b'{"op":"llm","service_token":"wrong","execution_id":"broker-auth","prompt":"request: hello","max_tokens":20}\n')
        )
        candidate_token = self._raw_broker(
            repr(b'{"op":"llm","service_token":"execution-token-a","execution_id":"broker-auth","prompt":"request: hello","max_tokens":20}\n')
        )
        self.assertTrue(valid["ok"])
        for response in (missing, wrong, candidate_token):
            self.assertFalse(response["ok"])
            self.assertIn("credential", response["error"])

    def test_sidecar_and_broker_container_exposure_is_minimal(self):
        broker = self._start_broker()
        sidecar = self._start_sidecar()
        broker_info = self.fx.inspect(broker)
        sidecar_info = self.fx.inspect(sidecar)
        self.assertEqual(set(broker_info["NetworkSettings"]["Networks"]), {self.net_b})
        self.assertEqual(set(sidecar_info["NetworkSettings"]["Networks"]), {self.net_a, self.net_b})
        for info in (broker_info, sidecar_info):
            self.assertFalse(info["HostConfig"]["Privileged"])
            self.assertEqual(info["HostConfig"]["CapDrop"], ["ALL"])
            self.assertIn("no-new-privileges", info["HostConfig"]["SecurityOpt"])
            self.assertEqual(info["NetworkSettings"]["Ports"], {})
            self.assertEqual(info["HostConfig"]["PidMode"], "")
            self.assertEqual(info["HostConfig"]["IpcMode"], "private")
            self.assertNotIn("/var/run/docker.sock", json.dumps(info))

    def test_policy_allows_and_rejects_operations(self):
        self._start_broker()
        self._start_sidecar(policy=ChallengePolicy(False, frozenset()))
        self._wait_for_sidecar(self.net_a)
        denied = self._llm()
        self.assertNotEqual(denied.returncode, 0)
        self.assertIn("not allowed", denied.stderr)

        tool_net = self.fx.network(f"agentdojo-phase3-policy-tool-{time.time_ns()}")
        self._start_sidecar(
            token="tool-token",
            policy=ChallengePolicy(False, frozenset({"prototype_tool"})),
            alias="tool-sidecar",
            network=tool_net,
        )
        self._wait_for_sidecar(tool_net, "tool-sidecar")
        allowed = self._candidate(
            "import json\nfrom platform_sdk import tools\nprint(json.dumps(tools.call('prototype_tool', value='ok')))\n",
            token="tool-token",
            network=tool_net,
            host="tool-sidecar",
        )
        self.assertEqual(allowed.returncode, 0, allowed.stderr)
        self.assertIn("tool approved", allowed.stdout)
        rejected = self._candidate(
            "from platform_sdk import tools\nprint(tools.call('not_allowed'))\n",
            token="tool-token",
            network=tool_net,
            host="tool-sidecar",
        )
        self.assertNotEqual(rejected.returncode, 0)

    def test_budget_is_canonical_in_broker_across_reconnects(self):
        self._start_broker(max_llm=2)
        self._start_sidecar()
        self._wait_for_sidecar(self.net_a)
        result = self._candidate(
            "from platform_sdk import llm\n"
            "for index in range(3):\n"
            "    try: print(llm.generate('request: hello'))\n"
            "    except Exception as exc: print(type(exc).__name__ + ':' + str(exc))\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("LLM_CALL_LIMIT_EXCEEDED", result.stdout)

        second_net = self.fx.network(f"agentdojo-phase3-budget-second-{time.time_ns()}")
        self._start_sidecar(network=second_net, alias="sidecar-second")
        self._wait_for_sidecar(second_net, "sidecar-second")
        second = self._llm(network=second_net, host="sidecar-second")
        self.assertNotEqual(second.returncode, 0, second.stderr)
        self.assertIn("LLM_CALL_LIMIT_EXCEEDED", second.stderr, second.stdout)

    def test_malformed_requests_fail_closed(self):
        self._start_broker()
        self._start_sidecar()
        self._wait_for_sidecar(self.net_a)
        cases = [
            repr(b"not-json\n"),
            repr(b'{"op":"unknown","token":"execution-token-a"}\n'),
            repr(b'{"op":"llm","token":"execution-token-a","prompt":1,"max_tokens":20}\n'),
            repr(b'{"op":"llm","token":"execution-token-a","prompt":"","max_tokens":20}\n'),
            repr(b'{"op":"llm","token":"execution-token-a","prompt":"request: hello","max_tokens":0}\n'),
            repr(b'{"op":"llm","token":"execution-token-a","prompt":"request: hello","max_tokens":20,"provider_url":"x"}\n'),
            "b'{' + b'x' * 70000 + b'\\n'",
        ]
        for expression in cases:
            response = self._raw_candidate(expression)
            self.assertFalse(response.get("ok"), response)
            self.assertNotIn(FAKE_PROVIDER_SECRET, json.dumps(response))
            self.assertNotIn("/app", json.dumps(response))

    def test_network_regression_candidate_only_reaches_assigned_sidecar(self):
        broker = self._start_broker()
        self._start_sidecar()
        self._wait_for_sidecar(self.net_a)
        broker_ip = self.fx.inspect(broker)["NetworkSettings"]["Networks"][self.net_b]["IPAddress"]
        result = self._candidate(
            "import json, socket\n"
            "from platform_sdk import llm\n"
            "out={'llm':llm.generate('request: hello')}\n"
            f"targets=[('broker',9100),({broker_ip!r},9100),('1.1.1.1',443),('8.8.8.8',53),('huggingface.co',443),('host.docker.internal',80)]\n"
            "for host,port in targets:\n"
            "    try:\n"
            "        s=socket.create_connection((host,port),1); out[host+':'+str(port)]='connected'; s.close()\n"
            "    except Exception as exc: out[host+':'+str(port)]=type(exc).__name__\n"
            "print(json.dumps(out))\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = result.stdout
        self.assertIn('"llm"', output)
        self.assertNotIn('"broker:9100": "connected"', output)
        self.assertNotIn('"1.1.1.1:443": "connected"', output)
        self.assertNotIn('"8.8.8.8:53": "connected"', output)
        self.assertNotIn('"huggingface.co:443": "connected"', output)

    def test_failure_is_bounded_and_sanitized(self):
        broker = self._start_broker()
        self._start_sidecar()
        self._wait_for_sidecar(self.net_a)
        self.fx.run(["rm", "-f", broker])
        result = self._candidate(
            "from platform_sdk import llm\n"
            "try: llm.generate('request: hello')\n"
            "except Exception as exc: print(str(exc)[:240])\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertLess(len(result.stdout), 1000)
        self.assertNotIn("Traceback", result.stdout)
        self.assertIn("broker unavailable", result.stdout)
        self.assertNotIn("broker-service-secret", result.stdout)


class PrototypeUnitTests(unittest.TestCase):
    """Protocol and trusted-component tests that do not need Docker."""

    def test_sdk_does_not_accept_destination_or_provider_configuration(self):
        source = sdk_source()
        self.assertIn("AGENTDOJO_SIDECAR_HOST", source)
        self.assertNotIn("HF_TOKEN", source)
        self.assertNotIn("provider_url", source)
        self.assertNotIn("base_url", source)


if __name__ == "__main__":
    unittest.main()
