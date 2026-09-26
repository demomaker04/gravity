# Gravity V2.1 Validation

## Executive Summary

V2.1 corrects the validation blockers identified in V2 while preserving all 150 catalog challenges and the existing challenge identity boundary. G-140 is reconstructed, G-145 and G-149 are placed in later production-oriented curriculum modules, prerequisite semantics are explicit, and evaluation/platform metadata is normalized.

The generated document passed the structural validation below. No production code, database row, evaluator, security component, or execution behavior was changed.

## Structural Validation

- Total challenges: **150**
- Unique IDs: **150**
- Unique slugs: **150**
- Unique titles: **150**
- Modules: **16**
- Missing IDs: **0**
- Duplicate IDs: **0**
- Duplicate slugs: **0**
- Duplicate titles: **0**
- Required-field omissions: **0**

Every challenge contains the required learner, task, evaluation, platform, implementation-complexity, and design-readiness fields. Learner difficulty and Gravity implementation complexity remain separate fields.

## Prerequisite Graph Validation

- Hard-prerequisite cycles: **0**
- Broken hard-prerequisite references: **0**
- Forward hard-prerequisite edges: **0**
- Self-dependencies: **0**

V2.1 distinguishes HARD, RECOMMENDED, OPTIONAL, and PLATFORM DEPENDENCY. Platform dependencies do not lock the guided learner path, and the direct Challenges route remains independently accessible.

G-109 now has earlier learner prerequisites and treats later trace infrastructure as a platform dependency/background concern. G-149 is in Module 15, so its retrieval-index lifecycle contract is not hard-gated by later observability or security modules.

## Module Validation

All 16 modules are present and every challenge belongs to exactly one module. The corrected counts are:

| Module | Challenges |
|---|---:|
| 01 | 8 |
| 02 | 7 |
| 03 | 12 |
| 04 | 10 |
| 05 | 10 |
| 06 | 9 |
| 07 | 9 |
| 08 | 9 |
| 09 | 8 |
| 10 | 8 |
| 11 | 11 |
| 12 | 10 |
| 13 | 8 |
| 14 | 12 |
| 15 | 16 |
| 16 | 3 |

G-145 is in Module 15 Production AI. G-149 is also in Module 15, with a bounded safe retrieval-index lifecycle contract. G-138, G-139, and G-140 remain the three Module 16 capstones.

## G-140 Validation

G-140 is a clean `Secure Production Agent System` block. Its task and evaluation focus cover reliability, security, observability, evaluation, abuse protection, cost/resource governance, failure recovery, auditability, and tenant/user identity plus sensitive-data flow across user, agent, tool, retrieval, memory, and trace boundaries.

The unrelated lifecycle, branding-migration, stale V1, and “140 challenges” material is absent from the G-140 block.

## Evaluation Metadata Validation

All 150 challenges use only the registered Evaluation risk values:

- Standard
- Elevated
- High

All 150 challenges also contain an explicit Evaluation mode using the allowed enum:

- DETERMINISTIC
- TRACE_BASED
- BENCHMARK_BASED
- ADVERSARIAL
- SIMULATION_REQUIRED
- HUMAN_RUBRIC_REQUIRED
- HYBRID

Evaluation dependencies carry the compound concerns such as trace, benchmark, security, RAG, memory, MCP, stateful, and adversarial evaluation. No descriptive dependency value is encoded as an Evaluation risk.

## Platform Capability Validation

Every challenge retains a Primary platform capability and adds Secondary platform dependencies. Compound requirements called out in the V2 validation—including RAG, memory, trace, multi-agent, artifact-versioning, security-harness, incident-state, tenant-identity, benchmark, async execution, and approval-queue dependencies—are represented explicitly.

`REQUIRES_NEW_EVALUATOR_PATTERN` is treated as an evaluator-contract dependency, not as evidence that the runtime capability already exists. Security-bound challenges remain bounded by the existing security architecture and are not made “supported” by weakening it.

## Original 40 Preservation

All original challenge concepts remain represented through the existing mapping document. The row-level mapping totals are:

| Decision | Count |
|---|---:|
| KEEP | 28 |
| EXPAND | 2 |
| MOVE | 9 |
| REPLACE | 1 |
| **Total** | **40** |

No existing database ID, slug, implementation, evaluator, starter code, hidden test, or execution policy was changed. G-xxx values remain curriculum catalog identifiers only.

## Controlled Corrections Verified

- G-104, G-110, G-141, G-145, G-146, G-149, and G-150 have corrected formats.
- G-058 is application/agent-level fallback; G-135 is provider/control-plane failover.
- G-149 explicitly excludes freshness, malicious-document, retrieval-debugging, and memory-deletion competencies owned by G-081, G-123, G-037, and G-072.
- G-141 and G-147 cover prompt/model/configuration artifact identity, compatibility, regression comparison, promotion, and rollback.
- G-138, G-139, and G-140 have strengthened hard/recommended capstone context without making every transitive dependency a direct hard lock.
- Tenant/data-flow security is integrated into G-140 and connected as background context for G-073, G-122, G-142, and G-148.

## Remaining Findings

### BLOCKER

None found by the V2.1 structural and curriculum-integrity validation.

### IMPORTANT

None required before curriculum freeze. The remaining platform dependencies are implementation planning items and are intentionally documented rather than implemented in this task.

### OPTIONAL

The challenge catalog could later gain a machine-readable schema validator and a generated cross-reference report. Those are quality-of-life improvements and are not required to freeze the curriculum specification.

## Freeze Metrics

- Total challenges: **150**
- Unique IDs: **150**
- Unique slugs: **150**
- Unique titles: **150**
- Missing IDs: **0**
- Duplicate IDs: **0**
- Duplicate slugs: **0**
- Duplicate titles: **0**
- Hard prerequisite cycles: **0**
- Broken prerequisite references: **0**
- Forward hard-prerequisite edges: **0**
- Original challenges preserved: **40/40**
- KEEP: **28**
- EXPAND: **2**
- MOVE: **9**
- REPLACE: **1**
- Blockers: **0**
- Important findings: **0**
- Optional findings: **1**

READY_TO_FREEZE
