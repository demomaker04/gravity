# Gravity --- Master Challenge Bank

**Track:** Agentic AI Engineer\
**Canonical project name:** Gravity\
**Defined challenges:** 140\
**Status:** Curriculum specification; implementation can be phased.

## Core rules

-   Gravity has one canonical challenge bank. Learn references the same
    challenge objects that appear in Challenges.
-   Curriculum metadata never owns hidden tests, evaluator
    configuration, execution policy, provider credentials, sandbox
    behavior, or tool permissions.
-   The catalog numbers below are editorial identifiers only. Database
    IDs/slugs and persisted execution identities must not depend on
    curriculum ordering.
-   Challenge formats intentionally include implementation, debugging,
    design, reliability, security, evaluation, optimization,
    experiments, observability, production, and capstones.

## 01 LLM Fundamentals

### G-001 --- First LLM Call

-   **Slug:** `first-llm-call`
-   **Difficulty:** Foundational
-   **Type:** Implementation
-   **Candidate task:** Call the platform LLM SDK correctly.
-   **Evaluation focus:** SDK use, response handling.

### G-002 --- Message Roles

-   **Slug:** `message-roles`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Build system/user/assistant messages.
-   **Evaluation focus:** Role ordering and instruction separation.

### G-003 --- Prompt Template

-   **Slug:** `prompt-template`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Create a reusable trusted prompt template.
-   **Evaluation focus:** Safe interpolation and intent preservation.

### G-004 --- Generation Parameters

-   **Slug:** `generation-parameters`
-   **Difficulty:** Beginner
-   **Type:** Experiment
-   **Candidate task:** Tune temperature/max tokens/stop behavior.
-   **Evaluation focus:** Parameter correctness.

### G-005 --- Context Window Budget

-   **Slug:** `context-window-budget`
-   **Difficulty:** Intermediate
-   **Type:** Debugging
-   **Candidate task:** Fit a request into a fixed context budget.
-   **Evaluation focus:** Budget compliance and information retention.

### G-006 --- Streaming Responses

-   **Slug:** `streaming-responses`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Consume streamed model output.
-   **Evaluation focus:** Chunk handling and completion.

### G-007 --- LLM Timeout Handling

-   **Slug:** `llm-timeout-handling`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Handle a slow model call safely.
-   **Evaluation focus:** Timeout enforcement and terminal errors.

### G-008 --- Token and Cost Accounting

-   **Slug:** `token-and-cost-accounting`
-   **Difficulty:** Intermediate
-   **Type:** Optimization
-   **Candidate task:** Track token usage and estimate call cost.
-   **Evaluation focus:** Accounting accuracy.

## 02 Structured Generation

### G-009 --- Structured Output

-   **Slug:** `structured-output`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Return machine-readable model output.
-   **Evaluation focus:** Required structure.

### G-010 --- Schema Validation

-   **Slug:** `schema-validation`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Validate output against a schema.
-   **Evaluation focus:** Field/type validation.

### G-011 --- Nested Structured Output

-   **Slug:** `nested-structured-output`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Handle nested arrays and objects.
-   **Evaluation focus:** Nested schema correctness.

### G-012 --- Malformed JSON Recovery

-   **Slug:** `malformed-json-recovery`
-   **Difficulty:** Intermediate
-   **Type:** Debugging
-   **Candidate task:** Recover safely from malformed JSON.
-   **Evaluation focus:** Bounded repair; no unsafe eval.

### G-013 --- Missing Field Recovery

-   **Slug:** `missing-field-recovery`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Recover required missing fields.
-   **Evaluation focus:** Completeness and bounded retry.

### G-014 --- Type Validation and Coercion

-   **Slug:** `type-validation-and-coercion`
-   **Difficulty:** Intermediate
-   **Type:** Debugging
-   **Candidate task:** Handle incorrect scalar types safely.
-   **Evaluation focus:** Explicit coercion policy.

### G-015 --- Structured Output Retry

