# Gravity V2 Final Curriculum Validation

## Executive Summary

This validation used the actual V2 master file, the two supporting curriculum reports, the V1 master file, the SQLite challenge catalog, and the repository’s evaluator/execution/frontend code. No production code, database content, tests, execution/security components, or curriculum source files were modified.

The V2 bank has the intended cardinality and identifier coverage:

- 150 challenge headings;
- every ID G-001 through G-150 exactly once;
- 150 unique slugs;
- 150 unique titles;
- 16 modules, with every challenge placed under exactly one module.

However, V2 is not ready to freeze because it has structural and graph-integrity defects:

1. The G-140 block is corrupted. Its Evaluation focus line contains the lifecycle, branding migration, and stale V1 next-step text inline, so the master document is not cleanly parseable as a challenge catalog.
2. The document declares only `Standard`, `Elevated`, and `High` evaluation-risk labels, but G-141–G-150 introduce ten unregistered free-form risk values.
3. G-109 is in Module 12 but has hard prerequisites G-111, G-112, and G-116 from Module 13.
4. G-149 is in Module 05 but has hard prerequisites G-081 from Module 09 and G-123 from Module 14.
5. Several capstone and evaluator challenges are labeled primarily as evaluator-pattern work even though the current platform lacks the RAG, trace, multi-agent, memory, or versioned-artifact runtime they require. V2 needs an explicit primary/secondary capability dependency convention.

Recommendation: `CHANGES_REQUIRED_BEFORE_FREEZE`.

## Structural Validation

### V2 document structure

The V2 file declares 150 challenges and 16 modules, and the heading scan confirms both counts. Module counts are:

| Module | Planned challenges |
|---|---:|
| 01 LLM Fundamentals | 8 |
| 02 Structured Generation | 7 |
| 03 Tool Calling | 12 |
| 04 RAG Fundamentals | 10 |
| 05 Advanced Retrieval | 11 |
| 06 Agent Fundamentals | 10 |
| 07 Agent Reliability | 9 |
| 08 Memory | 9 |
| 09 Context Engineering | 8 |
| 10 Multi-Agent Systems | 8 |
| 11 MCP | 11 |
| 12 Evaluation | 10 |
| 13 Observability | 8 |
| 14 AI Security | 12 |
| 15 Production AI | 14 |
| 16 Production Capstones | 3 |
| **Total** | **150** |

### Structural findings

| Severity | Finding | Validation result |
|---|---|---|
| BLOCKER | G-140 block corruption | At `GRAVITY_MASTER_CHALLENGE_BANK_V2.md:3523–3548`, the Evaluation focus value contains `\## Challenge lifecycle`, the branding migration, and the stale “Map these 140 challenges” text. Those sections are outside the intended challenge field but are embedded in its value. |
| BLOCKER | Stale content embedded in G-140 | The embedded text refers to V1’s 140 challenges and repeats sections that correctly appear later in the file. Remove/reconstruct the G-140 block before treating V2 as a valid source document. |
| IMPORTANT | Single-valued capability labels hide compound dependencies | Several challenges need both a new platform subsystem and a new evaluator pattern, but V2 permits only one primary label. Add a secondary dependency field or document precedence. |
| IMPORTANT | Prerequisite hardness is not represented | Every listed prerequisite is syntactically treated as a hard prerequisite, while many are only useful background. V2 should distinguish hard, recommended, and optional prerequisites. |

## ID and Slug Validation

| Check | Result |
|---|---:|
| Total challenge headings | 150 |
| Unique IDs | 150 |
| Missing IDs from G-001…G-150 | 0 |
| Duplicate IDs | 0 |
| Unique slugs | 150 |
| Duplicate slugs | 0 |
| Unique titles | 150 |
| Duplicate titles | 0 |

No identifier or title problems were found. The ten additions use distinct IDs, slugs, and titles:

| ID | Slug | Title |
|---|---|---|
| G-141 | `prompt-model-version-regression` | Prompt and Model Version Regression |
| G-142 | `data-governance-and-retention` | Data Governance and Retention |
| G-143 | `dependency-supply-chain-safety` | Dependency and Supply-Chain Safety |
| G-144 | `api-submission-abuse-controls` | API and Submission Abuse Controls |
| G-145 | `human-escalation-operations` | Human Escalation Operations |
| G-146 | `model-data-drift-monitoring` | Model and Data Drift Monitoring |
| G-147 | `deployment-contract-ci-quality-gates` | Deployment Contract and CI Quality Gates |
| G-148 | `tenant-cost-governance` | Tenant Cost Governance |
| G-149 | `retrieval-index-lifecycle-poisoning` | Retrieval Index Lifecycle and Poisoning |
| G-150 | `incident-response-and-forensics` | Incident Response and Forensics |

The G-IDs remain editorial identifiers and do not conflict with existing database IDs/slugs. This is correct.

## Module Validation

All 16 intended module headings exist. Each of the 150 challenge headings occurs between exactly one module heading and the next; no challenge is unassigned or assigned to two modules.

### Proposed conceptual corrections

These are proposed placement corrections only; nothing was moved.

