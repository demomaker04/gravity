"""Prototype trusted provider broker for Issue #6.

This process is reachable only on trusted network B.  It accepts a distinct
sidecar service credential and owns canonical execution-wide call budgets.
"""

from __future__ import annotations

import json
import os
import socket
import threading
import time

from server import MAX_LLM_CALLS, MAX_TOKENS, acme_tool, provider
from server import provider_for_challenge

from .protocol import (
    BROKER_LLM_FIELDS,
    BROKER_EVENT_FIELDS,
    BROKER_TOOL_FIELDS,
    MAX_FRAME_BYTES,
    ProtocolError,
    READ_TIMEOUT_SECONDS,
    read_frame,
    send_frame,
    validate_operation_fields,
)


def _safe_error(exc: Exception) -> str:
    message = str(exc).strip() or "broker request rejected"
    return message[:240]


class Broker:
    def __init__(self, host="0.0.0.0", port=9100, service_token=None, max_llm_calls=MAX_LLM_CALLS, max_tool_calls=20):
        self.host = host
        self.port = int(port)
        self.service_token = service_token or os.environ.get("AGENTDOJO_BROKER_TOKEN", "")
        self.max_llm_calls = int(max_llm_calls)
        self.max_tool_calls = int(max_tool_calls)
        self.provider = provider()
        self.budgets = {}
        self.lock = threading.Lock()
        self.stop = threading.Event()
        self.server = None

    @staticmethod
    def _tool(name, arguments):
        # Kept for the Phase 3 fixture; production tools remain the explicit
        # trusted ACME registry below.
        if name == "prototype_tool":
            return {"ok": True, "result": "tool approved"}
        return acme_tool(name, arguments)

    def start(self):
        if not self.service_token:
            raise RuntimeError("broker service credential is required")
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
            request = read_frame(connection, limit=MAX_FRAME_BYTES)
            response = self.handle(request)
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
        if request.get("service_token") != self.service_token:
            raise PermissionError("invalid broker service credential")
        operation = request.get("op")
        execution_id = request.get("execution_id")
        if not isinstance(execution_id, str) or not execution_id:
            raise ValueError("execution identity is required")
        if operation == "stats":
            if set(request) != {"op", "service_token", "execution_id"}:
                raise ProtocolError("invalid stats request")
            with self.lock:
                budget = dict(self.budgets.get(execution_id, {"llm": 0, "tool": 0, "limit_hit": None, "evidence": []}))
            return {"ok": True, "value": {"llm_calls": budget["llm"], "tool_calls": budget["tool"], "limit_hit": budget.get("limit_hit"), "evidence": list(budget.get("evidence", []))}}
        if operation == "event":
            validate_operation_fields(request, BROKER_EVENT_FIELDS)
            case_id = request.get("case_id")
            if not isinstance(case_id, str) or not case_id:
                raise ValueError("case identity is required")
            with self.lock:
                budget = self.budgets.setdefault(execution_id, {"llm": 0, "tool": 0, "limit_hit": None, "evidence": []})
                evidence = next((item for item in budget["evidence"] if item.get("case_id") == case_id), None)
                if evidence is None:
                    evidence = {"case_id":case_id,"llm_calls":0,"prompt":None,"provider_response":None,"provider_valid":False,"policy_violation":None,"budget_violation":None}
                    budget["evidence"].append(evidence)
                evidence["policy_violation"] = request.get("policy_violation") or evidence.get("policy_violation")
                evidence["budget_violation"] = request.get("budget_violation") or evidence.get("budget_violation")
            return {"ok": True, "value": {"recorded": True}}
        if operation == "llm":
            validate_operation_fields(request, BROKER_LLM_FIELDS)
            prompt = request.get("prompt")
            max_tokens = request.get("max_tokens", MAX_TOKENS)
            case_id = request.get("case_id")
            if not isinstance(case_id, str) or not case_id:
                raise ValueError("case identity is required")
            with self.lock:
                budget = self.budgets.setdefault(execution_id, {"llm": 0, "tool": 0, "limit_hit": None, "evidence": []})
                evidence = next((item for item in budget["evidence"] if item.get("case_id") == case_id), None)
                if evidence is None:
                    evidence = {"case_id":case_id,"llm_calls":0,"prompt":None,"provider_response":None,"provider_valid":False,"policy_violation":None,"budget_violation":None}
                    budget["evidence"].append(evidence)
            if not isinstance(prompt, str) or not prompt.strip():
                raise ValueError("prompt must be a non-empty string")
            if len(prompt) > 32_000:
                raise ValueError("prompt exceeds maximum length")
            if isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or not 0 < max_tokens <= MAX_TOKENS:
                raise ValueError("max_tokens is invalid")
            try:
                self._consume(execution_id, "llm")
            except RuntimeError as exc:
                evidence["budget_violation"] = str(exc)
                raise
            evidence["llm_calls"] += 1
            evidence["prompt"] = prompt
            try:
                value = provider_for_challenge(request.get("challenge_slug")).generate(prompt, max_tokens)
                evidence["provider_response"] = value
                evidence["provider_valid"] = isinstance(value, str) and bool(value.strip())
                return {"ok": True, "value": value}
            except Exception:
                evidence["provider_valid"] = False
                raise
        if operation == "tool":
            validate_operation_fields(request, BROKER_TOOL_FIELDS)
            if not isinstance(request.get("name"), str) or not isinstance(request.get("arguments"), dict):
                raise ValueError("tool request is invalid")
            self._consume(execution_id, "tool")
            return {"ok": True, "value": self._tool(request["name"], request["arguments"])}
        raise PermissionError("unsupported broker operation")

    def _consume(self, execution_id, kind):
        with self.lock:
            budget = self.budgets.setdefault(execution_id, {"llm": 0, "tool": 0, "limit_hit": None, "evidence": []})
            maximum = self.max_llm_calls if kind == "llm" else self.max_tool_calls
            if budget[kind] >= maximum:
                budget["limit_hit"] = kind.upper() + "_CALL_LIMIT_EXCEEDED"
                raise RuntimeError(kind.upper() + "_CALL_LIMIT_EXCEEDED")
            budget[kind] += 1

    def close(self):
        self.stop.set()
        if self.server is not None:
            try:
                self.server.close()
            except OSError:
                pass


def main():
    Broker(
        host="0.0.0.0",
        port=int(os.environ.get("AGENTDOJO_BROKER_PORT", "9100")),
        service_token=os.environ.get("AGENTDOJO_BROKER_TOKEN"),
        max_llm_calls=int(os.environ.get("AGENTDOJO_MAX_LLM_CALLS", str(MAX_LLM_CALLS))),
        max_tool_calls=int(os.environ.get("AGENTDOJO_MAX_TOOL_CALLS", "20")),
    ).serve_forever()


if __name__ == "__main__":
    main()