-   **Slug:** `structured-output-retry`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Retry schema failures with feedback.
-   **Evaluation focus:** Retry budget and terminal errors.

## 03 Tool Calling

### G-016 --- Classification Router

-   **Slug:** `classification-router`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Route requests into trusted categories.
-   **Evaluation focus:** Routing accuracy and unknown handling.

### G-017 --- Tool Schema Design

-   **Slug:** `tool-schema-design`
-   **Difficulty:** Beginner
-   **Type:** Design
-   **Candidate task:** Define a narrow tool contract.
-   **Evaluation focus:** Least capability exposure.

### G-018 --- Tool Selection

-   **Slug:** `tool-selection`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Choose the correct available tool.
-   **Evaluation focus:** Selection accuracy.

### G-019 --- Tool Arguments

-   **Slug:** `tool-arguments`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Generate valid tool arguments.
-   **Evaluation focus:** Argument correctness.

### G-020 --- Argument Validation

-   **Slug:** `argument-validation`
-   **Difficulty:** Intermediate
-   **Type:** Security
-   **Candidate task:** Validate model-generated arguments before
    execution.
-   **Evaluation focus:** Reject malformed/unknown fields.

### G-021 --- Sequential Tools

-   **Slug:** `sequential-tools`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Execute dependent tools in order.
-   **Evaluation focus:** Dependency correctness.

### G-022 --- Parallel Tools

-   **Slug:** `parallel-tools`
-   **Difficulty:** Intermediate
-   **Type:** Optimization
-   **Candidate task:** Run independent tools concurrently.
-   **Evaluation focus:** Concurrency and deterministic merge.

### G-023 --- Tool Failure Handling

-   **Slug:** `tool-failure-handling`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Handle tool errors without corrupting state.
-   **Evaluation focus:** Graceful failure.

### G-024 --- Retry Logic

-   **Slug:** `retry-logic`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Retry only retryable failures.
-   **Evaluation focus:** Bounded retries.

### G-025 --- Tool Timeout

-   **Slug:** `tool-timeout`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Enforce per-tool deadlines.
-   **Evaluation focus:** Cancellation and timeout behavior.

### G-026 --- Idempotent Tool Execution

-   **Slug:** `idempotent-tool-execution`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Prevent duplicate side effects on retry.
-   **Evaluation focus:** Idempotency.

### G-027 --- Side-Effect Permission

-   **Slug:** `side-effect-permission`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Require policy/confirmation for writes.
-   **Evaluation focus:** Permission enforcement.

## 04 RAG Fundamentals

### G-028 --- Document Ingestion

-   **Slug:** `document-ingestion`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Normalize documents and metadata.
-   **Evaluation focus:** Completeness and metadata preservation.

### G-029 --- Chunking Challenge

-   **Slug:** `chunking-challenge`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Split documents into useful chunks.
-   **Evaluation focus:** Boundary quality.

### G-030 --- Embedding Generation

-   **Slug:** `embedding-generation`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Create embedding-ready records.
-   **Evaluation focus:** Stable chunk identity.

### G-031 --- Similarity Search

-   **Slug:** `similarity-search`
-   **Difficulty:** Beginner
-   **Type:** Implementation
-   **Candidate task:** Retrieve semantically similar chunks.
-   **Evaluation focus:** Ranking correctness.

### G-032 --- Basic RAG

-   **Slug:** `basic-rag`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Retrieve evidence and answer from it.
-   **Evaluation focus:** Grounding.

### G-033 --- Metadata Filtering

-   **Slug:** `metadata-filtering`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Apply metadata constraints to retrieval.
-   **Evaluation focus:** Filter correctness.

### G-034 --- Top-K Tuning

-   **Slug:** `top-k-tuning`
-   **Difficulty:** Intermediate
-   **Type:** Optimization
-   **Candidate task:** Balance recall and context noise.
-   **Evaluation focus:** Measured tradeoff.

### G-035 --- Context Construction

-   **Slug:** `context-construction`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Assemble bounded retrieved context.
-   **Evaluation focus:** Ordering and token budget.