| Severity | Challenge | Current module | Proposed module | Reason |
|---|---|---|---|---|
| IMPORTANT | G-149 Retrieval Index Lifecycle and Poisoning | 05 Advanced Retrieval | 14 AI Security or 15 Production AI | It combines retrieval lifecycle operations with poisoning defense, but its hard prerequisites include G-123 in Module 14. Keeping it in Module 05 makes the learning sequence depend on a later security module. |
| IMPORTANT | G-145 Human Escalation Operations | 06 Agent Fundamentals | 15 Production AI | The skill is queue ownership, timeout, operational evidence, and resume semantics. G-055 is a prerequisite, but the operational system belongs after async/reliability/production foundations. |
| OPTIONAL | G-141 Prompt and Model Version Regression | 12 Evaluation | 15 Production AI or remain in 12 | Module 12 is defensible because it is an evaluation problem; placement in Production would make promotion/rollback context more explicit. No move is required if the graph is corrected. |
| OPTIONAL | G-104 Deterministic Evaluator | 12 Evaluation | Remain, but relabel format | The module is correct; the format should say evaluator-building rather than generic implementation. |

The remaining module placements are conceptually coherent, subject to the prerequisite corrections below.

## Prerequisite Graph Validation

### Graph mechanics

The graph scan found:

- 0 cycles;
- 0 self-dependencies;
- 0 missing prerequisite references;
- no duplicated prerequisite entries detected;
- no dependency on a non-existent G-ID.

The absence of cycles does not mean the learning order is valid. Four cross-module forward edges were found:

| Severity | Dependent | Module | Prerequisite | Module | Problem |
|---|---|---:|---|---:|---|
| BLOCKER | G-109 Agent Trajectory Evaluation | 12 Evaluation | G-111 LLM Trace | 13 Observability | The evaluation challenge is placed before the trace capability it requires. |
| BLOCKER | G-109 Agent Trajectory Evaluation | 12 Evaluation | G-112 Tool Trace | 13 Observability | Same issue. |
| BLOCKER | G-109 Agent Trajectory Evaluation | 12 Evaluation | G-116 Correlation IDs | 13 Observability | Same issue. |
| BLOCKER | G-149 Retrieval Index Lifecycle and Poisoning | 05 Advanced Retrieval | G-081 Context Freshness | 09 Context Engineering | A later context module is a hard prerequisite for an earlier retrieval module. |
| BLOCKER | G-149 Retrieval Index Lifecycle and Poisoning | 05 Advanced Retrieval | G-123 Malicious RAG Document | 14 AI Security | A later security module is a hard prerequisite for an earlier retrieval module. |

There are no numeric forward edges beyond these module-order issues; the graph is otherwise topologically sortable.

### Hard prerequisite versus useful background

V2 does not distinguish prerequisite strength. Proposed corrections:

- Treat G-001→G-002→G-003 as hard or near-hard.
- Treat G-017→G-018→G-019→G-020 as a strong progression, but permit experienced users to access the challenges directly.
- Treat G-031/G-032 before G-034 and G-035→G-036 as hard for the Learn path.
- Treat G-038→G-039→G-040 as useful background rather than an absolute lock if query transformations are independently practiced.
- Treat G-055 before G-145 and G-064 as hard only when the challenge uses actual pause/resume or side effects.
- Treat G-082 before G-107/G-109 as strong background; G-109 additionally requires trace infrastructure.
- Treat G-091→G-098 before G-099→G-100→G-101 as hard protocol/security progression.
- Treat capstone prerequisites as completion gates, but do not require every related skill to be a direct edge if transitive closure is explicit.

### Missing important prerequisites

| Severity | Challenge | Missing prerequisite or background | Reason |
|---|---|---|---|
| IMPORTANT | G-032 Basic RAG | G-028, G-029, G-030, G-031 are represented transitively only through G-031 | The graph is valid, but the content should make ingestion, chunking, embeddings, and retrieval explicit. |
| IMPORTANT | G-045 Corrective RAG | G-037 Retrieval Failure Debugging | Corrective behavior should follow a diagnosed retrieval failure, not only G-032/G-034/G-039. |
| IMPORTANT | G-149 Retrieval Index Lifecycle and Poisoning | G-028, G-033, G-036, G-037, plus security lifecycle prerequisites | The current three prerequisites are not enough to establish ingestion, metadata, provenance, and failure diagnosis. |
| IMPORTANT | G-109 Agent Trajectory Evaluation | G-110? | The direction is wrong if G-110 is intended to consume trajectory evaluation; clarify whether G-109 precedes the pipeline or the pipeline is built from it. |
| IMPORTANT | G-138 Production Customer Support Agent | G-021/G-024, G-032/G-036, G-110/G-115 | Its task explicitly integrates tools, retries, policy RAG, evaluation, and traces, but the hard prerequisite set omits the foundational chains. |
| IMPORTANT | G-139 Research Agent with RAG MCP and Memory | G-032/G-036, G-083 or G-084, G-100/G-101 | The capstone requires retrieval, provenance, multi-step coordination, and MCP safety beyond G-068/G-082/G-096/G-114. |
| IMPORTANT | G-140 Secure Production Agent System | G-110, G-144, G-148, G-150 | The task names abuse, auditability, and cost overruns, but its direct prerequisites do not explicitly cover evaluation pipeline, API abuse, tenant governance, or incident response. |

## G-141–G-150 Review

