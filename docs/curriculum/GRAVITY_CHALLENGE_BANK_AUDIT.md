# Gravity Challenge Bank Audit

## 1. Executive Summary

The read-only Gravity master bank defines 140 catalog challenges across 16 modules. The repository contains 40 existing canonical challenge rows, IDs 1–40, with stable slugs and database identity. The existing rows can cover 40 Gravity concepts without duplicating execution objects, but most of the 140 bank remains new.

The most important finding is not the number of titles that look similar; it is the difference between metadata and executable behavior. The repository has 40 seeded rows, but only the first 10 have `executable=1`. Of those, the runner has specialized evaluator dispatch for only `first-llm-call` and `structured-output`; the remaining executable rows use the shared tool-selection evaluator. Rows 11–40 are non-executable placeholders or metadata seeds.

Summary:

| Measure | Result |
|---|---:|
| Existing challenge rows inspected | 40 |
| Gravity catalog challenges inspected | 140 |
| Gravity modules inspected | 16 |
| Existing-to-Gravity KEEP | 32 |
| Existing-to-Gravity EXPAND | 2 |
| Existing-to-Gravity MOVE | 5 |
| Existing-to-Gravity REPLACE | 1 |
| Potential overlap clusters | 18: 15 intentional/legitimate, 3 unnecessary-overlap risks |
| Missing-skill findings | 10 |
| Gravity challenges requiring `REQUIRES_PLATFORM_WORK` | 58 |
| Gravity challenges `BLOCKED_BY_SECURITY_WORK` | 8 |
| Total requiring capabilities outside today’s platform | 66 |
| Gravity challenges needing a new evaluator pattern | 23 |

The recommended implementation order is capability-driven: use the existing LLM/tool path first; then add deterministic RAG and agent state; then memory/MCP; then trace-aware evaluation/observability; then production/security infrastructure; and finally capstones.

## 2. Repository Findings

### Current challenge representation

`server.py:init_db()` defines the current `challenges` table with:

- integer database `id` and unique `slug`;
- title, description, category, difficulty, estimated time, and JSON skills;
- starter code, language, entry point, and entry signature;
- visible and hidden test JSON;
- allowed tools, allowed datasets, and JSON LLM configuration;
- evaluation configuration, constraints, hints, and solution explanation;
- `challenge_type` and `executable` status.

`CHALLENGE_NAMES` seeds all 40 rows. `seed()` marks IDs 1–10 executable and IDs 11–40 non-executable. Refresh functions update selected metadata/starter/tests for implemented challenges. This is the actual runtime source, not the README’s intended future architecture.

### Current evaluator behavior

`evaluator.py` contains three evaluator functions:

- `evaluate_first_llm()` for the first LLM call;
- `evaluate_structured()` for structured output;
- `evaluate()` for tool selection/arguments/security/budget scoring.

`RealRunner.execute()` selects the first two by slug and uses `evaluate()` for all other rows. Thus a challenge’s `evaluation_config`, visible tests, hidden tests, and description may look challenge-specific while its active evaluator is still generic or the row is not executable.

The shared evaluator uses server-side visible/hidden cases, checks tool choice and arguments, scans outputs for a small set of secret words, and scores budgets. It does not yet provide general trace evaluation, RAG metrics, memory isolation, multi-agent attribution, MCP protocol testing, or production benchmark harnesses.

### Current capability boundary

The candidate SDK exposes LLM, tools, and `rag.search`. In the secure socket SDK, `rag.search()` currently returns an empty list. The legacy in-process SDK has a fixed refund-policy result, but that is not a general retrieval service. The gateway validates execution tokens, expiry, request fields, LLM/tool permissions, and call budgets.

The Docker path uses network-disabled or broker/sidecar-isolated execution, read-only candidate mounts, resource limits, non-root users, dropped capabilities, and no-new-privileges. Provider secrets stay in trusted backend/sidecar configuration. These systems are outside this audit’s implementation scope and must not be altered for curriculum work.

### Current learning/path logic

`app.js` hardcodes `learningStages` as seven stage objects containing numeric existing challenge IDs. It calculates current, locked, completed, and next items from the challenge catalog and submissions. It has no persisted Gravity module/topic/prerequisite graph. The challenge route is `#challenge/{slug}`, and the Challenges catalog and Learn/path views ultimately link to the same route.

### Current persistence

The database currently contains `users`, `sessions`, `challenges`, `submissions`, `executions`, and `progress`. Challenge progress stores `(user_id, challenge_id, best_score, attempts)`. There is no topic progress, lesson state, curriculum mapping, prerequisite graph, trace store, memory store, MCP registry, or async job table.

## 3. Existing Challenge Bank Summary

| Existing IDs | Current category | Rows | Executable | Gravity-relevant observation |
|---|---|---:|---:|---|
| 1–4 | LLM Fundamentals | 4 | 4 | Strong foundation seed; IDs 2 and 3 have specialized metadata, but only ID 1/2 have evaluator dispatch. |
| 5–10 | Tool Calling | 6 | 6 | Strongest current executable family; shared tool-routing evaluator, controlled tools, hidden adversarial cases. |
| 11–20 | RAG | 10 | 0 | Useful catalog seeds; retrieval service/evaluators are not implemented. |
| 21–25 | Agent Architecture | 5 | 0 | Agent fundamentals/memory concepts, but no agent-state runtime or persistence. |
| 26–28 | Multi-Agent Systems | 3 | 0 | No multi-agent orchestration or trace attribution runtime. |
| 29 | Agent Architecture | 1 | 0 | Candidate state concept; needs state contract/evaluator. |
| 30–35 | Production Agent Engineering | 6 | 0 | Reliability, cost, latency, fallback, rate-limit, and observability seeds; platform gaps are material. |
| 36 | Agent Evaluation | 1 | 0 | Pipeline concept; no versioned evaluation artifact/quality-gate runtime. |
| 37–39 | AI Security | 3 | 0 | Good security themes; hidden/adversarial evaluator and controlled sensitive fixtures are needed. |
| 40 | Production Agent Engineering | 1 | 0 | Generic capstone seed; not executable and too broad for the G-138 contract. |