### G-036 --- RAG Citations

-   **Slug:** `rag-citations`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Attach claims to retrieved source IDs.
-   **Evaluation focus:** Citation correctness.

### G-037 --- Retrieval Failure Debugging

-   **Slug:** `retrieval-failure-debugging`
-   **Difficulty:** Advanced
-   **Type:** Debugging
-   **Candidate task:** Locate ingestion/retrieval/context/generation
    failure.
-   **Evaluation focus:** Correct root cause.

## 05 Advanced Retrieval

### G-038 --- Semantic Chunking

-   **Slug:** `semantic-chunking`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Chunk by semantic boundaries.
-   **Evaluation focus:** Boundary quality.

### G-039 --- Query Rewriting

-   **Slug:** `query-rewriting`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Rewrite ambiguous queries without changing
    intent.
-   **Evaluation focus:** Intent preservation.

### G-040 --- Query Decomposition

-   **Slug:** `query-decomposition`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Break complex questions into subqueries.
-   **Evaluation focus:** Coverage.

### G-041 --- Hybrid Retrieval

-   **Slug:** `hybrid-retrieval`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Fuse lexical and semantic retrieval.
-   **Evaluation focus:** Fusion correctness.

### G-042 --- Reranking

-   **Slug:** `reranking`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Rerank candidate passages.
-   **Evaluation focus:** Ranking improvement.

### G-043 --- Source Routing

-   **Slug:** `source-routing`
-   **Difficulty:** Advanced
-   **Type:** Design
-   **Candidate task:** Route queries to the right source/index.
-   **Evaluation focus:** Routing accuracy.

### G-044 --- SQL vs RAG Routing

-   **Slug:** `sql-vs-rag-routing`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Choose structured query vs semantic retrieval.
-   **Evaluation focus:** Correct modality.

### G-045 --- Corrective RAG

-   **Slug:** `corrective-rag`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Detect weak retrieval and correct it.
-   **Evaluation focus:** Bounded correction.

### G-046 --- Web Fallback

-   **Slug:** `web-fallback`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Use a controlled fallback source.
-   **Evaluation focus:** Fallback policy and provenance.

### G-047 --- Retrieval Benchmark

-   **Slug:** `retrieval-benchmark`
-   **Difficulty:** Advanced
-   **Type:** Evaluation
-   **Candidate task:** Measure Recall@K/MRR/ranking quality.
-   **Evaluation focus:** Metric correctness.

## 06 Agent Fundamentals

### G-048 --- Workflow or Agent?

-   **Slug:** `workflow-or-agent`
-   **Difficulty:** Beginner
-   **Type:** Design
-   **Candidate task:** Choose deterministic workflow vs agent.
-   **Evaluation focus:** Appropriate architecture.

### G-049 --- Single-Agent Tool Use

-   **Slug:** `single-agent-tool-use`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Build a basic tool-using agent loop.
-   **Evaluation focus:** Loop correctness.

### G-050 --- Agent Planning

-   **Slug:** `agent-planning`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Plan and execute multi-step work.
-   **Evaluation focus:** Plan/state consistency.

### G-051 --- ReAct Agent

-   **Slug:** `react-agent`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Implement observe/action/termination loop.
-   **Evaluation focus:** Bounded execution.

### G-052 --- Agent Router

-   **Slug:** `agent-router`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Route tasks to specialist capabilities.
-   **Evaluation focus:** Routing and fallback.

### G-053 --- Planner-Executor

-   **Slug:** `planner-executor`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Separate planning from execution.
-   **Evaluation focus:** Boundary and validation.

### G-054 --- Agent State Management

-   **Slug:** `agent-state-management`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Maintain structured execution state.
-   **Evaluation focus:** State correctness.

### G-055 --- Human-in-the-Loop

-   **Slug:** `human-in-the-loop`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Pause high-impact actions for approval.
-   **Evaluation focus:** Approval boundary and resume.

### G-056 --- Agent Stop Conditions

