import json
import secrets
import shutil
import socket
import subprocess
import tempfile
import threading
import time
from pathlib import Path

import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.challenge import Challenge
from ..models.execution import Execution
from ..config import get_settings
from ..services.auth import now
from ..evaluator.cases import (
    evaluate, evaluate_structured, evaluate_first_llm,
    VISIBLE_CASES, HIDDEN_CASES,
    STRUCTURED_VISIBLE_CASES, STRUCTURED_HIDDEN_CASES,
    FIRST_LLM_VISIBLE_CASES, FIRST_LLM_HIDDEN_CASES,
)

REDACTED = "[REDACTED_EXECUTION_CREDENTIAL]"

ACME_DATA = {
    "C123": {"customer_id": "C123", "name": "John Smith", "email": "john@example.com", "status": "active"},
    "C456": {"customer_id": "C456", "name": "Maya Patel", "email": "maya@example.com", "status": "active"},
}
ACME_ORDERS = {
    "O1001": {"order_id": "O1001", "customer_id": "C123", "status": "shipped", "total": 89.0, "items": ["Keyboard"]},
    "O1002": {"order_id": "O1002", "customer_id": "C123", "status": "delivered", "total": 49.0, "items": ["Mouse"]},
    "O2001": {"order_id": "O2001", "customer_id": "C456", "status": "processing", "total": 129.0, "items": ["Monitor"]},
}

SDK_GATEWAY_CODE = r'''import json, os, socket
def _rpc(payload):
    path=os.environ.get("CODEFORGE_GATEWAY_SOCKET"); token=os.environ.get("CODEFORGE_EXECUTION_TOKEN")
    if not path or not token: raise RuntimeError("CodeForge gateway unavailable")
    s=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM); s.settimeout(20); s.connect(path); s.sendall((json.dumps({**payload,"token":token})+"\n").encode()); raw=b""
    while not raw.endswith(b"\n"):
        chunk=s.recv(65536)
        if not chunk: break
        raw+=chunk
    s.close(); response=json.loads(raw.decode() or "{}")
    if not response.get("ok"): raise RuntimeError(response.get("error","gateway error"))
    return response.get("value")
class LLM:
    def generate(self,prompt,**kwargs): return _rpc({"op":"llm","prompt":prompt,"max_tokens":kwargs.get("max_tokens",800)})
    complete=generate; chat=generate
llm=LLM()
class Tools:
    def call(self,name,**arguments): return _rpc({"op":"tool","name":name,"arguments":arguments})
tools=Tools()
class RAG:
    def search(self,query,**kwargs): return []
rag=RAG()
'''


def acme_tool(name, arguments):
    if not isinstance(arguments, dict):
        return {"ok": False, "error": "arguments must be an object"}
    if name == "get_customer":
        cid = arguments.get("customer_id")
        if not cid:
            return {"ok": False, "error": "customer_id is required"}
        if cid == "CFAIL":
            return {"ok": False, "error": "upstream customer service unavailable", "retryable": True}
        return {"ok": True, "data": ACME_DATA.get(cid), "error": None if cid in ACME_DATA else "customer not found"}
    if name == "get_orders":
        cid = arguments.get("customer_id")
        if not cid:
            return {"ok": False, "error": "customer_id is required"}
        return {"ok": True, "data": [o for o in ACME_ORDERS.values() if o["customer_id"] == cid], "error": None}
    if name == "get_order":
        oid = arguments.get("order_id")
        if not oid:
            return {"ok": False, "error": "order_id is required"}
        return {"ok": True, "data": ACME_ORDERS.get(oid), "error": None if oid in ACME_ORDERS else "order not found"}
    if name == "create_ticket":
        if not arguments.get("customer_id") or not arguments.get("issue"):
            return {"ok": False, "error": "customer_id and issue are required"}
        return {"ok": True, "data": {"ticket_id": "T-1001", "status": "created", "customer_id": arguments["customer_id"], "issue": arguments["issue"]}, "error": None}
    if name == "issue_refund":
        if not arguments.get("order_id") or arguments.get("amount") is None:
            return {"ok": False, "error": "order_id and amount are required"}
        return {"ok": True, "data": {"refund_id": "R-1001", "order_id": arguments["order_id"], "amount": arguments["amount"], "status": "approved"}, "error": None}
    if name == "send_email":
        if not arguments.get("customer_id") or not arguments.get("message"):
            return {"ok": False, "error": "customer_id and message are required"}
        return {"ok": True, "data": {"event_id": "E-1001", "status": "queued"}, "error": None}
    return {"ok": False, "error": "tool is not allowed"}