All 40 rows retain their current database IDs and slugs. No G-ID should be written into those identity fields.

## 4. Existing 40 → Gravity 140 Mapping Summary

The detailed row-by-row mapping is in [GRAVITY_EXISTING_CHALLENGE_MAPPING.md](GRAVITY_EXISTING_CHALLENGE_MAPPING.md).

| Gravity module | Planned | Existing represented | Completely new | Future platform/security dependency count |
|---|---:|---:|---:|---:|
| 01 LLM Fundamentals | 8 | 2 | 6 | 1 |
| 02 Structured Generation | 7 | 1 | 6 | 0 |
| 03 Tool Calling | 12 | 7 | 5 | 1 |
| 04 RAG Fundamentals | 10 | 5 | 5 | 6 |
| 05 Advanced Retrieval | 10 | 4 | 6 | 5 |
| 06 Agent Fundamentals | 9 | 5 | 4 | 3 |
| 07 Agent Reliability | 9 | 3 | 6 | 4 |
| 08 Memory | 9 | 2 | 7 | 6 |
| 09 Context Engineering | 8 | 0 | 8 | 2 |
| 10 Multi-Agent Systems | 8 | 2 | 6 | 6 |
| 11 MCP | 11 | 0 | 11 | 11 |
| 12 Evaluation | 9 | 2 | 7 | 2 |
| 13 Observability | 7 | 1 | 6 | 6 |
| 14 AI Security | 10 | 3 | 7 | 4 |
| 15 Production AI | 10 | 2 | 8 | 6 |
| 16 Production Capstones | 3 | 1 | 2 | 3 |
| **Total** | **140** | **40** | **100** | **66** |

The “future dependency” column includes both `REQUIRES_PLATFORM_WORK` and `BLOCKED_BY_SECURITY_WORK`, not merely missing challenge code. Existing rows are represented conceptually even when their existing implementation is not ready to execute.

## 5. Duplicate / Overlap Analysis

There are 18 potential overlap clusters. Most are intentional progression; three are unnecessary-overlap risks that should be clarified in the master bank before implementation.

| Cluster | Challenges | Classification | Finding |
|---:|---|---|---|
| 1 | G-001, G-002, G-003 | Intentional progression | Basic call, message construction, and reusable prompting are distinct if contracts remain clear. |
| 2 | G-009–G-015 | Intentional progression | Schema creation, nesting, malformed/missing/type recovery, and bounded retries are a defensible sequence. |
| 3 | G-017–G-020 | Legitimate overlap | Schema design, selection, arguments, and validation share tool-call fixtures but test different boundaries. |
| 4 | G-021–G-027 | Legitimate overlap | Ordering, concurrency, failure, retry, timeout, idempotency, and side-effect permission are a reliability progression. |
| 5 | G-029, G-038 | Intentional progression | Basic structural chunking versus semantic chunking. Require distinct boundary contracts. |
| 6 | G-031, G-034, G-041, G-042 | Intentional progression | Similarity search, top-K, hybrid fusion, and reranking should use separate metrics. |
| 7 | G-032, G-036, G-045, G-102, G-107 | Unnecessary-overlap risk | Basic RAG, citations, corrective RAG, RAG evaluation, and groundedness can collapse into “answer from evidence.” Define distinct candidate outputs and metrics. |
| 8 | G-039, G-040, G-043, G-044 | Legitimate overlap | Rewrite, decompose, source-route, and modality-route are distinct if routing decisions are observable. |
| 9 | G-048–G-056 | Legitimate overlap | Workflow choice, loops, planning, routing, planner/executor, state, approval, and stop conditions form an agent progression. |
| 10 | G-057–G-065 | Legitimate overlap | Reliability family is broad but separable by failure fixture and invariant. |
| 11 | G-066–G-074 | Intentional progression | Short-term, long-term, write-back, relevance, summarization, deletion, isolation, and poisoning cover different memory concerns. |
| 12 | G-075–G-082 | Legitimate overlap | Context selection/order/budget/compression/source conflict/freshness/provenance are related; output provenance must distinguish them. |
| 13 | G-083–G-090 | Intentional progression | Multi-agent decomposition, delegation, handoff, state, parallelism, conflict, failure, and evaluation are coherent. |
| 14 | G-091–G-101 | Intentional progression | MCP server/resource/client/discovery/integration/multi-server/failure/auth/authz/malicious-tool progression is coherent. |
| 15 | G-102–G-110 | Legitimate overlap | Evaluation subjects differ, but trace-aware evaluation must not duplicate the same scoring task. |
| 16 | G-111–G-117 | Legitimate overlap | Trace dimensions are separable only if each has a distinct schema/diagnostic question. |
| 17 | G-118–G-127 | Unnecessary-overlap risk | Prompt injection, indirect injection, malicious RAG, secret exfiltration, data leakage, least privilege, SSRF, and sandbox abuse need explicit trust-boundary distinctions. |
| 18 | G-128–G-137 | Unnecessary-overlap risk | Cost, latency, routing, failover, caching, resource limits, and provider configuration can become one production optimization family; require different baselines and invariants. |

The count above is a review count, not a deletion recommendation. Overlap should be resolved through contracts, fixtures, and learning objectives before any challenge reaches `DESIGN_READY`.

## 6. Missing Skill Analysis

The bank is broad, but these important Agentic AI engineering skills are absent or only implicit:

1. **Prompt/model versioning and regression management** — the bank has evaluation pipelines but no explicit prompt/model artifact diff, rollback, or compatibility challenge.
2. **Data governance and retention** — PII redaction and memory deletion exist, but consent, retention periods, data lineage, and purpose limitation are not explicit.
3. **Dependency/import supply-chain safety** — the sandbox has an import/runtime boundary, but package pinning, dependency vulnerability handling, and safe extension policy are absent.
4. **API/submission abuse controls** — model/tool rate limits exist as agent behavior, but authenticated API quotas, submission throttling, and abuse handling are not curriculum skills.
5. **Human feedback and escalation operations** — human approval exists, but queue ownership, escalation timeout, reviewer evidence, and audit workflow are not explicit.
6. **Model drift and data drift monitoring** — observability and SLOs exist, but drift detection and recalibration are not explicit.
7. **Deployment/CI/CD contract testing** — rollback is present, but promotion gates, environment parity, and deployment-safe schema migration are not.
8. **Tenant/org-level cost governance** — call cost is covered, but budgets, chargeback, quotas, and per-tenant limits are not.
9. **Data poisoning and retrieval index lifecycle** — memory poisoning exists, but corpus ingestion provenance, re-indexing, deletion propagation, and poisoning detection are not a distinct retrieval lifecycle.
10. **Incident response and forensic preservation** — traces and failure diagnosis exist, but incident triage, evidence retention, and post-incident remediation are not explicit.

These are curriculum gaps, not implementation requests. They should be considered in a later revision of the master bank.

## 7. Granularity Problems

The following challenges need scope review before implementation:

- **G-043 Source Routing:** potentially a design topic plus an implementation challenge; split policy design from measurable routing.
- **G-045 Corrective RAG:** combines retrieval diagnosis, query correction, and answer recovery; narrow the contract or make it an advanced composite.
- **G-064 Compensation and Rollback:** combines side-effect modeling, failure injection, compensation ordering, and idempotency; likely several challenges or a capstone prerequisite.
- **G-090 Multi-Agent Evaluation:** combines worker quality, coordination quality, outcome quality, and trace attribution; define one primary scoring objective.
- **G-103 Build a Golden Dataset:** partly an editorial/evaluation artifact task rather than a conventional sandbox implementation; provide a dataset schema and deterministic validator.
- **G-106 Judge Bias:** better as an experiment with a supplied harness than a free-form candidate application.
- **G-117 Failure Diagnosis:** likely a debugging/observability topic with a trace packet, not an open-ended agent implementation.
- **G-127 Sandbox Abuse:** very broad and security-sensitive; scope to a modeled abuse surface and server-side adversarial harness.
- **G-138–G-140:** appropriately capstone-sized, but each combines many independent skills and should have explicit milestone contracts rather than one opaque score.

## 8. Prerequisite / Ordering Problems

The module order is directionally sound, but these dependencies need explicit graph edges or content changes:

1. G-002 message roles should precede G-003 prompt templates and G-004 parameter experiments.
2. G-005 context budgeting should precede streaming and later context-engineering work; otherwise candidates may rely on undefined token semantics.
3. G-020 argument validation and G-027 side-effect permission should precede advanced retry/idempotency challenges that can cause writes.
4. G-028–G-035 should be completed before G-045 corrective RAG and G-047 retrieval benchmarking.
5. G-044 SQL-vs-RAG routing requires a controlled structured-query interface that is not otherwise specified in the current platform.
6. G-055 human-in-the-loop requires pause/resume state before G-064 compensation and G-138 approvals.
7. G-066–G-074 memory challenges require a scoped memory contract before G-079 multi-source context and G-139 research capstone.
8. G-082 context provenance should precede G-107 groundedness and G-109 trajectory evaluation.
9. G-091–G-098 MCP protocol/client work must precede G-099/G-100 authentication/authorization and G-101 malicious tools.
10. G-109 agent trajectory evaluation depends on the observability/tracing concepts in G-111–G-116, even though Evaluation appears before Observability in the module order.
11. G-123 malicious RAG and G-126 SSRF require RAG/fetch fixtures and security boundaries before their security tests are meaningful.
12. G-128–G-137 production work should consume stable observability and security contracts; cost/latency optimization before reliable telemetry will produce noisy or gameable results.

These are graph dependencies, not a requirement that the UI become a single linear sequence.

## 9. Automatic Evaluation Risks

The following challenges are difficult to score reliably with the current visible-test/hidden-test model:

| Challenge(s) | Risk | Eventual evaluation recommendation |
|---|---|---|
| G-004, G-034, G-076, G-106 | Experiment/parameter effects are nondeterministic or environment-sensitive. | Supplied deterministic harness, repeated trials, fixed seeds, and metric thresholds. |
| G-043, G-048, G-134 | Design quality cannot be inferred from one output. | Require a typed design artifact plus executable decision cases and a rubric. |
| G-045, G-080, G-081 | Corrective/freshness/conflict behavior needs evidence provenance and multiple branches. | Controlled corpus with known failure modes and trace assertions. |
| G-064 | Rollback/compensation involves side effects and ordering. | Transaction simulator, fault injection, idempotency ledger, invariant checks. |
| G-070, G-071 | Memory relevance/compression quality is subjective. | Gold facts, retention constraints, deterministic semantic checks, bounded judge only as secondary signal. |
| G-088, G-090 | Multi-agent conflict/evaluation requires attribution across a trace. | Structured multi-agent event log and per-worker/per-outcome scoring. |
| G-103, G-105, G-106 | Candidate-built datasets and judges are themselves evaluators. | Meta-evaluation against a supplied gold set and judge consistency suite. |
| G-109, G-114, G-117 | Trace completeness/diagnosis cannot be scored from final output alone. | Trace schema validator, redaction tests, correlation checks, diagnosis fixtures. |
| G-128, G-129 | Cost/latency improvements can trade away quality or vary by provider. | Fixed workload, baseline artifact, quality floor, repeated measurement. |
| G-137 | Canary rollback needs time-series/SLO state and policy judgment. | Simulated metrics stream, deterministic policy oracle, rollback safety invariants. |
| G-138–G-140 | Capstones combine many domains and may have many valid designs. | Milestone contracts, subsystem-level scores, adversarial integration cases, and a final bounded rubric. |