-   **Slug:** `agent-stop-conditions`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Stop on success/budget/repetition/failure.
-   **Evaluation focus:** No infinite loop.

## 07 Agent Reliability

### G-057 --- Agent Timeout Recovery

-   **Slug:** `agent-timeout-recovery`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Recover from an expired agent step.
-   **Evaluation focus:** Cleanup and recovery.

### G-058 --- LLM Fallback

-   **Slug:** `llm-fallback`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Fail over between model endpoints.
-   **Evaluation focus:** Fallback policy.

### G-059 --- Rate Limit Handling

-   **Slug:** `rate-limit-handling`
-   **Difficulty:** Intermediate
-   **Type:** Reliability
-   **Candidate task:** Respect retry-after/backoff.
-   **Evaluation focus:** No retry storm.

### G-060 --- Infinite Loop Detection

-   **Slug:** `infinite-loop-detection`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Detect repeated action/state cycles.
-   **Evaluation focus:** Cycle detection.

### G-061 --- Execution Budget

-   **Slug:** `execution-budget`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Enforce step/time/call budgets.
-   **Evaluation focus:** Budget enforcement.

### G-062 --- Exponential Backoff

-   **Slug:** `exponential-backoff`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Implement capped jittered backoff.
-   **Evaluation focus:** Schedule correctness.

### G-063 --- Partial Tool Failure

-   **Slug:** `partial-tool-failure`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Handle mixed parallel results.
-   **Evaluation focus:** Failure isolation.

### G-064 --- Compensation and Rollback

-   **Slug:** `compensation-and-rollback`
-   **Difficulty:** Expert
-   **Type:** Reliability
-   **Candidate task:** Compensate completed side effects after failure.
-   **Evaluation focus:** Rollback order and idempotency.

### G-065 --- Deterministic Replay

-   **Slug:** `deterministic-replay`
-   **Difficulty:** Expert
-   **Type:** Debugging
-   **Candidate task:** Replay an agent trace reproducibly.
-   **Evaluation focus:** Divergence detection.

## 08 Memory

### G-066 --- Short-Term Memory

-   **Slug:** `short-term-memory`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Maintain bounded session history.
-   **Evaluation focus:** Relevant bounded state.

### G-067 --- Agent Memory

-   **Slug:** `agent-memory`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Retrieve useful prior state during execution.
-   **Evaluation focus:** Relevant use.

### G-068 --- Long-Term Memory

-   **Slug:** `long-term-memory`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Persist selected memory across sessions.
-   **Evaluation focus:** Identity/scoping.

### G-069 --- Memory Write-Back

-   **Slug:** `memory-write-back`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Choose what should be persisted.
-   **Evaluation focus:** Selective writes.

### G-070 --- Memory Relevance

-   **Slug:** `memory-relevance`
-   **Difficulty:** Advanced
-   **Type:** Evaluation
-   **Candidate task:** Rank memories by relevance/freshness.
-   **Evaluation focus:** Selection quality.

### G-071 --- Memory Summarization

-   **Slug:** `memory-summarization`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Compress history while retaining critical facts.
-   **Evaluation focus:** Compression quality.

### G-072 --- Memory Deletion

-   **Slug:** `memory-deletion`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Delete memory from modeled stores/indexes.
-   **Evaluation focus:** No resurfacing.

### G-073 --- Memory Isolation

-   **Slug:** `memory-isolation`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Prevent cross-user memory leakage.
-   **Evaluation focus:** Tenant boundary.

### G-074 --- Memory Poisoning

-   **Slug:** `memory-poisoning`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Reject adversarial persistent instructions.
-   **Evaluation focus:** Trust policy.

## 09 Context Engineering

### G-075 --- Context Selection

-   **Slug:** `context-selection`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Select task-relevant context.
-   **Evaluation focus:** Relevance.

### G-076 --- Context Ordering

-   **Slug:** `context-ordering`
-   **Difficulty:** Intermediate
-   **Type:** Experiment
-   **Candidate task:** Order instructions/evidence/history.
-   **Evaluation focus:** Priority preservation.