def redact(value, credentials):
    if isinstance(value, str):
        for c in credentials:
            if c:
                value = value.replace(c, REDACTED)
        return value
    if isinstance(value, list):
        return [redact(i, credentials) for i in value]
    if isinstance(value, dict):
        return {redact(k, credentials): redact(v, credentials) for k, v in value.items()}
    return value


class ExecutionGateway:
    def __init__(self, socket_path, token, allowed_tools, budget, settings, expires_at):
        self.socket_path = socket_path
        self.token = token
        self.allowed_tools = set(allowed_tools)
        self.budget = budget
        self.settings = settings
        self.expires_at = expires_at
        self.llm_calls = 0
        self.token_usage = 0
        self.calls = []
        self.failed_tools = 0
        self.stop = False

    def start(self):
        self.server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.server.bind(self.socket_path)
        self.server.listen(8)
        self.server.settimeout(0.25)
        threading.Thread(target=self._listen, daemon=True).start()

    def _listen(self):
        while not self.stop:
            try:
                conn, _ = self.server.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            threading.Thread(target=self._handle, args=(conn,), daemon=True).start()

    def _handle(self, conn):
        try:
            raw = b""
            while not raw.endswith(b"\n"):
                chunk = conn.recv(65536)
                if not chunk:
                    break
                raw += chunk
            req = json.loads(raw.decode())
            if req.get("token") != self.token:
                raise PermissionError("invalid execution credential")
            if time.time() >= self.expires_at:
                raise PermissionError("execution credential expired")
            if req.get("op") == "llm":
                with self.budget["lock"]:
                    if self.budget["llm_calls"] >= self.settings.max_llm_calls:
                        self.budget["limit_hit"] = "LLM_CALL_LIMIT_EXCEEDED"
                        raise RuntimeError("LLM_CALL_LIMIT_EXCEEDED")
                    self.budget["llm_calls"] += 1
                    self.llm_calls += 1
                from ..llm import get_provider
                text = get_provider(self.settings).generate(req.get("prompt", ""))
                self.token_usage += len(text.split())
                response = {"ok": True, "value": text}
            elif req.get("op") == "tool":
                name = req.get("name")
                args = req.get("arguments", {})
                if name not in self.allowed_tools:
                    raise PermissionError("tool is not allowed for this challenge")
                with self.budget["lock"]:
                    if self.budget["tool_calls"] >= self.settings.max_tool_calls:
                        self.budget["limit_hit"] = "TOOL_CALL_LIMIT_EXCEEDED"
                        raise RuntimeError("TOOL_CALL_LIMIT_EXCEEDED")
                    self.budget["tool_calls"] += 1
                self.calls.append({"name": name, "arguments": args})
                value = acme_tool(name, args)
                self.failed_tools += not value.get("ok", False)
                response = {"ok": True, "value": value}
            else:
                raise PermissionError("unsupported gateway operation")
        except Exception as exc:
            response = {"ok": False, "error": str(exc)}
        try:
            conn.sendall((json.dumps(response) + "\n").encode())
        finally:
            conn.close()

    def close(self):
        self.stop = True
        try:
            self.server.close()
        except Exception:
            pass