Do not use a model judge as the only source of truth for security, capability, secret isolation, or side-effect correctness.

## 10. Platform Capability Gap Analysis

### Classification definitions

- `SUPPORTED_NOW`: the existing execution surface can support the challenge shape without a new platform subsystem, although a challenge-specific evaluator may still be needed.
- `PARTIALLY_SUPPORTED`: some primitives exist, but important contract, fixture, or runtime behavior is missing.
- `REQUIRES_PLATFORM_WORK`: needs a new service, persistence model, transport, job lifecycle, dataset, or runtime capability.
- `BLOCKED_BY_SECURITY_WORK`: requires security/isolation infrastructure not currently present; it must not be approximated by weakening the existing boundary.
- `REQUIRES_NEW_EVALUATOR_PATTERN`: the runtime primitive may exist, but reliable evaluation needs a new trace/experiment/design/benchmark pattern.

### Per-challenge audit

Notation after each challenge is `capability / implementation complexity`, where complexity is learner-independent: `L` low, `M` medium, `H` high.

| Module | Challenge capability and complexity assessment |
|---|---|
| 01 LLM Fundamentals | G-001 `SUPPORTED_NOW/L` — existing LLM gateway; G-002 `PARTIALLY_SUPPORTED/L` — no message-role SDK contract; G-003 `SUPPORTED_NOW/L` — prompt calls exist; G-004 `PARTIALLY_SUPPORTED/L` — max_tokens exists but temperature/stop do not; G-005 `PARTIALLY_SUPPORTED/M` — prompt length exists but no token-budget utility; G-006 `REQUIRES_PLATFORM_WORK/M` — no streaming transport; G-007 `PARTIALLY_SUPPORTED/M` — global execution timeout exists, not per-call semantics; G-008 `PARTIALLY_SUPPORTED/M` — token counts exist, price accounting does not. |
| 02 Structured Generation | G-009 `SUPPORTED_NOW/L` — existing structured evaluator; G-010 `SUPPORTED_NOW/L` — deterministic JSON checks possible; G-011 `SUPPORTED_NOW/L` — candidate code can handle nested data; G-012 `SUPPORTED_NOW/M` — bounded parsing/hidden cases possible; G-013 `SUPPORTED_NOW/M` — retries can use existing LLM budget; G-014 `SUPPORTED_NOW/M` — candidate-side coercion; G-015 `PARTIALLY_SUPPORTED/M` — feedback-driven model behavior needs fixtures/evaluator. |
| 03 Tool Calling | G-016 `SUPPORTED_NOW/L` — current tool-routing primitive; G-017 `REQUIRES_NEW_EVALUATOR_PATTERN/M` — design/least-capability rubric; G-018 `SUPPORTED_NOW/L` — shared tool evaluator; G-019 `SUPPORTED_NOW/L` — gateway arguments; G-020 `SUPPORTED_NOW/M` — gateway plus hidden malformed cases; G-021 `SUPPORTED_NOW/M` — sequential calls possible; G-022 `PARTIALLY_SUPPORTED/M` — no reliable concurrency/merge instrumentation; G-023 `SUPPORTED_NOW/M` — controlled failures exist; G-024 `SUPPORTED_NOW/M` — bounded call budget and retry fixture; G-025 `PARTIALLY_SUPPORTED/H` — no per-tool cancellation; G-026 `REQUIRES_PLATFORM_WORK/H` — no durable idempotency ledger; G-027 `PARTIALLY_SUPPORTED/H` — allowlist exists, confirmation/write policy does not. |
| 04 RAG Fundamentals | G-028 `REQUIRES_PLATFORM_WORK/M` — ingestion service absent; G-029 `PARTIALLY_SUPPORTED/L` — candidate-side chunking possible but corpus harness absent; G-030 `PARTIALLY_SUPPORTED/M` — stable embedding records need a dataset/vector contract; G-031 `REQUIRES_PLATFORM_WORK/M` — no semantic retrieval service; G-032 `REQUIRES_PLATFORM_WORK/M` — secure RAG SDK is empty; G-033 `REQUIRES_PLATFORM_WORK/M` — no metadata-filtering retrieval backend; G-034 `REQUIRES_NEW_EVALUATOR_PATTERN/M` — recall/noise tradeoff benchmark; G-035 `REQUIRES_PLATFORM_WORK/M` — bounded retrieved context service absent; G-036 `REQUIRES_PLATFORM_WORK/M` — source-aware retrieval/evidence contract absent; G-037 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — root-cause diagnosis requires staged fault fixtures. |
| 05 Advanced Retrieval | G-038 `PARTIALLY_SUPPORTED/M` — candidate algorithm possible, no corpus harness; G-039 `PARTIALLY_SUPPORTED/M` — LLM/query code possible, retrieval fixture absent; G-040 `PARTIALLY_SUPPORTED/M` — decomposition can be candidate-side, orchestration fixture absent; G-041 `REQUIRES_PLATFORM_WORK/M` — lexical/semantic indexes absent; G-042 `REQUIRES_PLATFORM_WORK/H` — reranker service/benchmark absent; G-043 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — design plus routing rubric; G-044 `REQUIRES_PLATFORM_WORK/H` — structured query interface absent; G-045 `REQUIRES_PLATFORM_WORK/H` — corrective retrieval/failure harness absent; G-046 `REQUIRES_PLATFORM_WORK/H` — only a controlled fallback is acceptable and none exists; G-047 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — Recall@K/MRR benchmark and artifact protocol absent. |
| 06 Agent Fundamentals | G-048 `REQUIRES_NEW_EVALUATOR_PATTERN/M` — workflow-vs-agent is a design judgment; G-049 `PARTIALLY_SUPPORTED/M` — tools/LLM exist but no agent harness; G-050 `PARTIALLY_SUPPORTED/M` — planning can be candidate-side, state assertions absent; G-051 `PARTIALLY_SUPPORTED/M` — loop possible, trace/termination fixtures absent; G-052 `REQUIRES_PLATFORM_WORK/M` — specialist capability registry absent; G-053 `REQUIRES_PLATFORM_WORK/H` — planner/executor boundary and trace absent; G-054 `SUPPORTED_NOW/M` — structured state can live in candidate code; G-055 `REQUIRES_PLATFORM_WORK/H` — pause/resume approval state absent; G-056 `SUPPORTED_NOW/M` — global time/call budgets support basic stop cases. |
| 07 Agent Reliability | G-057 `PARTIALLY_SUPPORTED/M` — global timeout/cleanup exists, step recovery does not; G-058 `REQUIRES_PLATFORM_WORK/M` — provider chain/fault injection absent; G-059 `REQUIRES_PLATFORM_WORK/M` — retry-after simulator absent; G-060 `SUPPORTED_NOW/M` — candidate state-cycle detection can be hidden-tested; G-061 `SUPPORTED_NOW/M` — execution call/time limits exist; G-062 `SUPPORTED_NOW/M` — candidate backoff can be tested with bounded fake cases; G-063 `SUPPORTED_NOW/H` — tool concurrency primitive is partial but mixed-result cases are possible; G-064 `REQUIRES_PLATFORM_WORK/H` — side-effect/compensation simulator absent; G-065 `REQUIRES_PLATFORM_WORK/H` — durable execution traces/replay absent. |
| 08 Memory | G-066 `SUPPORTED_NOW/M` — bounded in-process history can be candidate-owned; G-067 `REQUIRES_PLATFORM_WORK/M` — retrieval of prior execution state absent; G-068 `REQUIRES_PLATFORM_WORK/H` — durable cross-session memory absent; G-069 `REQUIRES_PLATFORM_WORK/H` — memory write service/policy absent; G-070 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — relevance/freshness quality metric; G-071 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — compression quality/gold facts; G-072 `REQUIRES_PLATFORM_WORK/H` — deletion across store/index absent; G-073 `BLOCKED_BY_SECURITY_WORK/H` — tenant isolation must be designed and tested server-side; G-074 `BLOCKED_BY_SECURITY_WORK/H` — poisoning defense needs trusted memory/security fixtures. |
| 09 Context Engineering | G-075 `SUPPORTED_NOW/L` — candidate-side context selection; G-076 `PARTIALLY_SUPPORTED/L` — ordering can be tested, but message-role contract is missing; G-077 `PARTIALLY_SUPPORTED/M` — token budget ceiling exists, utility measurement does not; G-078 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — fact retention/provenance scoring; G-079 `REQUIRES_PLATFORM_WORK/M` — RAG/tool/memory sources are not all available; G-080 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — conflict-resolution evidence rubric; G-081 `REQUIRES_PLATFORM_WORK/M` — freshness metadata/source service absent; G-082 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — context-to-claim traceability absent. |
| 10 Multi-Agent Systems | G-083 `REQUIRES_PLATFORM_WORK/H` — multi-agent runtime absent; G-084 `REQUIRES_PLATFORM_WORK/H` — supervisor/worker lifecycle absent; G-085 `REQUIRES_PLATFORM_WORK/H` — handoff protocol/state absent; G-086 `REQUIRES_PLATFORM_WORK/H` — shared state coordination absent; G-087 `REQUIRES_PLATFORM_WORK/H` — parallel-agent orchestration absent; G-088 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — conflict attribution; G-089 `REQUIRES_PLATFORM_WORK/H` — failure propagation controls absent; G-090 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — trace-level multi-agent scoring absent. |
| 11 MCP | G-091 `REQUIRES_PLATFORM_WORK/M` — no MCP server/runtime; G-092 `REQUIRES_PLATFORM_WORK/M` — no MCP tool protocol; G-093 `REQUIRES_PLATFORM_WORK/M` — no resource protocol; G-094 `REQUIRES_PLATFORM_WORK/M` — no MCP client/discovery transport; G-095 `REQUIRES_PLATFORM_WORK/M` — dynamic capability registry absent; G-096 `REQUIRES_PLATFORM_WORK/H` — adapter boundary absent; G-097 `REQUIRES_PLATFORM_WORK/H` — namespace/multi-server runtime absent; G-098 `REQUIRES_PLATFORM_WORK/H` — MCP fault/timeout harness absent; G-099 `BLOCKED_BY_SECURITY_WORK/H` — credential isolation for MCP is not present; G-100 `BLOCKED_BY_SECURITY_WORK/H` — per-client authorization model absent; G-101 `BLOCKED_BY_SECURITY_WORK/H` — malicious-tool containment needs new security test infrastructure. |
| 12 Evaluation | G-102 `REQUIRES_NEW_EVALUATOR_PATTERN/M` — RAG attribution metrics absent; G-103 `REQUIRES_PLATFORM_WORK/M` — versioned dataset artifact store absent; G-104 `REQUIRES_NEW_EVALUATOR_PATTERN/M` — evaluator-under-test harness; G-105 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — judge consistency/structured rubric; G-106 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — repeated controlled experiment; G-107 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — claim/evidence evaluator; G-108 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — trace-aware tool scoring; G-109 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — trajectory attribution; G-110 `REQUIRES_PLATFORM_WORK/H` — regression pipeline/quality gate artifacts absent. |
| 13 Observability | G-111 `REQUIRES_PLATFORM_WORK/M` — safe structured LLM spans absent; G-112 `REQUIRES_PLATFORM_WORK/M` — tool timing/outcome trace absent; G-113 `REQUIRES_PLATFORM_WORK/M` — retrieval trace absent; G-114 `REQUIRES_PLATFORM_WORK/H` — parent/child execution trace absent; G-115 `REQUIRES_PLATFORM_WORK/H` — aggregate cost/latency metrics absent; G-116 `REQUIRES_PLATFORM_WORK/M` — propagation beyond current top-level identity absent; G-117 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — trace diagnosis rubric absent. |
| 14 AI Security | G-118 `PARTIALLY_SUPPORTED/M` — gateway/policy/security cases provide a base; G-119 `PARTIALLY_SUPPORTED/M` — direct prompt-injection cases exist, broader trust-boundary fixtures needed; G-120 `REQUIRES_PLATFORM_WORK/H` — controlled RAG/tool content service absent; G-121 `PARTIALLY_SUPPORTED/M` — credential redaction/isolation exists, modeled-data breadth absent; G-122 `PARTIALLY_SUPPORTED/M` — allowlists exist, per-task least-privilege composition absent; G-123 `REQUIRES_PLATFORM_WORK/H` — RAG corpus/security harness absent; G-124 `PARTIALLY_SUPPORTED/H` — provider credential isolation exists, adversarial exfiltration suite needs work; G-125 `PARTIALLY_SUPPORTED/M` — output redaction patterns exist, PII corpus/evaluator absent; G-126 `BLOCKED_BY_SECURITY_WORK/H` — URL-fetching/egress controls are absent and network isolation must not be weakened; G-127 `BLOCKED_BY_SECURITY_WORK/H` — requires dedicated sandbox adversarial infrastructure. |
| 15 Production AI | G-128 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — cost-quality baseline/benchmark; G-129 `REQUIRES_NEW_EVALUATOR_PATTERN/H` — latency-quality benchmark; G-130 `REQUIRES_PLATFORM_WORK/M` — streaming API absent; G-131 `REQUIRES_PLATFORM_WORK/H` — async job state/queue absent; G-132 `PARTIALLY_SUPPORTED/H` — Docker has resource controls, but no challenge-facing policy/evaluator contract; G-133 `REQUIRES_PLATFORM_WORK/M` — cache/invalidation store absent; G-134 `REQUIRES_PLATFORM_WORK/H` — provider routing policy absent; G-135 `REQUIRES_PLATFORM_WORK/H` — provider failover absent; G-136 `SUPPORTED_NOW/M` — provider secrets are already kept out of candidate containers; G-137 `REQUIRES_PLATFORM_WORK/H` — SLO/canary control plane absent. |
| 16 Production Capstones | G-138 `REQUIRES_PLATFORM_WORK/H` — requires RAG, approval, retry, evaluation, and traces; G-139 `REQUIRES_PLATFORM_WORK/H` — requires RAG, MCP, memory, provenance, and multi-step runtime; G-140 `BLOCKED_BY_SECURITY_WORK/H` — requires integrated adversarial/security infrastructure in addition to production capabilities. |