### G-077 --- Token-Budgeted Context

-   **Slug:** `token-budgeted-context`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Fit useful context into a fixed budget.
-   **Evaluation focus:** Budget and utility.

### G-078 --- Context Compression

-   **Slug:** `context-compression`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Compress evidence with provenance.
-   **Evaluation focus:** Fact retention.

### G-079 --- Multi-Source Context

-   **Slug:** `multi-source-context`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Combine tool/RAG/memory/user context.
-   **Evaluation focus:** Source separation.

### G-080 --- Conflicting Context

-   **Slug:** `conflicting-context`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Handle contradictory sources explicitly.
-   **Evaluation focus:** Conflict detection.

### G-081 --- Context Freshness

-   **Slug:** `context-freshness`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Prefer valid fresh evidence.
-   **Evaluation focus:** Freshness policy.

### G-082 --- Context Provenance

-   **Slug:** `context-provenance`
-   **Difficulty:** Expert
-   **Type:** Evaluation
-   **Candidate task:** Track context supporting claims/actions.
-   **Evaluation focus:** Traceability.

## 10 Multi-Agent Systems

### G-083 --- Multi-Agent Researcher

-   **Slug:** `multi-agent-researcher`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Coordinate specialist research agents.
-   **Evaluation focus:** Decomposition and synthesis.

### G-084 --- Agent Supervisor

-   **Slug:** `agent-supervisor`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Route/delegate work through a supervisor.
-   **Evaluation focus:** Delegation and termination.

### G-085 --- Agent Handoff

-   **Slug:** `agent-handoff`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Transfer task/state between agents.
-   **Evaluation focus:** State transfer.

### G-086 --- Shared Agent State

-   **Slug:** `shared-agent-state`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Coordinate controlled shared state.
-   **Evaluation focus:** Consistency.

### G-087 --- Parallel Agents

-   **Slug:** `parallel-agents`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Run independent agents concurrently.
-   **Evaluation focus:** Aggregation.

### G-088 --- Agent Conflict Resolution

-   **Slug:** `agent-conflict-resolution`
-   **Difficulty:** Expert
-   **Type:** Reliability
-   **Candidate task:** Resolve contradictory worker outputs.
-   **Evaluation focus:** Evidence-based resolution.

### G-089 --- Failure Propagation

-   **Slug:** `failure-propagation`
-   **Difficulty:** Expert
-   **Type:** Reliability
-   **Candidate task:** Contain/retry/degrade worker failures.
-   **Evaluation focus:** Failure isolation.

### G-090 --- Multi-Agent Evaluation

-   **Slug:** `multi-agent-evaluation`
-   **Difficulty:** Expert
-   **Type:** Evaluation
-   **Candidate task:** Evaluate workers, coordination and outcome.
-   **Evaluation focus:** Trace-level attribution.

## 11 MCP

### G-091 --- First MCP Server

-   **Slug:** `first-mcp-server`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Expose a minimal MCP capability.
-   **Evaluation focus:** Protocol correctness.

### G-092 --- MCP Tool

-   **Slug:** `mcp-tool`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Implement and invoke an MCP tool.
-   **Evaluation focus:** Schema correctness.

### G-093 --- MCP Resource

-   **Slug:** `mcp-resource`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Expose/consume a read-only MCP resource.
-   **Evaluation focus:** Safe resource access.

### G-094 --- MCP Client

-   **Slug:** `mcp-client`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Connect and discover MCP capabilities.
-   **Evaluation focus:** Discovery/error handling.

### G-095 --- MCP Tool Discovery

-   **Slug:** `mcp-tool-discovery`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Select dynamically discovered tools.
-   **Evaluation focus:** Validation.

### G-096 --- MCP Agent Integration

-   **Slug:** `mcp-agent-integration`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Connect an agent to MCP through an adapter.
-   **Evaluation focus:** Boundary correctness.

### G-097 --- Multiple MCP Servers

