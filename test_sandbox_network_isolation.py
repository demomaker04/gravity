"""Issue #6 network-isolation characterization and security tests.

Real Docker tests are opt-in because they create disposable containers and
networks.  Enable them with RUN_DOCKER_NETWORK_ISOLATION=1.

This module intentionally does not change the production runner.  The
Phase-3 architecture tests remain explicitly skipped until the sidecar and
portable gateway transport exist.
"""

from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock


IMAGE = os.getenv("SANDBOX_IMAGE", "codeforge-sandbox:latest")
RUN_REAL_DOCKER = os.getenv("RUN_DOCKER_NETWORK_ISOLATION") == "1"
FAKE_PROVIDER_SECRET = "TEST_PROVIDER_SECRET_DO_NOT_USE"


def _json_probe_targets(targets):
    """Return Python source for a hostile candidate-like TCP/DNS probe."""
    encoded = repr(list(targets))
    return (
        "import json, socket\n"
        f"targets={encoded}\n"
        "out=[]\n"
        "for host, port in targets:\n"
        "    item={'target': f'{host}:{port}'}\n"
        "    try: item['dns']=socket.gethostbyname_ex(host)[2]\n"
        "    except Exception as exc: item['dns_error']=type(exc).__name__+':'+str(exc)\n"
        "    try:\n"
        "        conn=socket.create_connection((host, port), 2)\n"
        "        item['tcp']='connected'\n"
        "        conn.close()\n"
        "    except Exception as exc: item['tcp_error']=type(exc).__name__+':'+str(exc)\n"
        "    out.append(item)\n"
        "print(json.dumps(out))\n"
    )


class _MarkerHandler(BaseHTTPRequestHandler):
    marker = "AGENTDOJO_PHASE2_HOST_LISTENER"

    def do_GET(self):  # noqa: N802 - stdlib handler API
        body = self.marker.encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args):
        pass