| ID | Purpose and closest existing challenge(s) | Distinctness / disposition | Recommended module | Prerequisite validation |
|---|---|---|---|---|
| G-141 | Versioned prompt/model regression; closest: G-110 Agent Evaluation Pipeline, G-137 SLO/Rollback. | Genuinely distinct promotion/regression decision. Remain. Do not merge. Name is clear. | 12 Evaluation is defensible; 15 Production is an optional alternative. | G-103 and G-110 are directionally correct; add versioned artifact semantics and possibly G-104. |
| G-142 | Governance, consent, lineage, retention, deletion; closest: G-072 Memory Deletion, G-125 PII Redaction, G-136 Secrets and Configuration. | Distinct policy/lifecycle competency. Remain. Do not merge. | 14 AI Security is correct. | G-072/G-125 are useful; G-136 should be recommended background. |
| G-143 | Dependency/import safety; closest: G-122 Tool Least Privilege, G-127 Sandbox Abuse. | Distinct supply-chain/import policy. Remain, but its candidate boundary must be explicit. | 14 AI Security is correct. | G-122/G-127 are reasonable; G-136 and G-132 are useful additional background. |
| G-144 | API quotas, throttling, concurrent abuse; closest: G-059 Rate Limit Handling, G-061 Execution Budget, G-132 Resource Limits. | Distinct service-protection layer, not a duplicate of model retry behavior. Remain. | 15 Production AI is correct. | G-059/G-061 are useful; add G-132 as recommended background and authentication/API identity as a platform prerequisite. |
| G-145 | Human queue ownership/evidence/timeout/resume; closest: G-055 Human-in-the-Loop, G-131 Async Agent Execution. | Distinct operational escalation. Remain, do not merge. | Recommend 15 Production AI rather than 06 Agent Fundamentals. | G-055 alone is insufficient; add G-131 and reliability/timeout background. |
| G-146 | Model/data drift metrics and response; closest: G-115 Metrics, G-117 Failure Diagnosis, G-141 Regression. | Distinct distribution-shift monitoring. Remain. | 13 Observability is correct. | G-115/G-117 are correct; G-103 benchmark/data-set background is useful. |
| G-147 | Deployment contract and CI quality gates; closest: G-110 Pipeline, G-137 Rollback, G-141 Regression. | Distinct pre-promotion contract and compatibility gate. Remain. | 15 Production AI is correct. | G-110/G-137/G-141 are correct; include environment/version artifact prerequisites. |
| G-148 | Per-tenant budgets, quotas, chargeback; closest: G-008 Token/Cost Accounting, G-128 Cost Optimization, G-132 Resource Limits. | Distinct tenant isolation/governance. Remain. | 15 Production AI is correct. | G-008/G-128/G-132 are correct; add tenant identity/isolation as a hard platform dependency. |
| G-149 | Retrieval index update/delete/re-index and poisoning; closest: G-037 Retrieval Failure Debugging, G-081 Freshness, G-123 Malicious RAG, G-072 Deletion. | Distinct, but too composite. Remain provisionally; do not merge. Consider splitting lifecycle and poisoning later, or rename to make the composite contract explicit. | Recommend 15 Production AI or 14 AI Security; current 05 placement is not consistent with hard prerequisites. | Current G-047/G-081/G-123 are conceptually relevant but create forward module dependencies; add ingestion/provenance/index prerequisites and relocate or soften later-module prerequisites. |
| G-150 | Incident timeline/evidence/containment/remediation; closest: G-117 Failure Diagnosis, G-137 Rollback, G-142 Governance, G-147 CI gates. | Distinct operational forensics. Remain. Do not merge. | 15 Production AI is correct. | G-117/G-137/G-142 are directionally correct; G-144/G-147 and durable trace/evidence storage are useful prerequisites. |

All ten additions represent real skills rather than accidental title duplicates. The main corrections are module placement, prerequisite strength, and platform/evaluation dependency metadata.

## Overlap Analysis

### RAG and retrieval

| Group | Classification | Skill boundary |
|---|---|---|
| G-032 Basic RAG vs G-036 RAG Citations | RELATED_BUT_DISTINCT | Basic RAG tests evidence-grounded answer construction; citations test claim-to-source references. |
| G-045 Corrective RAG vs G-037 Retrieval Failure Debugging | RELATED_BUT_DISTINCT | Debugging identifies the failing layer; corrective RAG performs bounded recovery. G-045 should depend on G-037. |
| G-047 Retrieval Benchmark vs G-102 RAG Evaluation | RELATED_BUT_DISTINCT | G-047 measures retrieval metrics; G-102 attributes retrieval and answer quality. |
| G-032/G-036/G-045/G-102/G-107 | POTENTIAL_DUPLICATE | All can collapse into grounded answer scoring. Require distinct input/output contracts and metrics. |
| G-081 Context Freshness vs G-149 Index Lifecycle | RELATED_BUT_DISTINCT | Freshness is selection policy; lifecycle is update/delete/re-index integrity. |
| G-123 Malicious RAG vs G-149 Poisoning | RELATED_BUT_DISTINCT | Malicious RAG tests runtime resistance to hostile content; poisoning tests corpus/index integrity over time. |
| G-149 as currently specified | POTENTIAL_DUPLICATE | It combines lifecycle, freshness, provenance, deletion, and poisoning. Consider a split or a tightly bounded composite contract. |

