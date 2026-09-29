"""Bounded TCP protocol used only by the Issue #6 prototype.

The protocol is newline-delimited JSON.  The candidate supplies an operation
and execution token, but never a destination.  The sidecar has the broker
destination in trusted configuration.
"""

from __future__ import annotations

import json
import socket


MAX_FRAME_BYTES = 64 * 1024
MAX_RESPONSE_BYTES = 64 * 1024
CONNECT_TIMEOUT_SECONDS = 3
READ_TIMEOUT_SECONDS = 5

LLM_FIELDS = frozenset({"op", "token", "prompt", "max_tokens"})
TOOL_FIELDS = frozenset({"op", "token", "name", "arguments"})
BROKER_LLM_FIELDS = frozenset({"op", "service_token", "execution_id", "case_id", "challenge_slug", "prompt", "max_tokens"})
BROKER_TOOL_FIELDS = frozenset({"op", "service_token", "execution_id", "name", "arguments"})
BROKER_EVENT_FIELDS = frozenset({"op", "service_token", "execution_id", "case_id", "policy_violation", "budget_violation"})


class ProtocolError(ValueError):
    """A malformed, oversized, or unsupported protocol message."""


def encode_frame(payload: dict) -> bytes:
    if not isinstance(payload, dict):
        raise ProtocolError("request must be an object")
    try:
        raw = (json.dumps(payload, separators=(",", ":"), ensure_ascii=True) + "\n").encode()
    except (TypeError, ValueError) as exc:
        raise ProtocolError("request is not JSON serializable") from exc
    if len(raw) > MAX_FRAME_BYTES:
        raise ProtocolError("request frame too large")
    return raw


def read_frame(connection: socket.socket, *, limit=MAX_FRAME_BYTES) -> dict:
    raw = bytearray()
    while not raw.endswith(b"\n"):
        if len(raw) >= limit:
            raise ProtocolError("request frame too large")
        chunk = connection.recv(min(4096, limit - len(raw)))
        if not chunk:
            raise ProtocolError("incomplete request frame")
        raw.extend(chunk)
    try:
        value = json.loads(bytes(raw).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ProtocolError("malformed JSON request") from exc
    if not isinstance(value, dict):
        raise ProtocolError("request must be an object")
    return value


def send_frame(connection: socket.socket, payload: dict) -> None:
    raw = encode_frame(payload)
    if len(raw) > MAX_RESPONSE_BYTES:
        raise ProtocolError("response frame too large")
    connection.sendall(raw)


def rpc(host: str, port: int, payload: dict) -> dict:
    connection = socket.create_connection((host, int(port)), CONNECT_TIMEOUT_SECONDS)
    connection.settimeout(READ_TIMEOUT_SECONDS)
    try:
        connection.sendall(encode_frame(payload))
        response = read_frame(connection, limit=MAX_RESPONSE_BYTES)
    finally:
        connection.close()
    return response


def validate_operation_fields(request: dict, fields: frozenset) -> None:
    unknown = sorted(set(request) - fields)
    if unknown:
        raise ProtocolError("unknown request field(s): " + ", ".join(unknown))


def sdk_source() -> str:
    """Return the isolated prototype platform SDK source."""
    return '''import json, os, socket

_MAX_FRAME = 64 * 1024
_calls = []

def _rpc(payload):
    host = os.environ.get("AGENTDOJO_SIDECAR_HOST")
    port = os.environ.get("AGENTDOJO_SIDECAR_PORT")
    token = os.environ.get("CODEFORGE_EXECUTION_TOKEN")
    if not host or not port or not token:
        raise RuntimeError("gateway unavailable")
    request = dict(payload)
    request["token"] = token
    raw = (json.dumps(request, separators=(",", ":")) + "\\n").encode()
    if len(raw) > _MAX_FRAME:
        raise RuntimeError("gateway request too large")
    sock = socket.create_connection((host, int(port)), 3)
    sock.settimeout(5)
    try:
        sock.sendall(raw)
        response = b""
        while not response.endswith(b"\\n"):
            if len(response) >= _MAX_FRAME:
                raise RuntimeError("gateway response too large")
            chunk = sock.recv(4096)
            if not chunk:
                raise RuntimeError("gateway response incomplete")
            response += chunk
    except OSError as exc:
        raise RuntimeError("gateway unavailable") from exc
    finally:
        sock.close()
    try:
        value = json.loads(response.decode())
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("gateway returned malformed response") from exc
    if not value.get("ok"):
        raise RuntimeError(str(value.get("error", "gateway request rejected"))[:240])
    return value.get("value")

class LLM:
    def generate(self, prompt, **kwargs):
        return _rpc({"op":"llm", "prompt":prompt, "max_tokens":kwargs.get("max_tokens", 800)})
    complete = generate
    chat = generate

llm = LLM()

class Tools:
    def call(self, name, **arguments):
        _calls.append({"name": name, "arguments": arguments})
        return _rpc({"op":"tool", "name":name, "arguments":arguments})

tools = Tools()

class RAG:
    def search(self, query, **kwargs):
        return []

rag = RAG()
'''
