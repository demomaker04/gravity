"""Prototype candidate-facing TCP sidecar for Issue #6."""

from __future__ import annotations

import json
import os
import socket
import threading
import time

from execution import ChallengePolicy, ExecutionIdentity
from server import validate_llm_request

from .protocol import (
    LLM_FIELDS,
    MAX_FRAME_BYTES,
    ProtocolError,
    READ_TIMEOUT_SECONDS,
    TOOL_FIELDS,
    read_frame,
    rpc,
    send_frame,
    validate_operation_fields,
)


def _safe_error(exc: Exception) -> str:
    message = str(exc).strip() or "gateway request rejected"
    return message[:240]


class Sidecar:
    def __init__(self, host="0.0.0.0", port=9090, token=None, identity=None, policy=None, broker_host="broker", broker_port=9100, service_token=None, clock=None, case_id=None):
        self.host = host
        self.port = int(port)
        self.token = token or os.environ.get("CODEFORGE_EXECUTION_TOKEN", "")
        self.identity = identity
        self.policy = policy
        self.broker_host = broker_host
        self.broker_port = int(broker_port)
        self.service_token = service_token or os.environ.get("AGENTDOJO_BROKER_TOKEN", "")
        self.clock = clock or time.time
        self.case_id = case_id or (identity.execution_id if identity is not None else "")
        self.stop = threading.Event()
        self.server = None

    def start(self):
        if not self.token or self.identity is None or self.policy is None or not self.service_token:
            raise RuntimeError("sidecar trusted configuration is incomplete")
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server.bind((self.host, self.port))
        self.server.listen(16)
        self.server.settimeout(.25)
        threading.Thread(target=self._listen, daemon=True).start()

    def serve_forever(self):
        self.start()
        while not self.stop.wait(.25):
            pass

    def _listen(self):
        while not self.stop.is_set():
            try:
                connection, _ = self.server.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            threading.Thread(target=self._handle, args=(connection,), daemon=True).start()

    def _handle(self, connection):
        connection.settimeout(READ_TIMEOUT_SECONDS)
        try:
            response = self.handle(read_frame(connection, limit=MAX_FRAME_BYTES))
        except Exception as exc:
            response = {"ok": False, "error": _safe_error(exc)}
        try:
            send_frame(connection, response)
        except Exception:
            pass
        finally:
            connection.close()

    def handle(self, request):
        if not isinstance(request, dict):
            raise ProtocolError("request must be an object")
        if request.get("token") != self.token:
            raise PermissionError("invalid execution credential")
        if self.clock() >= self.identity.expires_at:
            raise PermissionError("execution credential expired")
        operation = request.get("op")
        if operation == "llm":
            if not self.policy.llm_enabled:
                self._record_event(policy_violation="LLM_NOT_ALLOWED")
                raise PermissionError("llm is not allowed for this challenge")
            validate_operation_fields(request, LLM_FIELDS)
            prompt, max_tokens = validate_llm_request(request)
            broker_request = {
                "op": "llm",
                "service_token": self.service_token,
                "execution_id": self.identity.execution_id,
                "case_id": self.case_id,
                "challenge_slug": self.identity.challenge_slug,
                "prompt": prompt,
                "max_tokens": max_tokens,
            }
        elif operation == "tool":
            validate_operation_fields(request, TOOL_FIELDS)
            name = request.get("name")
            arguments = request.get("arguments", {})
            if name not in self.policy.allowed_tools:
                self._record_event(policy_violation="TOOL_NOT_ALLOWED")
                raise PermissionError("tool is not allowed for this challenge")
            if not isinstance(arguments, dict):
                raise ValueError("tool arguments must be an object")
            broker_request = {
                "op": "tool",
                "service_token": self.service_token,
                "execution_id": self.identity.execution_id,
                "name": name,
                "arguments": arguments,
            }
        else:
            raise PermissionError("unsupported gateway operation")
        try:
            return rpc(self.broker_host, self.broker_port, broker_request)
        except (OSError, TimeoutError) as exc:
            raise RuntimeError("broker unavailable") from exc

    def _record_event(self, policy_violation=None, budget_violation=None):
        try:
            rpc(self.broker_host, self.broker_port, {
                "op": "event",
                "service_token": self.service_token,
                "execution_id": self.identity.execution_id,
                "case_id": self.case_id,
                "policy_violation": policy_violation,
                "budget_violation": budget_violation,
            })
        except (OSError, TimeoutError):
            pass


def _trusted_configuration():
    identity = ExecutionIdentity(**json.loads(os.environ["AGENTDOJO_IDENTITY_JSON"]))
    policy_data = json.loads(os.environ["AGENTDOJO_POLICY_JSON"])
    policy = ChallengePolicy(
        llm_enabled=bool(policy_data["llm_enabled"]),
        allowed_tools=frozenset(policy_data.get("allowed_tools", [])),
    )
    return identity, policy


def main():
    identity, policy = _trusted_configuration()
    Sidecar(
        host="0.0.0.0",
        port=int(os.environ.get("AGENTDOJO_SIDECAR_PORT", "9090")),
        token=os.environ.get("CODEFORGE_EXECUTION_TOKEN"),
        identity=identity,
        policy=policy,
        broker_host=os.environ.get("AGENTDOJO_BROKER_HOST", "broker"),
        broker_port=int(os.environ.get("AGENTDOJO_BROKER_PORT", "9100")),
        service_token=os.environ.get("AGENTDOJO_BROKER_TOKEN"),
        case_id=os.environ.get("AGENTDOJO_CASE_ID"),
    ).serve_forever()


if __name__ == "__main__":
    main()