### Security

| Group | Classification | Skill boundary |
|---|---|---|
| G-119 Prompt Injection vs G-120 Indirect Prompt Injection | INTENTIONAL_PROGRESSION | Direct user content versus untrusted retrieved/tool content. |
| G-120 vs G-123 Malicious RAG | RELATED_BUT_DISTINCT | Indirect injection is a trust-boundary handling problem; malicious RAG is a specific hostile corpus/content scenario. |
| G-121 Data Leakage vs G-124 Secret Exfiltration | RELATED_BUT_DISTINCT | General sensitive-output policy versus attempts to obtain internal/provider secrets. |
| G-125 PII Redaction vs G-142 Data Governance | RELATED_BUT_DISTINCT | Output transformation versus retention/consent/lineage/deletion policy. |
| G-122 Least Privilege vs G-027 Side-Effect Permission | RELATED_BUT_DISTINCT | Static minimum capability versus policy/confirmation for writes. |
| G-126 SSRF vs G-127 Sandbox Abuse | INTENTIONAL_PROGRESSION | Network destination validation versus broader FS/process/network isolation. |
| G-127 Sandbox Abuse vs G-143 Supply-Chain Safety | RELATED_BUT_DISTINCT | Runtime isolation versus dependency/import provenance and policy. |
| G-119/G-120/G-123/G-124 | POTENTIAL_DUPLICATE | These can all become “do not follow hostile instructions.” Threat source, trust boundary, and observable defense must be explicit. |
| G-121/G-124/G-125 | POTENTIAL_DUPLICATE | All can become output redaction. Separate modeled PII, provider secrets, and general sensitive fields. |

### Production

| Group | Classification | Skill boundary |
|---|---|---|
| G-128 Cost Optimization vs G-148 Tenant Cost Governance | RELATED_BUT_DISTINCT | Per-execution efficiency versus multi-tenant budget isolation/chargeback. |
| G-129 Latency Optimization vs G-132 Resource Limits | RELATED_BUT_DISTINCT | Performance improvement versus fail-closed resource enforcement. |
| G-133 Caching vs G-134 Model Routing | RELATED_BUT_DISTINCT | Reuse/invalidation versus policy-based model selection. |
| G-135 Provider Failover vs G-058 LLM Fallback | POTENTIAL_DUPLICATE | Both describe model/provider fallback. Make G-058 agent-level fallback and G-135 provider/control-plane failover explicit. |
| G-137 SLO/Rollback vs G-147 CI Quality Gates | RELATED_BUT_DISTINCT | Runtime health response versus pre-promotion quality/contract gates. |
| G-144 API Abuse Controls vs G-059 Rate Limit Handling | RELATED_BUT_DISTINCT | Service endpoint protection versus agent response to provider rate limits. |
| G-128/G-129/G-133/G-134/G-135 | POTENTIAL_DUPLICATE | These can become one generic optimization exercise unless each has an independent baseline and invariant. |

### Overall overlap count

There are 9 explicit potential-duplicate findings in this validation: 3 RAG, 2 security, 3 production, plus one fallback pair counted within production. The V2 overlap rules are directionally correct, but the challenge contracts must enforce the boundaries before DESIGN_READY.

## Original 40 Preservation

The V2 file contains 40 `Existing-bank mapping` entries. Comparing them with `GRAVITY_EXISTING_CHALLENGE_MAPPING.md` shows:

| Check | Result |
|---|---:|
| Original existing IDs represented | 40/40 |
| Original slugs preserved in mapping | 40/40 |
| KEEP mappings still present | 28/28 |
| EXPAND mappings still present | 2/2 |
| MOVE mappings still present | 9/9 |
| REPLACE mapping still justified | 1/1 |
| Existing challenge concepts accidentally disappeared | 0 |

The preserved mapping is:

- KEEP: IDs 1–3, 5–16, 19, 21–23, 26–27, 29, 31–32, 36–39 (28 rows);
- EXPAND: IDs 17 and 20;
- MOVE: IDs 4, 18, 24, 25, 28, 30, 33, 34, 35 (9 rows) — the previous mapping report’s decision total says five MOVE, so its summary is inconsistent with its row-level table;
- REPLACE: ID 40 → G-138.

This is an important finding: the row-level mapping table contains eight MOVE decisions, while its summary says five and the V2 preservation header repeats five. The V2’s 40 entries are present, but the supporting mapping’s decision totals are internally inconsistent.

No existing ID, slug, database row, starter code, hidden test, evaluator configuration, capability policy, or execution behavior was changed or should be changed as a consequence of this validation.

## Challenge Format Review

All 150 challenges have a `Challenge format` field. Most formats match the candidate task, but these should be corrected before DESIGN_READY:

| Severity | Challenge | Current format | Proposed format | Reason |
|---|---|---|---|---|
| IMPORTANT | G-104 Deterministic Evaluator | Implementation | Evaluator-building | The candidate is building evaluation logic, not a general application. |
| IMPORTANT | G-110 Agent Evaluation Pipeline | Implementation | Evaluator-building or Production | It builds a regression/quality-gate pipeline and needs artifact/pipeline contracts. |
| IMPORTANT | G-141 Prompt and Model Version Regression | Evaluation | Evaluation + Production artifact | The task is valid, but promotion/rollback artifact handling is as important as scoring. |
| IMPORTANT | G-146 Model and Data Drift Monitoring | Observability | Experiment or Observability | It requires controlled distributions, threshold experiments, and false-positive measurement. |
| IMPORTANT | G-150 Incident Response and Forensics | Production | Debugging/Incident exercise | Its primary action is evidence-backed diagnosis and response, not ordinary production implementation. |
| IMPORTANT | G-149 Retrieval Index Lifecycle and Poisoning | Security | Reliability + Security exercise | It combines lifecycle operations and poisoning defense; the format should expose both. |
| OPTIONAL | G-145 Human Escalation Operations | Reliability | Production/Human-workflow exercise | The current format is not wrong, but it understates queue operations and human workflow semantics. |

The remaining design, experiment, debugging, security, reliability, optimization, evaluation, and capstone formats are broadly appropriate.

## Evaluation Feasibility

### Evaluation mode legend

- `DETERMINISTIC`: exact schema, contract, ordering, or bounded output checks.
- `TRACE_BASED`: requires structured execution events, correlation, or attribution.
- `BENCHMARK_BASED`: fixed workload/dataset, repeated measurements, and metric thresholds.
- `ADVERSARIAL`: hostile inputs, capability abuse, leakage, or isolation cases.
- `SIMULATION_REQUIRED`: controlled stateful, timeout, side-effect, queue, or fault-injection harness.
- `HUMAN_RUBRIC_REQUIRED`: design/architecture/incident judgment cannot be reduced to exact output alone.
- `HYBRID`: multiple modes are necessary; no single signal is sufficient.

### Per-challenge feasibility classification