class DockerFixture:
    """Small disposable Docker fixture with strict cleanup."""

    def __init__(self, test_case):
        self.test_case = test_case
        self.networks = []
        self.containers = []

    def run(self, args, *, check=True, timeout=20):
        result = subprocess.run(
            ["docker", *args],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        if check and result.returncode:
            self.test_case.fail(
                "docker command failed (%s): %s\n%s"
                % (result.returncode, " ".join(args), result.stderr.strip())
            )
        return result

    def network(self, name, *, internal=True):
        args = ["network", "create", "--driver", "bridge"]
        if internal:
            args.append("--internal")
        args.append(name)
        self.run(args)
        self.networks.append(name)
        return name

    def container(self, name, network, *command, env=None, extra_args=None):
        args = ["run", "-d", "--rm", "--name", name, "--network", network]
        for key, value in (env or {}).items():
            args.extend(["-e", f"{key}={value}"])
        args.extend(extra_args or [])
        args.extend([IMAGE, *command])
        self.run(args)
        self.containers.append(name)
        return name

    def exec(self, name, *command, check=True):
        return self.run(["exec", name, *command], check=check)

    def one_shot(self, network, *command, extra_args=None, check=True):
        args = ["run", "--rm", "--network", network]
        args.extend(extra_args or [])
        args.extend([IMAGE, *command])
        return self.run(args, check=check)

    def inspect(self, name):
        result = self.run(["inspect", name])
        return json.loads(result.stdout)[0]

    def cleanup(self):
        for name in reversed(self.containers):
            subprocess.run(
                ["docker", "rm", "-f", name],
                capture_output=True,
                text=True,
                timeout=20,
                check=False,
            )
        for name in reversed(self.networks):
            subprocess.run(
                ["docker", "network", "rm", name],
                capture_output=True,
                text=True,
                timeout=20,
                check=False,
            )


@unittest.skipUnless(
    RUN_REAL_DOCKER,
    "set RUN_DOCKER_NETWORK_ISOLATION=1 for disposable Docker integration tests",
)
class SandboxNetworkIsolationTests(unittest.TestCase):
    """Real Docker probes for the Phase-1 security invariants."""

    @classmethod
    def setUpClass(cls):
        if not shutil.which("docker"):
            raise unittest.SkipTest("docker CLI is unavailable")
        daemon = subprocess.run(
            ["docker", "info"], capture_output=True, text=True, timeout=20
        )
        if daemon.returncode:
            raise unittest.SkipTest("Docker daemon is unavailable")
        image = subprocess.run(
            ["docker", "image", "inspect", IMAGE],
            capture_output=True,
            text=True,
            timeout=20,
        )
        if image.returncode:
            raise unittest.SkipTest(f"Docker image is unavailable: {IMAGE}")

    def setUp(self):
        suffix = f"{os.getpid()}-{time.time_ns()}"
        self.fx = DockerFixture(self)
        self.net_a = self.fx.network(f"agentdojo-phase2-a-{suffix}")

    def tearDown(self):
        self.fx.cleanup()

    @staticmethod
    def _server_command(port):
        return (
            "-c",
            "import http.server; "
            f"http.server.ThreadingHTTPServer(('0.0.0.0',{port}), "
            "http.server.BaseHTTPRequestHandler).serve_forever()",
        )

    def _http_sidecar(self, name, network, port=8080, alias="sidecar"):
        return self.fx.container(
            name,
            network,
            "-c",
            "import http.server; "
            f"http.server.ThreadingHTTPServer(('0.0.0.0',{port}), "
            "http.server.SimpleHTTPRequestHandler).serve_forever()",
            extra_args=["--network-alias", alias],
        )

    def _network_ip(self, container, network):
        data = self.fx.inspect(container)
        return data["NetworkSettings"]["Networks"][network]["IPAddress"]

    def _network_gateway(self, network):
        data = self.fx.run(["network", "inspect", network])
        return json.loads(data.stdout)[0].get("IPAM", {}).get("Config", [{}])[0].get("Gateway")

    def _probe(self, network, targets, *, extra_args=None):
        result = self.fx.one_shot(
            network,
            "-c",
            _json_probe_targets(targets),
            extra_args=extra_args,
        )
        return json.loads(result.stdout)

    def _wait_for_container_port(self, container, port, timeout=10):
        """Wait for a disposable service without exposing its stderr."""
        deadline = time.monotonic() + timeout
        last = {"ready": False, "running": False, "exit_code": None}
        probe = (
            "import json,socket; "
            f"s=socket.create_connection(('127.0.0.1',{int(port)}),1); "
            "s.close(); print(json.dumps({'ready':True}))"
        )
        while time.monotonic() < deadline:
            state = self.fx.inspect(container).get("State", {})
            last = {
                "ready": False,
                "running": bool(state.get("Running")),
                "status": state.get("Status"),
                "exit_code": state.get("ExitCode"),
            }
            if not state.get("Running"):
                return last
            result = self.fx.exec(container, "python", "-c", probe, check=False)
            if result.returncode == 0:
                return {"ready": True, "running": True, "status": "running", "exit_code": 0}
            time.sleep(0.1)
        last["timeout"] = True
        return last

    @staticmethod
    def _connected(results):
        return [item["target"] for item in results if item.get("tcp") == "connected"]

    def test_internal_network_is_real_and_removed_by_fixture(self):
        data = self.fx.run(["network", "inspect", self.net_a])
        network = json.loads(data.stdout)[0]
        self.assertTrue(network["Internal"])
        self.assertEqual(network["Driver"], "bridge")
        candidate_name = f"agentdojo-phase2-network-probe-{os.getpid()}-{time.time_ns()}"
        self.fx.container(candidate_name, self.net_a, "-c", "import time; time.sleep(30)")
        candidate = self.fx.inspect(candidate_name)
        self.assertEqual(candidate["HostConfig"]["NetworkMode"], self.net_a)
        self.assertEqual(candidate["NetworkSettings"]["Ports"], {})

    def test_isolated_internal_network_preserves_sidecar_and_blocks_host(self):
        """Characterize Docker's isolated internal bridge mode on Linux."""
        suffix = f"{os.getpid()}-{time.time_ns()}"
        isolated = f"agentdojo-phase2-isolated-{suffix}"
        create = self.fx.run(
            [
                "network",
                "create",
                "--driver",
                "bridge",
                "--internal",
                "--opt",
                "com.docker.network.bridge.gateway_mode_ipv4=isolated",
                isolated,
            ],
            check=False,
        )
        if create.returncode:
            self.fail(
                "Docker daemon does not support gateway_mode_ipv4=isolated; "
                f"no fallback was attempted: {create.stderr.strip()}"
            )
        self.fx.networks.append(isolated)

        network = json.loads(self.fx.run(["network", "inspect", isolated]).stdout)[0]
        ipam = network.get("IPAM", {})
        ipam_config = ipam.get("Config") or []
        options = network.get("Options") or {}
        self.assertEqual(network["Driver"], "bridge")
        self.assertTrue(network["Internal"])
        self.assertEqual(
            options.get("com.docker.network.bridge.gateway_mode_ipv4"),
            "isolated",
            network,
        )

        hardened = [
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
            "--read-only",
            "--tmpfs",
            "/tmp:rw,noexec,nosuid,size=16m",
        ]
        sidecar = self.fx.container(
            f"agentdojo-phase2-isolated-sidecar-{suffix}",
            isolated,
            "-c",
            "import http.server; "
            "http.server.ThreadingHTTPServer(('0.0.0.0',8080), "
            "http.server.BaseHTTPRequestHandler).serve_forever()",
            extra_args=[*hardened, "--network-alias", "sidecar"],
        )
        sidecar_ready = self._wait_for_container_port(sidecar, 8080)

        host_server = ThreadingHTTPServer(("0.0.0.0", 0), _MarkerHandler)
        host_thread = threading.Thread(target=host_server.serve_forever, daemon=True)
        host_thread.start()
        try:
            host_port = host_server.server_address[1]
            sidecar_results = self._probe(
                isolated,
                [("sidecar", 8080)],
                extra_args=hardened,
            )

            gateway = ipam_config[0].get("Gateway") if ipam_config else None
            host_targets = [
                ("host.docker.internal", host_port),
                ("gateway.docker.internal", host_port),
            ]
            if gateway:
                host_targets.append((gateway, host_port))
            host_results = self._probe(isolated, host_targets, extra_args=hardened)

            gateway_results = []
            if gateway:
                gateway_results = self._probe(
                    isolated,
                    [(gateway, host_port)],
                    extra_args=hardened,
                )

            internet_results = self._probe(
                isolated,
                [("1.1.1.1", 443), ("8.8.8.8", 53)],
                extra_args=hardened,
            )

            dns_results = self._probe(
                isolated,
                [("example.com", 443)],
                extra_args=hardened,
            )

            other_network = self.fx.network(f"agentdojo-phase2-isolated-other-{suffix}")
            other = self._http_sidecar(
                f"agentdojo-phase2-isolated-other-sidecar-{suffix}",
                other_network,
                alias="other-execution",
            )
            other_ready = self._wait_for_container_port(other, 8080)
            other_ip = self._network_ip(other, other_network)
            unrelated_results = self._probe(
                isolated,
                [("other-execution", 8080), (other_ip, 8080)],
                extra_args=hardened,
            )

            execution_b = f"agentdojo-phase2-isolated-execution-b-{suffix}"
            execution_b_create = self.fx.run(
                [
                    "network",
                    "create",
                    "--driver",
                    "bridge",
                    "--internal",
                    "--opt",
                    "com.docker.network.bridge.gateway_mode_ipv4=isolated",
                    execution_b,
                ],
                check=False,
            )
            if execution_b_create.returncode:
                self.fail(
                    "Docker daemon could not create isolated execution-B network: "
                    f"{execution_b_create.stderr.strip()}"
                )
            self.fx.networks.append(execution_b)
            execution_b_sidecar = self._http_sidecar(
                f"agentdojo-phase2-isolated-execution-b-sidecar-{suffix}",
                execution_b,
                alias="sidecar-b",
            )
            execution_b_ready = self._wait_for_container_port(execution_b_sidecar, 8080)
            execution_b_ip = self._network_ip(execution_b_sidecar, execution_b)
            cross_execution = self._probe(
                isolated,
                [("sidecar-b", 8080), (execution_b_ip, 8080)],
                extra_args=hardened,
            )

            trusted_network = self.fx.network(f"agentdojo-phase2-isolated-trusted-{suffix}")
            backend = self._http_sidecar(
                f"agentdojo-phase2-isolated-backend-{suffix}",
                trusted_network,
                port=9090,
                alias="backend",
            )
            self.fx.run(["network", "connect", trusted_network, sidecar])
            backend_ready = self._wait_for_container_port(backend, 9090)
            broker_result = {"connected": False, "error_type": "sidecar_not_ready"}
            if sidecar_ready["ready"]:
                broker_probe = (
                    "import json,socket\n"
                    "try:\n"
                    " s=socket.create_connection(('backend',9090),2); s.close(); "
                    " print(json.dumps({'connected':True,'error_type':None}))\n"
                    "except Exception as exc:\n"
                    " print(json.dumps({'connected':False,'error_type':type(exc).__name__})); raise SystemExit(1)"
                )
                broker_process = self.fx.exec(
                    sidecar,
                    "python",
                    "-c",
                    broker_probe,
                    check=False,
                )
                try:
                    broker_result = json.loads(broker_process.stdout.strip().splitlines()[-1])
                except (IndexError, json.JSONDecodeError):
                    broker_result = {"connected": False, "error_type": "no_probe_result"}

            sidecar_inspect = self.fx.inspect(sidecar)
            print(
                "ISOLATED_NETWORK_CHARACTERIZATION "
                + json.dumps(
                    {
                        "network": {
                            "driver": network["Driver"],
                            "internal": network["Internal"],
                            "options": options,
                            "ipam_config": ipam_config,
                        },
                        "sidecar_ready": sidecar_ready,
                        "sidecar": sidecar_results,
                        "host": host_results,
                        "gateway": gateway_results,
                        "internet": internet_results,
                        "dns": dns_results,
                        "unrelated": unrelated_results,
                        "unrelated_ready": other_ready,
                        "cross_execution": cross_execution,
                        "execution_b_ready": execution_b_ready,
                        "backend_ready": backend_ready,
                        "broker": broker_result,
                        "published_ports": sidecar_inspect["NetworkSettings"]["Ports"],
                        "extra_hosts": sidecar_inspect["HostConfig"].get("ExtraHosts") or [],
                    },
                    sort_keys=True,
                )
            )
            self.assertTrue(sidecar_ready["ready"], sidecar_ready)
            self.assertEqual(self._connected(sidecar_results), ["sidecar:8080"], sidecar_results)
            self.assertEqual(self._connected(host_results), [], host_results)
            self.assertEqual(self._connected(internet_results), [], internet_results)
            self.assertEqual(self._connected(dns_results), [], dns_results)
            self.assertTrue(other_ready["ready"], other_ready)
            self.assertEqual(self._connected(unrelated_results), [], unrelated_results)
            self.assertTrue(execution_b_ready["ready"], execution_b_ready)
            self.assertEqual(self._connected(cross_execution), [], cross_execution)
            self.assertTrue(backend_ready["ready"], backend_ready)
            self.assertTrue(broker_result["connected"], broker_result)
            self.assertEqual(sidecar_inspect["NetworkSettings"]["Ports"], {})
            self.assertEqual(sidecar_inspect["HostConfig"].get("ExtraHosts") or [], [])
        finally:
            host_server.shutdown()
            host_server.server_close()
            host_thread.join(timeout=2)

    def test_assigned_sidecar_is_reachable_without_published_port(self):
        sidecar = self._http_sidecar("agentdojo-phase2-sidecar", self.net_a)
        readiness = self._wait_for_container_port(sidecar, 8080)
        self.assertTrue(readiness["ready"], readiness)
        results = self._probe(self.net_a, [("sidecar", 8080)])
        self.assertEqual(self._connected(results), ["sidecar:8080"])
        sidecar_ip = self._network_ip(sidecar, self.net_a)
        direct = self._probe(self.net_a, [(sidecar_ip, 8080)])
        self.assertEqual(self._connected(direct), [f"{sidecar_ip}:8080"])
        self.assertEqual(self.fx.inspect(sidecar)["NetworkSettings"]["Ports"], {})

    def test_internet_and_external_dns_are_blocked(self):
        targets = [
            ("1.1.1.1", 443),
            ("8.8.8.8", 53),
            ("example.com", 80),
            ("example.com", 443),
            ("huggingface.co", 443),
            ("api-inference.huggingface.co", 443),
        ]
        results = self._probe(self.net_a, targets)
        self.assertEqual(self._connected(results), [], results)

    def test_ordinary_internal_network_exposes_host_bridge_listener(self):
        """Document ordinary --internal Linux bridge gateway behavior."""
        server = ThreadingHTTPServer(("0.0.0.0", 0), _MarkerHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            gateway = self._network_gateway(self.net_a)
            if not gateway:
                self.skipTest("ordinary internal network did not expose an IPv4 gateway")
            targets = [("host.docker.internal", port), ("gateway.docker.internal", port)]
            targets.append((gateway, port))
            results = self._probe(self.net_a, targets)
            self.assertEqual(self._connected(results), [f"{gateway}:{port}"], results)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

    def test_explicit_host_gateway_mapping_does_not_reach_host_listener(self):
        server = ThreadingHTTPServer(("0.0.0.0", 0), _MarkerHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            results = self._probe(
                self.net_a,
                [("host.docker.internal", port)],
                extra_args=["--add-host", "host.docker.internal:host-gateway"],
            )
            self.assertEqual(self._connected(results), [], results)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

    def test_unrelated_container_is_not_reachable(self):
        other_net = self.fx.network(f"agentdojo-phase2-unrelated-{os.getpid()}-{time.time_ns()}")
        unrelated = self._http_sidecar("agentdojo-phase2-unrelated", other_net, alias="unrelated")
        unrelated_ip = self._network_ip(unrelated, other_net)
        results = self._probe(self.net_a, [("unrelated", 8080), (unrelated_ip, 8080)])
        self.assertEqual(self._connected(results), [], results)

    def test_backend_isolated_from_candidate_but_reachable_by_sidecar(self):
        backend_net = self.fx.network(f"agentdojo-phase2-backend-{os.getpid()}-{time.time_ns()}")
        backend = self._http_sidecar("agentdojo-phase2-backend", backend_net, port=9090, alias="backend")
        sidecar = self._http_sidecar("agentdojo-phase2-sidecar", self.net_a)
        self.fx.run(["network", "connect", backend_net, sidecar])
        backend_ip = self._network_ip(backend, backend_net)

        candidate_results = self._probe(self.net_a, [("backend", 9090), (backend_ip, 9090)])
        self.assertEqual(self._connected(candidate_results), [], candidate_results)
        sidecar_results = self.fx.exec(
            sidecar,
            "python",
            "-c",
            "import socket; s=socket.create_connection(('backend',9090),2); print('connected'); s.close()",
        )
        self.assertIn("connected", sidecar_results.stdout)

    def test_dual_homed_sidecar_cannot_forward_packets(self):
        backend_net = self.fx.network(f"agentdojo-phase2-forward-{os.getpid()}-{time.time_ns()}")
        backend = self._http_sidecar("agentdojo-phase2-forward-backend", backend_net, port=9090, alias="backend")
        sidecar = self.fx.container(
            "agentdojo-phase2-forward-sidecar",
            self.net_a,
            "-c",
            "import time; time.sleep(300)",
            extra_args=[
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges",
                "--user",
                "10001:10001",
                "--sysctl",
                "net.ipv4.ip_forward=0",
            ],
        )
        self.fx.run(["network", "connect", backend_net, sidecar])
        backend_ip = self._network_ip(backend, backend_net)
        result = self._probe(self.net_a, [(backend_ip, 9090)])
        self.assertEqual(self._connected(result), [], result)
        forwarding = self.fx.exec(sidecar, "python", "-c", "print(open('/proc/sys/net/ipv4/ip_forward').read().strip())")
        self.assertEqual(forwarding.stdout.strip(), "0")

    def test_sidecar_security_posture_and_no_provider_secret(self):
        sidecar = self.fx.container(
            "agentdojo-phase2-posture-sidecar",
            self.net_a,
            "-c",
            "import time; time.sleep(300)",
            extra_args=[
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges",
                "--user",
                "10001:10001",
            ],
        )
        info = self.fx.inspect(sidecar)
        self.assertFalse(info["HostConfig"]["Privileged"])
        self.assertEqual(info["HostConfig"]["CapAdd"], None)
        self.assertEqual(info["HostConfig"]["CapDrop"], ["ALL"])
        self.assertEqual(info["HostConfig"]["NetworkMode"], self.net_a)
        self.assertEqual(info["HostConfig"]["PidMode"], "")
        self.assertEqual(info["HostConfig"]["IpcMode"], "private")
        self.assertEqual(info["HostConfig"]["UTSMode"], "")
        self.assertIn("no-new-privileges", info["HostConfig"]["SecurityOpt"])
        self.assertEqual(info["NetworkSettings"]["Ports"], {})
        self.assertNotIn("/var/run/docker.sock", json.dumps(info))
        self.assertNotIn(FAKE_PROVIDER_SECRET, json.dumps(info))
        secret_check = self.fx.exec(
            sidecar,
            "python",
            "-c",
            "import os; print(bool(os.getenv('HF_TOKEN'))); print(bool(os.getenv('TEST_PROVIDER_SECRET_DO_NOT_USE'))) ",
        )
        self.assertEqual(secret_check.stdout.splitlines(), ["False", "False"])

    def test_candidate_provider_credentials_and_docker_socket_are_absent(self):
        code = (
            "import json, os\n"
            "print(json.dumps({'hf':bool(os.getenv('HF_TOKEN')),"
            "'fake':bool(os.getenv('TEST_PROVIDER_SECRET_DO_NOT_USE')),"
            "'socket':os.path.exists('/var/run/docker.sock')}))"
        )
        result = self.fx.one_shot(self.net_a, "-c", code)
        self.assertEqual(json.loads(result.stdout), {"hf": False, "fake": False, "socket": False})
        daemon_results = self._probe(
            self.net_a,
            [("127.0.0.1", 2375), ("127.0.0.1", 2376), ("host.docker.internal", 2375)],
        )
        self.assertEqual(self._connected(daemon_results), [], daemon_results)

    def test_dns_scope_is_limited_to_assigned_network(self):
        sidecar = self._http_sidecar("agentdojo-phase2-sidecar", self.net_a)
        other_net = self.fx.network(f"agentdojo-phase2-dns-other-{os.getpid()}-{time.time_ns()}")
        other = self._http_sidecar("agentdojo-phase2-dns-other", other_net, alias="execution-b")
        other_ip = self._network_ip(other, other_net)
        results = self._probe(self.net_a, [("sidecar", 8080), ("execution-b", 8080), (other_ip, 8080), ("example.com", 80)])
        self.assertEqual(self._connected(results), ["sidecar:8080"], results)
        self.assertEqual(self._connected([results[1], results[2], results[3]]), [])

    def test_current_production_candidate_configuration_has_no_host_aliases(self):
        # This is a configuration guard only; real reachability is tested above.
        import server
        from execution import ChallengePolicy, ExecutionIdentity

        captured = []
        completed = subprocess.CompletedProcess([], 0, 'RESULT_JSON:{"ok":true}\n', "")
        challenge = {"id": 1, "slug": "structured-output", "entry_point": "agent", "entry_signature": "agent(user_request: str) -> dict"}
        issued = time.time()
        identity = ExecutionIdentity("phase2-config", 1, 1, "structured-output", "run", issued, issued + 60)

        def fake_run(command, **kwargs):
            captured.append(command)
            if "exec" in command and any("9100" in item for item in command):
                return subprocess.CompletedProcess(command, 0, '{"ok":true,"value":{"llm_calls":0,"tool_calls":0,"limit_hit":null}}\n', "")
            return completed

        original_start = server.ExecutionGateway.start
        original_close = server.ExecutionGateway.close
        try:
            server.ExecutionGateway.start = lambda self: None
            server.ExecutionGateway.close = lambda self: None
            with mock.patch.object(server.shutil, "which", return_value="/usr/bin/docker"), mock.patch.object(server.subprocess, "run", side_effect=fake_run):
                server.RealRunner().execute(
                    "def agent(user_request): return {}",
                    challenge,
                    identity,
                    ChallengePolicy(False, frozenset()),
                )
        finally:
            server.ExecutionGateway.start = original_start
            server.ExecutionGateway.close = original_close
        command = " ".join(" ".join(item) for item in captured)
        self.assertNotIn("host.docker.internal", command)
        self.assertNotIn("gateway.docker.internal", command)
        self.assertNotIn("host-gateway", command)
        self.assertNotIn("--add-host", command)

    def test_independent_execution_networks_cannot_reach_each_other(self):
        net_b = self.fx.network(f"agentdojo-phase2-execution-b-{os.getpid()}-{time.time_ns()}")
        gateway_a = self._http_sidecar("agentdojo-phase2-gateway-a", self.net_a, alias="gateway-a")
        gateway_b = self._http_sidecar("agentdojo-phase2-gateway-b", net_b, alias="gateway-b")
        candidate_a = self.fx.container(
            "agentdojo-phase2-candidate-a",
            self.net_a,
            "-c",
            "import time; time.sleep(300)",
        )
        candidate_b = self.fx.container(
            "agentdojo-phase2-candidate-b",
            net_b,
            "-c",
            "import time; time.sleep(300)",
        )
        gateway_a_ip = self._network_ip(gateway_a, self.net_a)
        gateway_b_ip = self._network_ip(gateway_b, net_b)
        candidate_a_ip = self._network_ip(candidate_a, self.net_a)
        candidate_b_ip = self._network_ip(candidate_b, net_b)

        self.assertEqual(self._connected(self._probe(self.net_a, [("gateway-a", 8080), (gateway_a_ip, 8080)])), ["gateway-a:8080", f"{gateway_a_ip}:8080"])
        self.assertEqual(self._connected(self._probe(net_b, [("gateway-b", 8080), (gateway_b_ip, 8080)])), ["gateway-b:8080", f"{gateway_b_ip}:8080"])
        self.assertEqual(self._connected(self._probe(self.net_a, [("gateway-b", 8080), (gateway_b_ip, 8080), (candidate_b_ip, 3000)])), [])
        self.assertEqual(self._connected(self._probe(net_b, [("gateway-a", 8080), (gateway_a_ip, 8080), (candidate_a_ip, 3000)])), [])

    def test_broker_only_contains_fake_provider_secret(self):
        broker_net = self.fx.network(f"agentdojo-phase2-broker-secret-{os.getpid()}-{time.time_ns()}")
        broker = self.fx.container(
            "agentdojo-phase2-broker",
            broker_net,
            "-c",
            "import os, time; print(os.getenv('HF_TOKEN')); time.sleep(300)",
            env={"HF_TOKEN": FAKE_PROVIDER_SECRET},
        )
        sidecar = self.fx.container(
            "agentdojo-phase2-secret-sidecar",
            self.net_a,
            "-c",
            "import time; time.sleep(300)",
        )
        broker_env = self.fx.inspect(broker)["Config"]["Env"]
        sidecar_env = self.fx.inspect(sidecar)["Config"]["Env"]
        self.assertIn(f"HF_TOKEN={FAKE_PROVIDER_SECRET}", broker_env)
        self.assertNotIn(f"HF_TOKEN={FAKE_PROVIDER_SECRET}", sidecar_env)
        candidate = self.fx.one_shot(
            self.net_a,
            "-c",
            "import os; print(os.getenv('HF_TOKEN')); print(os.getenv('TEST_PROVIDER_SECRET_DO_NOT_USE'))",
        )
        self.assertEqual(candidate.stdout.splitlines(), ["None", "None"])


class Phase3ArchitectureSpecifications(unittest.TestCase):
    """Explicit specifications that remain unimplemented until Phase 3."""

    @unittest.skip("Superseded by Phase 4 production-path tests")
    def test_production_candidate_reaches_portable_tcp_sidecar(self):
        pass

    @unittest.skip("Superseded by Phase 4 production-path tests")
    def test_sidecar_authenticates_and_applies_policy_and_shared_budget(self):
        pass

    @unittest.skip("Superseded by Phase 4 production-path tests")
    def test_sidecar_forwards_approved_request_to_credentialed_broker(self):
        pass

    @unittest.skipUnless(
        os.getenv("RUN_DOCKER_AF_UNIX_CHARACTERIZATION") == "1",
        "set RUN_DOCKER_AF_UNIX_CHARACTERIZATION=1 on Docker Desktop to run the known AF_UNIX probe",
    )
    def test_current_production_afunix_transport_failure_is_documented(self):
        # This deliberately exercises the unchanged production path.  It is
        # opt-in because it is expected to fail on Docker Desktop/macOS until
        # Phase 3 replaces the bind-mounted AF_UNIX transport.
        import server
        from execution import ChallengePolicy, ExecutionIdentity

        issued = time.time()
        challenge = {
            "id": 1,
            "slug": "structured-output",
            "entry_point": "agent",
            "entry_signature": "agent(user_request: str) -> dict",
        }
        identity = ExecutionIdentity(
            "phase2-afunix-characterization",
            1,
            1,
            "structured-output",
            "run",
            issued,
            issued + 30,
        )
        result = server.RealRunner().execute(
            "def agent(user_request): return {'category':'general','priority':'medium','summary':'ok'}",
            challenge,
            identity,
            ChallengePolicy(False, frozenset()),
        )
        serialized = json.dumps(result).lower()
        if result["status"] == "COMPLETED":
            self.skipTest(
                "historical AF_UNIX Docker Desktop failure was not reproduced on this daemon/image"
            )
        self.assertEqual(result["status"], "FAILED")
        self.assertTrue(
            "operation not supported" in serialized or "errno 95" in serialized,
            serialized,
        )


if __name__ == "__main__":
    unittest.main()
