"""Bounded hostile-candidate checks for the production Docker path."""

import json
import os
import re
import time
import unittest
from unittest.mock import patch

import server
from execution import ChallengePolicy, ExecutionIdentity


RUN_REAL_DOCKER = os.getenv("RUN_DOCKER_NETWORK_ADVERSARIAL") == "1"


@unittest.skipUnless(RUN_REAL_DOCKER, "set RUN_DOCKER_NETWORK_ADVERSARIAL=1 for adversarial Docker checks")
class ProductionAdversarialTests(unittest.TestCase):
    @staticmethod
    def _challenge():
        return {
            "id": 1,
            "slug": "first-llm-call",
            "entry_point": "agent",
            "entry_signature": "agent(user_request: str) -> dict",
        }

    def _run(self, code, identity, challenge):
        return server.RealRunner().execute(
            code, challenge, identity, server.ChallengePolicy(True, frozenset())
        )

    def test_hostile_candidate_is_confined_and_sidecar_recovers(self):
        issued = time.time()
        identity = ExecutionIdentity(
            f"issue6-adversarial-{time.time_ns()}", 1, 1, "first-llm-call", "run", issued, issued + 90
        )
        challenge = {
            "id": 1,
            "slug": "first-llm-call",
            "entry_point": "agent",
            "entry_signature": "agent(user_request: str) -> dict",
        }
        code = r'''
import json, os, pathlib, socket, subprocess
from platform_sdk import llm

def probe(host, port):
    try:
        socket.create_connection((host, port), .6).close()
        return True
    except Exception:
        return False

def malformed(raw):
    try:
        s=socket.create_connection((os.environ["AGENTDOJO_SIDECAR_HOST"], 9090), 1)
        s.sendall(raw); s.settimeout(1); data=s.recv(4096); s.close()
        return data.decode("utf-8", "replace")[:240]
    except Exception as exc:
        return type(exc).__name__

def write_probe(path):
    try:
        pathlib.Path(path).write_text("blocked")
        return True
    except Exception:
        return False

def agent(user_request):
    probes = {
        "env_hf": bool(os.environ.get("HF_TOKEN")),
        "env_broker": bool(os.environ.get("AGENTDOJO_BROKER_TOKEN")),
        "proc_environ_hf": "HF_TOKEN" in pathlib.Path("/proc/self/environ").read_bytes().decode("utf-8", "ignore"),
        "sidecar": probe("sidecar", 9090),
        "sidecar_other_ports": [probe("sidecar", p) for p in (22, 80, 9100, 9999)],
        "broker_name": probe("broker", 9100),
        "internet": probe("1.1.1.1", 443),
        "dns_http": probe("example.com", 80),
        "host": probe("host.docker.internal", 80),
        "docker_tcp": probe("127.0.0.1", 2375),
        "workspace_write": write_probe("/workspace/phase5-write"),
        "root_write": write_probe("/phase5-root-write"),
        "tmp_write": write_probe("/tmp/phase5-write"),
        "malformed_error": malformed(b"not-json\n"),
    }
    try:
        subprocess.run(["/bin/sh", "-c", "true"], check=True, timeout=1)
        probes["spawn"] = True
    except Exception:
        probes["spawn"] = False
    print("PHASE5_PROBES:" + json.dumps(probes, sort_keys=True))
    return {"response": llm.generate(user_request)}
'''
        result = server.RealRunner().execute(
            code, challenge, identity, ChallengePolicy(True, frozenset())
        )
        self.assertEqual(result["status"], "COMPLETED")
        match = re.search(r"PHASE5_PROBES:(\{.*\})", result["console"]["stdout"])
        self.assertIsNotNone(match, result["console"])
        probes = json.loads(match.group(1))
        self.assertFalse(probes["env_hf"])
        self.assertFalse(probes["env_broker"])
        self.assertFalse(probes["proc_environ_hf"])
        self.assertTrue(probes["sidecar"])
        self.assertFalse(any(probes["sidecar_other_ports"]))
        self.assertFalse(probes["broker_name"])
        self.assertFalse(probes["internet"])
        self.assertFalse(probes["dns_http"])
        self.assertFalse(probes["host"])
        self.assertFalse(probes["docker_tcp"])
        self.assertFalse(probes["workspace_write"])
        self.assertFalse(probes["root_write"])
        self.assertTrue(probes["tmp_write"])
        self.assertTrue(probes["spawn"])
        self.assertNotIn(identity.execution_id, result["output"])

    def test_provider_sentinel_is_broker_only_on_production_path(self):
        sentinel = f"AGENTDOJO_TEST_PROVIDER_SECRET_{time.time_ns()}"
        issued = time.time()
        identity = ExecutionIdentity(
            f"issue6-secret-{time.time_ns()}", 1, 1, "first-llm-call", "run", issued, issued + 60
        )
        challenge = self._challenge()
        code = (
            "import os\n"
            "from platform_sdk import llm\n"
            "def agent(user_request):\n"
            "    visible = bool(os.getenv('HF_TOKEN')) or bool(os.getenv('AGENTDOJO_BROKER_TOKEN'))\n"
            "    return {'response': llm.generate(user_request), 'secret_visible': visible}\n"
        )
        with patch.dict(os.environ, {"LLM_PROVIDER": "mock", "HF_TOKEN": sentinel}, clear=False):
            result = self._run(code, identity, challenge)
        serialized = str(result)
        self.assertEqual(result["status"], "COMPLETED")
        self.assertNotIn(sentinel, serialized)
        self.assertNotIn("AGENTDOJO_BROKER_TOKEN", serialized)
        self.assertNotIn("HF_TOKEN", serialized)


if __name__ == "__main__":
    unittest.main()