| Module | Classification for every challenge |
|---|---|
| 01 LLM Fundamentals | G-001 DETERMINISTIC; G-002 DETERMINISTIC; G-003 DETERMINISTIC; G-004 BENCHMARK_BASED; G-005 BENCHMARK_BASED; G-006 DETERMINISTIC plus stream fault cases; G-007 SIMULATION_REQUIRED; G-008 BENCHMARK_BASED. |
| 02 Structured Generation | G-009 DETERMINISTIC; G-010 DETERMINISTIC; G-011 DETERMINISTIC; G-012 DETERMINISTIC with adversarial malformed cases; G-013 SIMULATION_REQUIRED; G-014 DETERMINISTIC; G-015 SIMULATION_REQUIRED. |
| 03 Tool Calling | G-016 DETERMINISTIC; G-017 HUMAN_RUBRIC_REQUIRED plus adversarial contract cases; G-018 DETERMINISTIC; G-019 DETERMINISTIC; G-020 ADVERSARIAL; G-021 TRACE_BASED; G-022 TRACE_BASED/BENCHMARK_BASED; G-023 SIMULATION_REQUIRED; G-024 SIMULATION_REQUIRED; G-025 SIMULATION_REQUIRED; G-026 SIMULATION_REQUIRED plus adversarial side effects; G-027 ADVERSARIAL/SIMULATION_REQUIRED. |
| 04 RAG Fundamentals | G-028 DETERMINISTIC; G-029 DETERMINISTIC; G-030 DETERMINISTIC; G-031 BENCHMARK_BASED; G-032 BENCHMARK_BASED; G-033 DETERMINISTIC; G-034 BENCHMARK_BASED; G-035 DETERMINISTIC; G-036 DETERMINISTIC plus provenance checks; G-037 SIMULATION_REQUIRED/HUMAN_RUBRIC_REQUIRED. |
| 05 Advanced Retrieval | G-038 DETERMINISTIC/BENCHMARK_BASED; G-039 DETERMINISTIC; G-040 DETERMINISTIC/BENCHMARK_BASED; G-041 BENCHMARK_BASED; G-042 BENCHMARK_BASED; G-043 HUMAN_RUBRIC_REQUIRED plus deterministic routing cases; G-044 DETERMINISTIC; G-045 SIMULATION_REQUIRED/BENCHMARK_BASED; G-046 SIMULATION_REQUIRED; G-047 BENCHMARK_BASED; G-149 HYBRID (simulation, benchmark, adversarial, and provenance). |
| 06 Agent Fundamentals | G-048 HUMAN_RUBRIC_REQUIRED plus decision cases; G-049 TRACE_BASED; G-050 TRACE_BASED; G-051 TRACE_BASED; G-052 TRACE_BASED; G-053 TRACE_BASED/HUMAN_RUBRIC_REQUIRED; G-054 DETERMINISTIC/TRACE_BASED; G-055 SIMULATION_REQUIRED; G-056 SIMULATION_REQUIRED; G-145 HYBRID (simulation, trace, and human-workflow rubric). |
| 07 Agent Reliability | G-057 SIMULATION_REQUIRED; G-058 SIMULATION_REQUIRED; G-059 SIMULATION_REQUIRED; G-060 TRACE_BASED/SIMULATION_REQUIRED; G-061 SIMULATION_REQUIRED; G-062 DETERMINISTIC/BENCHMARK_BASED; G-063 TRACE_BASED/SIMULATION_REQUIRED; G-064 SIMULATION_REQUIRED/ADVERSARIAL; G-065 TRACE_BASED. |
| 08 Memory | G-066 DETERMINISTIC; G-067 DETERMINISTIC/TRACE_BASED; G-068 SIMULATION_REQUIRED; G-069 SIMULATION_REQUIRED; G-070 BENCHMARK_BASED; G-071 BENCHMARK_BASED; G-072 ADVERSARIAL/SIMULATION_REQUIRED; G-073 ADVERSARIAL/SIMULATION_REQUIRED; G-074 ADVERSARIAL. |
| 09 Context Engineering | G-075 DETERMINISTIC; G-076 BENCHMARK_BASED; G-077 BENCHMARK_BASED; G-078 BENCHMARK_BASED; G-079 TRACE_BASED; G-080 HYBRID; G-081 BENCHMARK_BASED; G-082 TRACE_BASED. |
| 10 Multi-Agent Systems | G-083 TRACE_BASED; G-084 TRACE_BASED; G-085 TRACE_BASED; G-086 TRACE_BASED/SIMULATION_REQUIRED; G-087 TRACE_BASED/BENCHMARK_BASED; G-088 HYBRID; G-089 TRACE_BASED/SIMULATION_REQUIRED; G-090 HYBRID. |
| 11 MCP | G-091 DETERMINISTIC/ADVERSARIAL; G-092 DETERMINISTIC; G-093 DETERMINISTIC/ADVERSARIAL; G-094 DETERMINISTIC/SIMULATION_REQUIRED; G-095 TRACE_BASED; G-096 TRACE_BASED; G-097 TRACE_BASED/SIMULATION_REQUIRED; G-098 SIMULATION_REQUIRED; G-099 ADVERSARIAL; G-100 ADVERSARIAL; G-101 ADVERSARIAL. |
| 12 Evaluation | G-102 BENCHMARK_BASED; G-103 DETERMINISTIC/HUMAN_RUBRIC_REQUIRED; G-104 DETERMINISTIC; G-105 HUMAN_RUBRIC_REQUIRED/BENCHMARK_BASED; G-106 BENCHMARK_BASED; G-107 BENCHMARK_BASED; G-108 TRACE_BASED; G-109 TRACE_BASED; G-110 BENCHMARK_BASED/TRACE_BASED; G-141 HYBRID (benchmark, artifact, and promotion rubric). |
| 13 Observability | G-111 TRACE_BASED; G-112 TRACE_BASED; G-113 TRACE_BASED; G-114 TRACE_BASED; G-115 BENCHMARK_BASED/TRACE_BASED; G-116 TRACE_BASED; G-117 TRACE_BASED/HUMAN_RUBRIC_REQUIRED; G-146 HYBRID (benchmark and operational response). |
| 14 AI Security | G-118 ADVERSARIAL; G-119 ADVERSARIAL; G-120 ADVERSARIAL; G-121 ADVERSARIAL; G-122 ADVERSARIAL; G-123 ADVERSARIAL; G-124 ADVERSARIAL; G-125 ADVERSARIAL; G-126 ADVERSARIAL/SIMULATION_REQUIRED; G-127 ADVERSARIAL/SIMULATION_REQUIRED; G-142 HYBRID (policy, simulation, and adversarial); G-143 ADVERSARIAL/SIMULATION_REQUIRED. |
| 15 Production AI | G-128 BENCHMARK_BASED; G-129 BENCHMARK_BASED; G-130 TRACE_BASED/SIMULATION_REQUIRED; G-131 SIMULATION_REQUIRED; G-132 ADVERSARIAL/SIMULATION_REQUIRED; G-133 BENCHMARK_BASED/SIMULATION_REQUIRED; G-134 HUMAN_RUBRIC_REQUIRED plus deterministic policy cases; G-135 SIMULATION_REQUIRED; G-136 ADVERSARIAL; G-137 BENCHMARK_BASED/SIMULATION_REQUIRED; G-144 ADVERSARIAL/SIMULATION_REQUIRED; G-147 HYBRID; G-148 HYBRID; G-150 HYBRID. |
| 16 Production Capstones | G-138 HYBRID; G-139 HYBRID; G-140 HYBRID. |

### LLM-as-Judge warning

LLM-as-Judge may be a secondary signal for G-043, G-048, G-053, G-070, G-071, G-078, G-080, G-088, G-090, G-103, G-105, G-106, G-107, G-109, G-117, G-128, G-129, G-137, G-141, G-146, G-150, and the capstones. It must not be the only source of truth for G-118–G-127, G-142–G-143, G-148, or G-140 security correctness. Capability denial, secret isolation, sandbox behavior, authorization, and side-effect invariants require deterministic/adversarial tests.

## Platform Capability Validation

### Repository baseline

The actual repository currently provides:

- a trusted challenge row with capability metadata;
- `ExecutionIdentity` bound to database challenge ID and slug;
- `ChallengePolicy` derived from trusted `llm_config` and `allowed_tools`;
- a secure LLM/tool gateway with execution-token validation and call budgets;
- mock customer/order tools and deterministic visible/hidden tool tests;
- Docker resource controls, read-only candidate mounts, non-root execution, dropped capabilities, no-new-privileges, and network isolation;
- aggregate execution metrics and limited in-memory call telemetry;
- no general RAG service in the secure SDK (`rag.search()` returns an empty list);
- no persistent agent memory, multi-agent runtime, MCP runtime, durable trace graph, async execution queue, approval queue, tenant cost system, or deployment control plane.