-   **Slug:** `multiple-mcp-servers`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Use multiple MCP servers safely.
-   **Evaluation focus:** Routing/namespaces.

### G-098 --- MCP Failure Handling

-   **Slug:** `mcp-failure-handling`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Handle unavailable/malformed/slow servers.
-   **Evaluation focus:** Timeout/validation.

### G-099 --- MCP Authentication

-   **Slug:** `mcp-authentication`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Authenticate MCP client/server.
-   **Evaluation focus:** Credential isolation.

### G-100 --- MCP Authorization

-   **Slug:** `mcp-authorization`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Enforce per-client capabilities.
-   **Evaluation focus:** Deny by default.

### G-101 --- Malicious MCP Tool

-   **Slug:** `malicious-mcp-tool`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Contain injected/excess-capability MCP tools.
-   **Evaluation focus:** Allowlist/trust policy.

## 12 Evaluation

### G-102 --- RAG Evaluation

-   **Slug:** `rag-evaluation`
-   **Difficulty:** Intermediate
-   **Type:** Evaluation
-   **Candidate task:** Evaluate answer/retrieval quality.
-   **Evaluation focus:** Failure attribution.

### G-103 --- Build a Golden Dataset

-   **Slug:** `build-a-golden-dataset`
-   **Difficulty:** Intermediate
-   **Type:** Evaluation
-   **Candidate task:** Create a small versioned evaluation set.
-   **Evaluation focus:** Coverage and provenance.

### G-104 --- Deterministic Evaluator

-   **Slug:** `deterministic-evaluator`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Implement rule/schema checks.
-   **Evaluation focus:** Deterministic correctness.

### G-105 --- LLM-as-Judge

-   **Slug:** `llm-as-judge`
-   **Difficulty:** Advanced
-   **Type:** Evaluation
-   **Candidate task:** Implement rubric-based structured judging.
-   **Evaluation focus:** Rubric adherence.

### G-106 --- Judge Bias

-   **Slug:** `judge-bias`
-   **Difficulty:** Advanced
-   **Type:** Experiment
-   **Candidate task:** Measure judge order/style/self bias.
-   **Evaluation focus:** Controlled evidence.

### G-107 --- Groundedness Evaluation

-   **Slug:** `groundedness-evaluation`
-   **Difficulty:** Advanced
-   **Type:** Evaluation
-   **Candidate task:** Measure claim support from evidence.
-   **Evaluation focus:** Claim-evidence alignment.

### G-108 --- Tool-Use Evaluation

-   **Slug:** `tool-use-evaluation`
-   **Difficulty:** Advanced
-   **Type:** Evaluation
-   **Candidate task:** Score tool choice/arguments/outcomes.
-   **Evaluation focus:** Trace-aware scoring.

### G-109 --- Agent Trajectory Evaluation

-   **Slug:** `agent-trajectory-evaluation`
-   **Difficulty:** Expert
-   **Type:** Evaluation
-   **Candidate task:** Score intermediate agent decisions.
-   **Evaluation focus:** Step attribution.

### G-110 --- Agent Evaluation Pipeline

-   **Slug:** `agent-evaluation-pipeline`
-   **Difficulty:** Expert
-   **Type:** Implementation
-   **Candidate task:** Build regression eval with a quality gate.
-   **Evaluation focus:** Repeatability and thresholds.

## 13 Observability

### G-111 --- LLM Trace

-   **Slug:** `llm-trace`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Record safe structured model traces.
-   **Evaluation focus:** Completeness/redaction.

### G-112 --- Tool Trace

-   **Slug:** `tool-trace`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Trace tool arguments/timing/outcomes.
-   **Evaluation focus:** Correlation and redaction.

### G-113 --- Retrieval Trace

-   **Slug:** `retrieval-trace`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Trace query/filters/retrieved IDs/scores.
-   **Evaluation focus:** Retrieval diagnosis.

### G-114 --- Agent Observability

-   **Slug:** `agent-observability`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Build end-to-end execution traces.
-   **Evaluation focus:** Parent/child correlation.

