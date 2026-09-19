# CodeForge — Agentic AI Engineering Practice

A full-stack practice environment for AI engineers. Build and evaluate real agent systems involving LLMs, tool calling, RAG, and production AI patterns.

## Stack

- **Backend** — FastAPI, SQLAlchemy (async), PostgreSQL, Alembic
- **Frontend** — React 18, TypeScript, Vite
- **Execution** — Docker sandbox (network-isolated), Unix socket gateway, controlled LLM/tool access
- **Dev** — Everything runs via Docker Compose with hot reload

---

## Running locally (dev)

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running

### 1. Clone and configure

```bash
git clone <your-repo-url>
cd codeforge
cp .env.example .env
```

### 2. Start everything

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build
```

This starts three containers:

| Service | URL | Notes |
|---|---|---|
| Frontend | http://localhost:5173 | React + Vite with HMR |
| Backend API | http://localhost:8000 | FastAPI with auto-reload |
| PostgreSQL | localhost:5432 | Persisted via Docker volume |

The database schema is created and all 40 challenges are seeded automatically on first boot.

### 3. Create an account

Open http://localhost:5173, click **Create account**, and sign up. The session is stored in an HttpOnly cookie.

Or via curl:

```bash
curl -c /tmp/cf-cookie -X POST http://localhost:8000/api/auth/signup \
  -H 'Content-Type: application/json' \
  -d '{"email":"you@example.com","password":"devpassword"}'
```

---

## Hot reload

| What you edit | Effect |
|---|---|
| Any file in `backend/` | Uvicorn reloads automatically |
| Any file in `frontend/src/` | Vite HMR updates the browser instantly |
| `docker-compose*.yml` or `Dockerfile` | Re-run `docker compose ... up --build` |

---

## Environment variables

Copy `.env.example` to `.env` and adjust as needed:

```bash
POSTGRES_PASSWORD=devpassword   # Postgres password
LLM_PROVIDER=mock               # mock | huggingface
LLM_MODEL=mock-agent            # model name for HuggingFace
HF_TOKEN=                       # required if LLM_PROVIDER=huggingface
COOKIE_SECURE=false             # set to true behind HTTPS
FRONTEND_ORIGIN=http://localhost:5173
```

The default `mock` provider is deterministic and requires no API key — everything works out of the box.

To use a real Hugging Face model:

```bash
LLM_PROVIDER=huggingface
LLM_MODEL=HuggingFaceH4/zephyr-7b-beta
HF_TOKEN=hf_your_token_here
```

---

## Running in production

```bash
docker compose up --build
```

This builds optimised images (multi-stage) and serves the React app via nginx on port 80. nginx proxies `/api` requests to the backend.

| Service | Port |
|---|---|
| App (nginx + React) | http://localhost:80 |
| Backend API (internal) | port 8000 (not exposed externally) |
| PostgreSQL (internal) | not exposed externally |

For a real deployment, point `DATABASE_URL` at a managed Postgres instance (Supabase, Neon, RDS) and set `COOKIE_SECURE=true` behind HTTPS.

---

## Project structure

```
codeforge/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI app + lifespan
│   │   ├── config.py        # Settings (pydantic-settings)
│   │   ├── database.py      # SQLAlchemy async engine
│   │   ├── models/          # ORM models
│   │   ├── schemas/         # Pydantic request/response schemas
│   │   ├── routers/         # Route handlers (auth, challenges, executions, submissions, progress)
│   │   ├── services/        # Business logic (auth, execution)
│   │   ├── evaluator/       # Trusted server-side evaluator
│   │   ├── execution/       # Execution identity
│   │   ├── llm.py           # LLM provider abstraction (mock / HuggingFace)
│   │   └── seed.py          # Challenge seeding
│   ├── migrations/          # Alembic migrations
│   ├── Dockerfile
│   └── pyproject.toml
│
├── frontend/
│   ├── src/
│   │   ├── api/             # Typed fetch wrappers
│   │   ├── features/        # Auth, Dashboard, Challenges, Editor, Progress
│   │   ├── components/      # Layout, ProtectedRoute
│   │   ├── hooks/           # useAuth
│   │   └── types/           # Shared TypeScript types
│   ├── Dockerfile
│   ├── nginx.conf
│   └── vite.config.ts
│
├── docker-compose.yml       # Production-like
├── docker-compose.dev.yml   # Dev overrides (hot reload, exposed ports)
└── .env.example
```

---

## API routes

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/api/auth/signup` | — | Create account |
| POST | `/api/auth/login` | — | Sign in |
| POST | `/api/auth/logout` | ✓ | Sign out |
| GET | `/api/auth/me` | — | Current user |
| GET | `/api/challenges` | — | List all challenges |
| GET | `/api/challenges/{slug}` | — | Get challenge detail |
| POST | `/api/executions` | ✓ | Run or submit code |
| GET | `/api/executions/{id}` | ✓ | Get execution result |
| POST | `/api/submissions` | ✓ | Save a submission |
| GET | `/api/submissions` | ✓ | List submissions |
| GET | `/api/progress` | ✓ | Get progress + skill matrix |

Interactive API docs available at http://localhost:8000/docs when running locally.

---

## Database migrations

Alembic is configured for schema migrations. After changing a model:

```bash
# Generate a migration
docker compose exec backend alembic revision --autogenerate -m "describe your change"

# Apply migrations
docker compose exec backend alembic upgrade head
```

---

## Sandbox security

When Docker is available, candidate code runs in a network-isolated container with CPU, memory, PID, and time limits. Provider credentials never enter the sandbox — access goes through a Unix socket gateway scoped to the execution lifetime.

The local subprocess fallback (when Docker is not installed) is for development only.