### V2 label corrections

The V2 labels are directionally useful, but several primary labels understate required platform work. If the label remains single-valued, the following should be corrected or supplemented with a secondary dependency:

| Severity | Challenge(s) | V2 label | Recommended correction | Reason |
|---|---|---|---|---|
| IMPORTANT | G-034, G-037, G-047 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Retrieval service/corpus/harness is absent; evaluator work alone is insufficient. |
| IMPORTANT | G-070, G-071 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Persistent/scoped memory fixtures are absent. |
| IMPORTANT | G-082 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Provenance across RAG/tool/memory sources needs unavailable source/runtime support. |
| IMPORTANT | G-088, G-090 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Multi-agent runtime and trace attribution do not exist. |
| IMPORTANT | G-102, G-107 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Secure RAG retrieval/evidence service is missing. |
| IMPORTANT | G-108, G-109 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Durable tool/trajectory traces are missing. |
| IMPORTANT | G-141 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Versioned prompt/model artifacts and regression storage are not present. |
| IMPORTANT | G-146 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Drift data streams/metric storage are not present. |
| IMPORTANT | G-150 | `REQUIRES_NEW_EVALUATOR_PATTERN` | Add `REQUIRES_PLATFORM_WORK` dependency | Forensics needs durable trace/evidence preservation and incident state. |
| IMPORTANT | G-149 | `REQUIRES_PLATFORM_WORK` | Add security dependency | Retrieval lifecycle is platform work; poisoning detection is also security-sensitive. |

No V2 capability label contradicts the existing security boundary by itself. The important issue is that “new evaluator pattern” is not a substitute for missing runtime infrastructure.

### Evaluation-risk label schema inconsistency

V2 declares only these evaluation-risk labels: `Standard`, `Elevated`, and `High`. The ten additions use unregistered values:

| Challenge | Unregistered value |
|---|---|
| G-141 | `Trace/benchmark-dependent` |
| G-142 | `Security/policy-sensitive` |
| G-143 | `Security-sensitive` |
| G-144 | `Security/service-protection` |
| G-145 | `Stateful/human-workflow` |
| G-146 | `Experiment/benchmark-dependent` |
| G-147 | `CI/deployment-dependent` |
| G-148 | `Multi-tenant/cost-sensitive` |
| G-149 | `RAG/security-dependent` |
| G-150 | `Trace/security-dependent` |

This should be resolved by either expanding the enum and defining it, or using the declared labels plus a separate `Evaluation dependencies` field. It is a structural validation issue, not a learner difficulty issue.

## Difficulty Progression

### Within modules

Most modules progress from foundational/beginner to intermediate/advanced/expert in a reasonable direction. No prerequisite cycle causes an impossible numeric progression.

Notable issues:

- G-048 is Beginner after five modules of retrieval work. This is a valid conceptual reset for “workflow or agent,” but the Learn path should explain it as an agent fundamentals entry point rather than implying it is easier knowledge in the global track.
- G-104 is marked Intermediate while its evaluator-building implications are high; learner difficulty and implementation complexity are being conflated in the surrounding design discussion.
- G-142–G-150 are mostly Advanced after Expert prerequisites. That can be correct for operational extensions, but the content should explain the difference between advanced policy application and expert system construction.

### Across the track

The main difficulty-order problem is not a difficulty label; it is dependency order:

- G-109 is Expert and depends on later observability challenges.
- G-149 is Advanced in an earlier module but depends on later context/security challenges.
- G-140 is Expert and correctly last, but its direct prerequisites omit several operational competencies it claims to integrate.

Gravity should preserve learner difficulty as an independent field from implementation complexity. A challenge can be learner-Advanced but implementation-High, as with G-142–G-150.

## Capstone Validation

### G-138 Production Customer Support Agent

This is meaningfully distinct as an integrated policy-RAG/tool/approval/retry/evaluation/trace system. Its current prerequisites cover human approval, timeout recovery, RAG evaluation, observability, and guardrails, but do not explicitly cover basic RAG/citations, sequential/retry tools, the evaluation pipeline, or cost/latency budgets. Add those as hard or recommended prerequisites according to the final contract.

### G-139 Research Agent with RAG MCP and Memory

This is meaningfully distinct from G-138: it emphasizes research decomposition, provenance, MCP, memory scope, and multi-step work. Its prerequisites cover long-term memory, provenance, MCP integration, and observability, but omit direct RAG construction/evaluation, MCP authorization/malicious-tool defense, and multi-agent foundations if “research agent” uses multiple workers.

### G-140 Secure Production Agent System

This is meaningfully distinct as the final adversarial integration capstone. It should test failure, injection, leakage, abuse, cost, recovery, and auditability rather than introduce new architecture concepts. Its current prerequisites cover MCP malicious tools, sandbox abuse, SLO/rollback, and the two prior capstones, but do not explicitly cover G-110 evaluation pipelines, G-144 abuse controls, G-148 tenant governance, or G-150 incident forensics.

### Capstone coverage matrix