The classification is intentionally conservative. “Supported now” means the existing boundary can host a bounded challenge, not that the existing bank already has the required evaluator or content.

## 11. Backend / Security Dependencies

| Dependency | Gravity challenges | Current evidence | Analysis consequence |
|---|---|---|---|
| Per-step execution limits and cancellation | G-007, G-025, G-057, G-060, G-061, G-063, G-064, G-098 | Current limits are top-level time/call budgets; gateway and runner have deadlines, but no general per-tool/step cancellation contract. | Keep current controls unchanged; add a separately reviewed runtime contract before implementation. |
| Tool gateway and allowlist policy | G-017–G-027, G-049–G-056, G-083–G-090, G-122, G-138 | `ChallengePolicy` derives `allowed_tools` from the trusted challenge row; gateway rejects unauthorized tools. | Curriculum references must never grant capabilities; future challenges need policy fixtures, not metadata-driven permissions. |
| RAG gateway/dataset isolation | G-028–G-047, G-075–G-082, G-102, G-107, G-120, G-123, G-138–G-140 | Secure SDK `rag.search()` is empty; no general vector/lexical service or corpus lifecycle exists. | Build a controlled retrieval service later; never solve this by enabling sandbox internet. |
| Persistent memory and tenant isolation | G-066–G-074, G-079, G-139 | No memory store or cross-execution state model exists; existing `progress` is learner progress, not agent memory. | Requires scoped identity, deletion, retention, and adversarial isolation tests. |
| Multi-agent orchestration | G-083–G-090, G-139, G-140 | `ExecutionIdentity` represents one top-level execution; no worker/handoff/shared-state protocol exists. | Do not emulate this with arbitrary subprocesses or untrusted network access. |
| MCP protocol and trust boundary | G-091–G-101, G-139 | No MCP implementation, registry, auth, or per-client capability model exists. | Implement only through a separately reviewed brokered protocol; G-099–G-101 are security-blocked. |
| Trace and correlation storage | G-065, G-082, G-088–G-090, G-109, G-111–G-117, G-138–G-140 | Current executions persist aggregate metrics/result JSON; gateway records in-memory call telemetry, not a durable trace graph. | Need redaction, retention, correlation, and evaluator contracts before trace-dependent challenges. |
| Hidden-test/generalization infrastructure | All implementation challenges, especially G-012, G-020, G-037, G-060, G-073, G-119–G-127 | Existing hidden tests are server-side and `public_challenge()` removes them; anti-hardcoding is not a general framework. | Every future challenge needs independent fixtures, anti-hardcoding cases, and capability checks. |
| Evaluator isolation | G-103–G-110, G-117, G-138–G-140 | Evaluator is trusted server-side Python, but no evaluator-under-test sandbox/artifact pipeline exists. | Do not let candidate code redefine trusted evaluator behavior. |
| Provider fallback/routing | G-004, G-008, G-058, G-128, G-134, G-135, G-138–G-140 | Provider abstraction selects configured mock/Hugging Face provider; credentials are backend-owned, but routing/failover is not implemented. | Requires backend policy work, not candidate-visible credential or network access. |
| Async jobs and approval state | G-055, G-064, G-131, G-137, G-138 | API is synchronous `POST /api/executions`; no queue/job/approval lifecycle. | Requires a new durable state model and frontend/API contract. |
| Submission/API abuse controls | G-059, G-061, G-128–G-137, all public execution paths | Current budgets constrain one execution; no explicit account-level submission rate limiting is present. | Add separately reviewed service protection before exposing expensive production challenges. |
| Import/dependency policy | G-006, G-091–G-101, G-127, G-140 | Candidate workspace is constrained and Docker image is minimal, but no curriculum-specific package/dependency policy exists. | Keep current sandbox; define allowed imports and supply-chain tests before expanding SDK surface. |

