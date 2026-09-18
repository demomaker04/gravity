# CodeForge — Agentic AI Engineering Practice MVP

An executable, provider-agnostic practice environment for agent builders. The repository started as a static dashboard prototype; the MVP now adds a Python API, SQLite persistence, authenticated users, challenge seeding, a Docker-first sandbox adapter, controlled mock LLM/tools, deterministic execution telemetry, scoring, and submission history.

## Run locally

```bash
cd /Users/rounakranjan/leetcode
python3 server.py
```

Open http://127.0.0.1:8000. The server creates `codeforge.db` and seeds all 40 challenges automatically. The first 10 are executable. Use **Create account** in the top-right navigation; authentication uses an HttpOnly `cf_session` cookie. Signup immediately establishes the session.

```bash
curl -c /tmp/codeforge-cookie -X POST http://127.0.0.1:8000/api/auth/signup \\
  -H 'Content-Type: application/json' \\
  -d '{"email":"you@example.com","password":"dev-password"}'
```

Challenge #5, **Tool Selection Agent**, is the first real evaluator. Candidate code must define `agent(user_request)` and can use `from platform_sdk import llm, tools`. `Run` evaluates five visible cases; `Submit` evaluates those plus twelve server-side hidden cases. The browser receives only visible test names/results and aggregate score/metrics.

The Challenge #5 editor starts with an intentionally incomplete scaffold. The trusted reference implementation is kept server-side for evaluator validation only; it is not part of the challenge API, frontend bundle, or sandbox workspace. Leaving the scaffold unchanged produces a low score and the candidate-facing message `Your agent is not implemented.`

Challenge #6, **Structured Output**, uses the same explicit entry point: `agent(user_request: str) -> dict`. Its five visible and five hidden cases evaluate `category`, `priority`, and `summary`. Candidate `print()` calls are captured as console output; only the returned dictionary is evaluated.

The challenge workspace is a three-panel developer view: problem and contract on the left, Monaco Python editing in the center when the CDN is available (with an offline textarea fallback), and execution results on the right. Run output includes separate `stdout` and `stderr` sections, while candidate-facing runtime errors omit host/container paths and infrastructure tracebacks.

Executable challenges define `entry_point`, `entry_signature`, and `starter_code` in the challenge record. The first ten challenges each have a distinct `starter.py`; the runner reads the declared entry point, and the browser loads/reset/persists that challenge's starter rather than applying a generic template.

The runner uses an execution-scoped Unix-socket gateway. Provider credentials remain in the backend; the candidate receives only a short-lived execution credential. The gateway enforces provider choice, tool allowlists, LLM/tool call budgets, and records telemetry. When Docker is installed, build the sandbox image and the runner automatically uses a network-disabled container:

```bash
docker build -f Dockerfile.sandbox -t codeforge-sandbox:latest .
docker compose up --build
```

The Docker path is the intended security boundary. Do not treat the local fallback as production-grade isolation.

## Architecture

```text
Browser
  ↓ JSON API + bearer session
Python API ─── SQLite (users, challenges, submissions, executions, progress)
  ↓ execution request
Execution runner ─── Docker sandbox (network=none, cpu/memory/pids/time limits)
  ↓ candidate SDK
Controlled LLM gateway / provider abstraction   Mock tools + datasets
  ↓
Trusted evaluator → visible + hidden tests → score + telemetry → submission history
```

`LLM_PROVIDER` and `LLM_MODEL` are configuration points. The default mock provider is deterministic and requires no secret. For a real Hugging Face call, copy `.env.example`, set `LLM_PROVIDER=huggingface`, `LLM_MODEL=HuggingFaceH4/zephyr-7b-beta`, and set `HF_TOKEN` in the shell/environment running the backend. The token is never placed in the sandbox environment.

## API

`GET /api/challenges`, `GET /api/challenges/{slug}`, `POST /api/auth/signup`, `POST /api/auth/login`, `POST /api/auth/logout`, `GET /api/auth/me`, `POST /api/executions` with `{slug, code, mode: run|submit}`, `GET /api/executions/{id}`, `GET /api/submissions/{id}`, `POST /api/submissions`, `GET /api/submissions`, and `GET /api/progress`.

The browser sends credentialed requests with `credentials: include`. User-specific APIs derive ownership from the server-side session; frontend-provided user IDs are not trusted. If serving the frontend from another origin, set `FRONTEND_ORIGIN` to that exact origin (never `*`) and keep `COOKIE_SECURE=0` only for plain-HTTP local development. Set `COOKIE_SECURE=1` behind HTTPS in production.

Hidden tests live only in the database and are removed by `public_challenge()` before responses. Candidate SDK access is limited to `llm`, the allowed mock tool surface, and `rag.search`.

## Extending

Add a challenge tuple to `CHALLENGE_NAMES`, then replace its generated starter/tests with a trusted evaluator definition. Add tools inside `SDK_CODE` and include only their names in a challenge's `allowed_tools`. For production, split `server.py` into API, queue, gateway, sandbox, evaluator, and repository services and use PostgreSQL.

## Verification

```bash
node --check app.js
python3 -m py_compile server.py
python3 -m unittest -v test_mvp.py test_auth.py
```

The environment used to build this MVP does not have Docker or an LLM credential installed, so Docker isolation and a provider-backed Hugging Face call require the setup above. The default local mock provider is real executable SDK behavior and has been used to exercise the end-to-end request → gateway → tools/LLM → hidden evaluation → score → submission path. The local subprocess fallback is for development only; do not expose it to untrusted users.