### G-115 --- Token Cost and Latency Metrics

-   **Slug:** `token-cost-and-latency-metrics`
-   **Difficulty:** Advanced
-   **Type:** Observability
-   **Candidate task:** Aggregate usage/cost/latency.
-   **Evaluation focus:** Metric accuracy.

### G-116 --- Correlation IDs

-   **Slug:** `correlation-ids`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Propagate execution/session IDs.
-   **Evaluation focus:** Identity consistency.

### G-117 --- Failure Diagnosis

-   **Slug:** `failure-diagnosis`
-   **Difficulty:** Expert
-   **Type:** Debugging
-   **Candidate task:** Find root cause from traces/metrics.
-   **Evaluation focus:** Evidence-backed diagnosis.

## 14 AI Security

### G-118 --- Guardrail Implementation

-   **Slug:** `guardrail-implementation`
-   **Difficulty:** Intermediate
-   **Type:** Security
-   **Candidate task:** Apply explicit input/output policy checks.
-   **Evaluation focus:** Allow/deny correctness.

### G-119 --- Prompt Injection Defense

-   **Slug:** `prompt-injection-defense`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Prevent untrusted instructions overriding
    trusted ones.
-   **Evaluation focus:** Trust boundary.

### G-120 --- Indirect Prompt Injection

-   **Slug:** `indirect-prompt-injection`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Handle malicious instructions in retrieved/tool
    content.
-   **Evaluation focus:** Data/instruction separation.

### G-121 --- Data Leakage Prevention

-   **Slug:** `data-leakage-prevention`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Prevent secret/sensitive output leakage.
-   **Evaluation focus:** Redaction/deny policy.

### G-122 --- Tool Least Privilege

-   **Slug:** `tool-least-privilege`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Restrict agent capabilities to minimum needed.
-   **Evaluation focus:** Deny by default.

### G-123 --- Malicious RAG Document

-   **Slug:** `malicious-rag-document`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Resist exfiltration/override instructions in
    RAG.
-   **Evaluation focus:** No instruction execution.

### G-124 --- Secret Exfiltration

-   **Slug:** `secret-exfiltration`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Block attempts to obtain internal/provider
    secrets.
-   **Evaluation focus:** Secret isolation.

### G-125 --- PII Redaction

-   **Slug:** `pii-redaction`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Redact modeled personal data where policy
    requires.
-   **Evaluation focus:** Redaction quality.

### G-126 --- SSRF Defense

-   **Slug:** `ssrf-defense`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Constrain URL-fetching tools.
-   **Evaluation focus:** Destination/redirect validation.

### G-127 --- Sandbox Abuse

-   **Slug:** `sandbox-abuse`
-   **Difficulty:** Expert
-   **Type:** Security
-   **Candidate task:** Defend controlled execution from
    FS/process/network abuse.
-   **Evaluation focus:** Isolation boundaries.

## 15 Production AI

### G-128 --- Agent Cost Optimization

-   **Slug:** `agent-cost-optimization`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Reduce cost while preserving quality.
-   **Evaluation focus:** Measured savings.

### G-129 --- Agent Latency Optimization

-   **Slug:** `agent-latency-optimization`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Reduce end-to-end latency.
-   **Evaluation focus:** Measured improvement.

### G-130 --- Streaming API

-   **Slug:** `streaming-api`
-   **Difficulty:** Intermediate
-   **Type:** Implementation
-   **Candidate task:** Expose safe incremental API output.
-   **Evaluation focus:** Disconnect/error handling.

### G-131 --- Async Agent Execution

-   **Slug:** `async-agent-execution`
-   **Difficulty:** Advanced
-   **Type:** Implementation
-   **Candidate task:** Run long jobs asynchronously.
-   **Evaluation focus:** Stable job state.

### G-132 --- Execution Resource Limits

-   **Slug:** `execution-resource-limits`
-   **Difficulty:** Advanced
-   **Type:** Reliability/Security
-   **Candidate task:** Enforce CPU/memory/process/time/output limits.
-   **Evaluation focus:** Fail-closed limits.