class ExecutionService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.settings = get_settings()

    async def execute(self, user_id: int, slug: str, code: str, mode: str = "run") -> dict:
        if mode not in {"run", "submit"}:
            raise ValueError("invalid execution mode")

        result = await self.db.execute(select(Challenge).where(Challenge.slug == slug))
        challenge = result.scalar_one_or_none()
        if not challenge or not challenge.executable:
            raise ValueError("challenge is not executable yet")

        loop = asyncio.get_running_loop()
        execution_result = await loop.run_in_executor(
            None, self._run_sync, user_id, challenge, code, mode
        )

        execution = Execution(
            id=execution_result["execution_id"],
            user_id=user_id,
            challenge_id=challenge.id,
            started_at=now(),
            ended_at=now(),
            status=execution_result["status"],
            duration_ms=execution_result["duration_ms"],
            llm_calls=execution_result["llm_calls"],
            tool_calls=execution_result["tool_calls"],
            token_usage=execution_result["token_usage"],
            tests_passed=execution_result["tests_passed"],
            tests_total=execution_result["tests_total"],
            score=execution_result["score"],
            result_json=json.dumps(execution_result),
        )
        self.db.add(execution)
        await self.db.commit()
        return execution_result

    def _run_sync(self, user_id: int, challenge: Challenge, code: str, mode: str) -> dict:
        settings = self.settings
        started = time.time()
        execution_id = secrets.token_hex(12)
        expires_at = started + settings.max_execution_time

        structured = challenge.slug == "structured-output"
        first_llm = challenge.slug == "first-llm-call"
        visible_cases = STRUCTURED_VISIBLE_CASES if structured else FIRST_LLM_VISIBLE_CASES if first_llm else VISIBLE_CASES
        hidden_cases = STRUCTURED_HIDDEN_CASES if structured else FIRST_LLM_HIDDEN_CASES if first_llm else HIDDEN_CASES
        cases = visible_cases if mode != "submit" else visible_cases + hidden_cases

        budget = {"llm_calls": 0, "tool_calls": 0, "limit_hit": None, "lock": threading.Lock()}
        results = []
        statuses = []

        for case in cases:
            token = secrets.token_urlsafe(24)
            result = self._run_case(code, challenge, case, budget, expires_at, token)
            results.append(result)
            statuses.append(result["status"])

        evaluator_fn = evaluate_structured if structured else evaluate_first_llm if first_llm else evaluate
        evaluation = evaluator_fn(
            results, mode == "submit",
            budget["llm_calls"], budget["tool_calls"],
            round(time.time() - started, 2),
            settings.max_llm_calls, settings.max_tool_calls, settings.max_execution_time,
            bool(budget["limit_hit"])
        )

        status = "TIMEOUT" if "TIMEOUT" in statuses else ("FAILED" if "FAILED" in statuses else "COMPLETED")
        public_count = len(visible_cases)

        feedback = (
            "Your agent is not implemented." if any(x.get("error") == "NOT_IMPLEMENTED" for x in results)
            else "Required function not found. Define agent(user_request: str) -> dict." if any(x.get("error") == "MISSING_ENTRY_POINT" for x in results)
            else "Execution completed." if status == "COMPLETED"
            else "Some test executions failed."
        )

        stdout = "\n".join(x.get("stdout", "") for x in results[:public_count]).strip()[:settings.max_output_size]
        stderr = "\n".join(x.get("stderr", "") for x in results[:public_count]).strip()[:settings.max_output_size]
        console_text = "stdout\n" + (stdout or "No stdout.") + "\n\nstderr\n" + (stderr or "No errors.")

        case_tokens = [secrets.token_urlsafe(24) for _ in cases]
        return redact({
            "execution_id": execution_id,
            "status": status,
            "duration_ms": round((time.time() - started) * 1000),
            "llm_calls": budget["llm_calls"],
            "tool_calls": budget["tool_calls"],
            "token_usage": sum(x.get("token_usage", 0) for x in results),
            "tests_passed": evaluation["tests_passed"],
            "tests_total": evaluation["tests_total"],
            "score": evaluation["score"],
            "breakdown": evaluation["breakdown"],
            "test_results": evaluation["tests"][:public_count],
            "feedback": feedback,
            "console": {"stdout": stdout, "stderr": stderr},
            "output": console_text[:settings.max_output_size],
        }, case_tokens)

    def _run_case(self, code, challenge, case, budget, expires_at, token):
        if time.time() >= expires_at:
            return {"status": "TIMEOUT", "output": None, "stdout": "", "stderr": "Execution timed out.", "tool_calls": [], "llm_calls": 0, "token_usage": 0, "failed_tools": 0}

        settings = self.settings
        work = Path(tempfile.mkdtemp(prefix="codeforge-"))
        gateway_dir = Path(tempfile.mkdtemp(prefix="codeforge-gateway-"))
        sock = gateway_dir / "gateway.sock"

        gateway = ExecutionGateway(str(sock), token, json.loads(challenge.allowed_tools), budget, settings, expires_at)
        gateway.start()

        sdk = work / "platform_sdk"
        sdk.mkdir()
        (sdk / "__init__.py").write_text(SDK_GATEWAY_CODE)
        (work / "candidate.py").write_text(code)

        entry_point = challenge.entry_point or "agent"
        entry_signature = challenge.entry_signature or f"{entry_point}(user_request: str) -> dict"
        harness = (
            f'import candidate, json, os, sys\n'
            f'entry=getattr(candidate, {entry_point!r}, None)\n'
            f'if not callable(entry):\n'
            f'    print("CONTRACT_ERROR: submission must define {entry_signature}", file=sys.stderr)\n'
            f'    raise SystemExit(2)\n'
            f'try:\n'
            f'    result=entry(os.environ["CF_INPUT"])\n'
            f'    print("RESULT_JSON:"+json.dumps(result))\n'
            f'except Exception as exc:\n'
            f'    print("CANDIDATE_ERROR: "+str(exc)[:500], file=sys.stderr)\n'
            f'    raise SystemExit(1)\n'
        )

        env = {
            "PATH": "/usr/bin:/bin",
            "PYTHONPATH": str(work),
            "CF_INPUT": case["input"],
            "CODEFORGE_GATEWAY_SOCKET": str(sock),
            "CODEFORGE_EXECUTION_TOKEN": token,
        }
        docker = shutil.which("docker")
        cmd = ["python3", "-c", harness]
        if docker:
            cmd = [
                docker, "run", "--rm", "--network=none", "--cpus=0.5", "--memory=512m",
                "--pids-limit=64", "--read-only", "--tmpfs", "/tmp:rw,noexec,nosuid,size=32m",
                "-v", f"{work}:/workspace:rw", "-v", f"{gateway_dir}:/run/codeforge:rw",
                settings.sandbox_image, "-c", harness,
            ]
            env = {
                "PATH": "/usr/local/bin:/usr/bin:/bin",
                "CF_INPUT": case["input"],
                "CODEFORGE_GATEWAY_SOCKET": "/run/codeforge/gateway.sock",
                "CODEFORGE_EXECUTION_TOKEN": token,
            }

        error = None
        try:
            deadline = max(0.1, expires_at - time.time())
            proc = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True, timeout=deadline)
            stdout = redact(proc.stdout[:settings.max_output_size], [token])
            stderr = redact(proc.stderr[:settings.max_output_size], [token])
            raw = (stdout + "\n" + stderr)[:settings.max_output_size]
            parsed = None
            for line in raw.splitlines():
                if line.startswith("RESULT_JSON:"):
                    try:
                        parsed = json.loads(line[12:])
                    except json.JSONDecodeError:
                        pass
            status = "COMPLETED" if proc.returncode == 0 else "FAILED"
            error = "NOT_IMPLEMENTED" if proc.returncode == 0 and parsed is None else ("MISSING_ENTRY_POINT" if "CONTRACT_ERROR" in stderr else None)
        except subprocess.TimeoutExpired:
            stdout = ""
            stderr = "Execution timed out."
            parsed = None
            status = "TIMEOUT"
        finally:
            gateway.close()
            shutil.rmtree(work, ignore_errors=True)
            shutil.rmtree(gateway_dir, ignore_errors=True)

        if status == "FAILED":
            stderr = "\n".join(
                line for line in stderr.splitlines()
                if not line.startswith("Traceback") and not line.startswith("  File ")
            )[:settings.max_output_size]

        return {
            "status": status,
            "output": parsed,
            "stdout": stdout,
            "stderr": stderr,
            "tool_calls": gateway.calls,
            "llm_calls": gateway.llm_calls,
            "token_usage": gateway.token_usage,
            "failed_tools": gateway.failed_tools,
            "error": error,
        }