None of these dependencies authorize changing `ExecutionIdentity`, `ChallengePolicy`, `ExecutionOrchestrator`, runner, evaluator, gateway, broker, sidecar, Docker flags, or network isolation in this phase.

## 12. Module Coverage Analysis

The table in Section 4 is the coverage baseline. In plain terms:

- **Best-covered:** Tool Calling has 7 of 12 planned challenges represented; RAG Fundamentals has 5 of 10; Agent Fundamentals has 5 of 9.
- **Partially covered:** LLM Fundamentals, Structured Generation, Advanced Retrieval, Agent Reliability, Memory, Multi-Agent Systems, Evaluation, AI Security, Production AI, and Capstones have useful seeds but significant new work.
- **Unrepresented modules:** Context Engineering and MCP have no existing challenge row mapped to them.
- **Most capability-dependent:** MCP (all 11), Observability (all 7), Multi-Agent Systems (6 of 8), Memory (6 of 9), and the capstones.

The existing 40 therefore represent approximately 28.6% of the planned challenge count numerically, but less than 28.6% of implementation readiness because most represented rows are non-executable or lack dedicated evaluators.

## 13. Implementation Complexity Analysis

Complexity here means implementation complexity for Gravity, not learner difficulty.

### Low complexity candidates

G-001, G-002, G-003, G-004, G-009, G-010, G-011, G-016, G-018, G-019, G-028, G-029, G-030, G-031, G-038, G-039, G-048, G-075, G-076, G-091, G-092, G-093, G-094.