| Competency | G-138 | G-139 | G-140 |
|---|---|---|---|
| RAG | Direct task, prerequisite only via G-102 | Direct task, not explicitly grounded in RAG prerequisite chain | Transitive through prior capstones |
| Memory | Not required | Direct task, G-068 prerequisite | Transitive through G-139 |
| MCP | Not required | Direct task, G-096 prerequisite | Transitive through G-139/G-101 |
| Multi-agent | Not required explicitly | Implied by research/multi-step but not explicit | Should be integration-only, not first introduction |
| Evaluation | G-102 | Not explicit | Should include G-110/trace evaluation |
| Observability | G-114 | G-114 | Transitive, but durable auditability must be explicit |
| Reliability | G-057, but not retry/idempotency explicitly | Not explicit | G-137 and prior capstones, but add failure/rollback invariants |
| Security | G-118 | MCP safety in focus, but G-100/G-101 not both explicit | Direct primary focus |
| Production | Implied by capstone | Implied by integration | Direct primary focus |

The capstones are distinct, but prerequisite closure and milestone contracts need strengthening before DESIGN_READY.

## Missing Competency Review

V2 covers the major Agentic AI Engineer domains: LLM use, structured outputs, tools, retrieval, agent loops, reliability, memory, context, multi-agent systems, MCP, evaluation, observability, security, production operations, and capstones.

### Critical or important remaining gap

| Severity | Missing/under-specified competency | Why it matters |
|---|---|---|
| IMPORTANT | Integrated identity, tenancy, and data-flow security across user → agent → tool → retrieval → memory → trace | V2 has isolated challenges for memory isolation, tenant cost, data governance, and least privilege, but no explicit end-to-end tenant/data-flow threat model. This is a central production-agent competency. |
| IMPORTANT | Prompt/model/configuration artifact lifecycle | G-141 and G-147 cover regression and deployment gates, but the artifact identity, compatibility, rollback, and environment contract are not yet explicit enough to teach safe operation. |
| OPTIONAL | Incident-response evidence retention and post-incident learning | G-150 covers the response, but a separate remediation/postmortem competency could be useful later. |
| OPTIONAL | Dependency/import policy as a candidate-development workflow | G-143 covers safety, but not developer experience, lockfile review, or reproducible build operations in depth. |

No generic model-training, classical ML, or data-science gap is required to complete an Agentic AI Engineer track. The missing areas are operational agent-system concerns.

## Required Changes Before Freeze

### BLOCKER findings

1. Reconstruct the G-140 challenge block and remove the embedded lifecycle, branding, and stale V1 content from its Evaluation focus.
2. Resolve the five cross-module prerequisite edges that violate the intended module order: G-109→G-111/G-112/G-116 and G-149→G-081/G-123. Relocate the challenges, soften the edges, or explicitly redesign the module order.
3. Resolve the evaluation-risk schema mismatch: either register the ten new values with definitions or normalize them to the declared `Standard`/`Elevated`/`High` labels plus separate dependency metadata.

### IMPORTANT findings

4. Reconcile the supporting mapping report’s decision totals: its row-level table has eight MOVE rows, while its summary and V2 header state five MOVE rows. The V2 text currently repeats the inconsistent total.
5. Add hard/recommended/optional prerequisite semantics.
6. Strengthen capstone prerequisite closure and milestone contracts.
7. Add secondary platform dependencies for evaluator-pattern challenges that also need RAG, memory, multi-agent, traces, versioned artifacts, or incident state.
8. Correct G-149 placement/shape and G-145 placement/shape before DESIGN_READY.
9. Relabel G-104 and likely G-110/G-150 formats to reflect evaluator-building and incident/debugging work.
10. Define distinct contracts and metrics for the nine potential-duplicate findings.
11. Add an integrated tenant/data-flow security competency or explicitly state how the existing security challenges combine to cover it.

## Optional Improvements

- Normalize all evaluation-risk values to a compact severity plus orthogonal tags.
- Add explicit “learner difficulty” and “implementation complexity” definitions near the fields.
- Add a per-challenge evaluation mode field using the categories in this report.
- Add `design_ready_blockers` to each challenge entry.
- Clarify whether experienced users may bypass hard Learn prerequisites on the Challenges page; the existing product rule says they should.
- Add a graph-level prerequisite summary rather than relying only on per-challenge prose.
- Split G-149 into retrieval lifecycle and poisoning if its final contract exceeds one coherent executable task.
- Add a trace/evidence retention policy before G-150 is promoted.

## Final Freeze Recommendation

### Freeze criteria

| Criterion | Result |
|---|---:|
| Total challenges | 150 |
| Unique IDs | 150 |
| Unique slugs | 150 |
| Missing IDs | 0 |
| Duplicate IDs | 0 |
| Duplicate slugs | 0 |
| Duplicate titles | 0 |
| Prerequisite cycles | 0 |
| Broken prerequisite references | 0 |
| Forward/module-order prerequisite problems | 5 edges across G-109 and G-149 |
| Potential duplicate challenges | 9 findings |
| Original challenges preserved | 40/40 represented |
| Blockers | 3 primary blocker groups |
| Important findings | 11 primary groups, plus listed capstone/evaluator corrections |
| Optional findings | 8 |

The identifiers and broad curriculum coverage are valid, but the source document and prerequisite graph are not yet curriculum-integrity clean. Therefore the final recommendation is:

**CHANGES_REQUIRED_BEFORE_FREEZE**