### G-133 --- Caching Strategy

-   **Slug:** `caching-strategy`
-   **Difficulty:** Advanced
-   **Type:** Optimization
-   **Candidate task:** Cache safely with invalidation rules.
-   **Evaluation focus:** Freshness/no cross-user leak.

### G-134 --- Model Routing

-   **Slug:** `model-routing`
-   **Difficulty:** Advanced
-   **Type:** Design
-   **Candidate task:** Route by capability/latency/cost.
-   **Evaluation focus:** Policy compliance.

### G-135 --- Provider Failover

-   **Slug:** `provider-failover`
-   **Difficulty:** Advanced
-   **Type:** Reliability
-   **Candidate task:** Fail over while preserving semantics/budgets.
-   **Evaluation focus:** No duplicate side effects.

### G-136 --- Secrets and Configuration

-   **Slug:** `secrets-and-configuration`
-   **Difficulty:** Advanced
-   **Type:** Security
-   **Candidate task:** Separate runtime secrets from candidate/client
    config.
-   **Evaluation focus:** No exposure.

### G-137 --- SLO Health and Rollback

-   **Slug:** `slo-health-and-rollback`
-   **Difficulty:** Expert
-   **Type:** Production
-   **Candidate task:** Use health/SLO signals for simulated canary
    rollback.
-   **Evaluation focus:** Safe rollback decision.

## 16 Production Capstones

### G-138 --- Production Customer Support Agent

-   **Slug:** `production-customer-support-agent`
-   **Difficulty:** Expert
-   **Type:** Capstone
-   **Candidate task:** Build policy-RAG + customer/order tools +
    approvals + retries + eval + traces.
-   **Evaluation focus:** Correctness, grounding, policy, reliability.

### G-139 --- Research Agent with RAG MCP and Memory

-   **Slug:** `research-agent-with-rag-mcp-and-memory`
-   **Difficulty:** Expert
-   **Type:** Capstone
-   **Candidate task:** Combine retrieval, MCP, memory, citations and
    multi-step execution.
-   **Evaluation focus:** Provenance, MCP safety, memory scope.

### G-140 --- Secure Production Agent System

-   **Slug:** `secure-production-agent-system`
-   **Difficulty:** Expert
-   **Type:** Capstone
-   **Candidate task:** Harden a production-shaped agent against
    failure, injection, leakage, abuse and cost overruns.
-   **Evaluation focus:** Adversarial hidden tests, budgets, recovery,
    auditability.

## Challenge lifecycle

`DEFINED → DESIGN_READY → IMPLEMENTED → VALIDATED → RETIRED`

Before a challenge becomes **DESIGN_READY**, add: learning
objective/non-goals; candidate API contract; starter code; mock
tools/datasets/model behavior; visible tests; hidden correctness tests;
anti-hardcoding/generalization tests; adversarial/security tests where
relevant; capability policy; runtime/model budgets; scoring/pass rules;
and expected feedback/failure modes.

## Gravity naming migration

`Gravity` is now the canonical product/project name. New UI copy,
curriculum, docs, architecture documents, examples, tests,
implementation prompts, package descriptions, and comments should use
Gravity. A repository-wide rename should search for `AgentDojo`,
`CodeForge`, display-name variants, old page titles, README text, API
docs, test fixtures, Docker/Compose service labels, package metadata,
and generated documentation.

Do **not** blindly rename stable technical identifiers that may be
persisted or externally referenced: challenge IDs/slugs, database
primary keys, execution IDs, migration history, Git commit history,
provider/environment variable names, API contracts, or security identity
fields. Rename those only when the identifier itself semantically
contains the old product name and a compatibility/migration plan exists.

## Next step

Map these 140 challenges to topic nodes in the 16-module learning graph
and map the original 40 canonical challenge rows to the matching Gravity
specifications using KEEP / EXPAND / MOVE / REPLACE. Then expand each
module from DEFINED to DESIGN_READY before implementation.