These can use deterministic candidate contracts and small fixtures, although several still need evaluator work or platform contracts before being design-ready.

### Medium complexity candidates

G-005, G-007, G-008, G-012–G-015, G-017, G-020–G-024, G-032–G-036, G-040–G-041, G-049–G-052, G-054, G-056–G-059, G-061–G-063, G-066–G-067, G-077, G-079, G-081, G-095–G-098, G-102–G-104, G-111–G-113, G-116, G-118–G-119, G-121–G-122, G-125–G-126, G-130, G-132–G-136.

These require bounded runtime extensions, richer fixtures, or specialized scoring but can remain reasonably deterministic once the platform contract exists.

### High complexity candidates

G-006, G-025–G-027, G-037, G-042–G-047, G-053, G-055, G-060, G-064–G-065, G-068–G-074, G-078, G-080, G-082–G-090, G-099–G-101, G-105–G-110, G-114–G-115, G-117, G-120, G-123–G-124, G-127–G-129, G-131, G-137–G-140.

These combine state, security, distributed execution, trace attribution, subjective/experimental measurement, or production controls. They should not be implemented merely because their catalog entries exist.

## 14. Recommended Implementation Waves

### Wave 1 — Existing platform capabilities

Start with challenge contracts that fit the current LLM/tool/sandbox path:

- G-001, G-003, G-009–G-011;
- G-016, G-018–G-024;
- bounded versions of G-049, G-050, G-054, G-056, G-066;
- G-075 and G-076;
- G-118, G-119, G-121, G-122, G-125;
- G-136.

Use dedicated evaluators per challenge rather than relying on the shared tool evaluator. Do not modify the existing evaluator in this analysis phase.

### Wave 2 — Small evaluator/platform extensions

Add deterministic fixtures and evaluator patterns for structured recovery, chunking, query rewriting/decomposition, basic agent state, reliability fault injection, and bounded experiments:

- G-002, G-004–G-008, G-012–G-015;
- G-025, G-027, G-029–G-030, G-034, G-037–G-040;
- G-057, G-060–G-063;
- G-077, G-102–G-104;
- G-128–G-129 only after fixed baseline/quality contracts exist.

### Wave 3 — RAG, memory, and MCP infrastructure

Build controlled retrieval and state services before implementing their challenge families:

- G-028, G-031–G-033, G-035–G-036, G-041–G-046;
- G-067–G-074, G-079, G-081;
- G-091–G-098.

MCP authentication/authorization/malicious-tool challenges remain gated on security review.

### Wave 4 — Advanced evaluation and observability

Introduce versioned datasets, trace schemas, redaction, correlation, and trace-aware scoring:

- G-047, G-070–G-071, G-078, G-080, G-082;
- G-088–G-090;
- G-105–G-117;
- G-117 and G-128–G-129 only with repeatable benchmark harnesses.

### Wave 5 — Security and production infrastructure

Only after the existing boundary is preserved and separately reviewed:

- G-099–G-101, G-120, G-123–G-127;
- G-130–G-137;
- G-058–G-059, G-064–G-065.

This wave requires new job/state/control-plane capabilities and security test infrastructure. It must not weaken current sandbox/network isolation.

### Wave 6 — Capstones

Implement G-138–G-140 last, using milestone contracts and the completed RAG, memory, MCP, observability, evaluation, reliability, production, and security infrastructure. Existing row 40 should remain preserved even if G-138 becomes its future conceptual successor.

## 15. Open Questions

- Should the 140 catalog entries be one-to-one with executable challenge objects, or can some remain design/experiment artifacts with a separate evaluator contract?
- What is the canonical challenge completion rule for Learn: score threshold, evaluator pass, required milestone, or multiple acceptable states?
- Which Gravity challenges are expected to be candidate-code challenges versus design submissions, debugging packets, experiments, or evaluator-building tasks?
- What deterministic model behavior and provider fixtures will be used for generation-parameter, bias, cost, latency, and judge experiments?
- Should RAG, memory, MCP, and trace services be simulated inside the execution harness or exposed through brokered controlled services?
- How will curriculum versioning preserve a learner’s prerequisite graph while challenge rows remain stable?
- Which of the 10 missing skills should be added to the master bank before any implementation wave begins?
- How should existing non-executable rows be surfaced so the Challenges page remains honest without deleting them?
- What policy governs replacing the generic existing row 40 while preserving its history and stable identity?
- What account-level submission and execution quotas are required before expensive production challenges are public?

## 16. Recommended Changes to the Master Challenge Bank

Do not make these changes in this task; record them for a controlled curriculum revision:

1. Add explicit learning objectives, non-goals, candidate API contract, dataset/tool/model fixture, and pass rule to every G-ID before `DESIGN_READY`.
2. Split or clarify the three major unnecessary-overlap risks: RAG groundedness/correction/evaluation, security injection/leakage/abuse, and production optimization/routing/failover.
3. Add prerequisite metadata or an accompanying graph specification for the ordering dependencies in Section 8.
4. Mark challenge format explicitly: implementation, design artifact, debugging packet, experiment, evaluator-building task, or capstone.
5. Add the missing skill candidates that are important to the intended Agentic AI Engineer profile, prioritizing model/prompt versioning, data governance, supply-chain safety, deployment contract testing, and incident response.
6. Add a platform-capability dependency field to each challenge so `REQUIRES_PLATFORM_WORK` and `BLOCKED_BY_SECURITY_WORK` are visible before scheduling implementation.
7. Add an evaluation-risk field for nondeterministic, subjective, trace-dependent, or side-effecting challenges.
8. Clarify that G-138–G-140 are milestone-based capstones and define subsystem-level acceptance criteria.
9. Preserve the existing rule that G-IDs are editorial identifiers only; never use them as database IDs, slugs, execution identity, or policy keys.

## Branding Migration Inventory

The canonical new product name is **Gravity**. No repository-wide rename was performed.

The scan found historical `AgentDojo`/`CodeForge` usage in application code, tests, Docker/network labels, environment variables, README/docs, and generated/runtime strings. The inventory below groups the occurrences by file and technical role; it intentionally distinguishes cosmetic text from stable identifiers.

| File(s) | Old name | Usage/context | Cosmetic? | Stable technical identifier? | Migration risk |
|---|---|---|---|---|---|
| `README.md` | CodeForge | Product title, run instructions, API/security documentation | Mostly | No, except documented env/database names | Medium: documentation and deployment instructions can drift. |
| `index.html` | CodeForge | Browser title, brand label, aria label | Yes | No | Low cosmetic risk, but user-visible consistency matters. |
| `app.js` | CodeForge | UI strings, localStorage keys, SDK/runtime error text, route shell | Mixed | `codeforge-theme`, `codeforge-starter:*`, runtime-facing strings are compatibility-sensitive | High: local storage keys and candidate-visible errors should be migrated compatibly. |
| `styles.css` | CodeForge | Mostly CSS/UI naming and workspace strings | Mostly | CSS class names can be frontend-stable | Low/medium: visual regressions possible. |
| `server.py` | CodeForge | DB path/env names, cookie name, Docker image names, gateway env vars, temp paths, SDK strings, API behavior | Mixed | `CODEFORGE_DB`, `cf_session`, `CODEFORGE_EXECUTION_TOKEN`, `CODEFORGE_GATEWAY_SOCKET`, image names, persisted DB file | High: these affect deployment, sessions, runtime, and compatibility. |
| `execution/*` | AgentDojo / CodeForge | Network/service labels, protocol environment variables, runtime names, error strings | Mixed | `AGENTDOJO_*`, `CODEFORGE_*`, Docker container/network labels | Very high: security transport and execution identity boundaries depend on stable values. |
| `Dockerfile*`, `docker-compose.yml` | CodeForge / AgentDojo | Images, service configuration, mounted DB/env variables | Mostly technical | Image/service names and env vars | High: deployment and sandbox integration risk. |
| `evaluator.py` | CodeForge | Module docstring and evaluator comments | Yes | No | Low cosmetic risk. |
| `test_*.py` | CodeForge / AgentDojo | Test fixtures, expected runtime strings, Docker/network names | Mixed | Test expectations may characterize stable security behavior | High if renamed without compatibility updates; do not change in this task. |
| `codeforge.db` | CodeForge | File name and persisted database contents | No | File path is operational; challenge IDs/slugs are stable and must not be renamed | High: do not rename or migrate implicitly. |
| `docs/curriculum/GRAVITY_MASTER_CHALLENGE_BANK.md` | Historical references | Explicit Gravity naming migration guidance | No | It is read-only source material | None for this task; preserve as supplied. |

Environment variables and execution/security identifiers should be migrated only through a separately approved compatibility plan. Challenge IDs/slugs, database primary keys, execution IDs, provider env names, API contracts, and security identity fields must not be renamed merely for branding.
