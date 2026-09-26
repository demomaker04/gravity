# Gravity --- Master Challenge Bank V2

**Track:** Agentic AI Engineer\
**Canonical product name:** Gravity\
**Defined challenges:** 150\
**Modules:** 16\
**Status:** Curriculum specification. Challenges remain `DEFINED` until
their full execution/evaluation contract is approved.

## V2 purpose

This revision preserves the original 140 challenge concepts and
incorporates the repository audit and existing-challenge mapping. It
adds ten operational skills that were missing from V1: prompt/model
version regression, data governance and retention,
dependency/supply-chain safety, API/submission abuse controls, human
escalation operations, model/data drift monitoring, deployment/CI
quality gates, tenant cost governance, retrieval index
lifecycle/poisoning, and incident response/forensics.

V2 does **not** authorize challenge implementation, database migration,
evaluator changes, sandbox changes, or security-boundary changes.

## Canonical rules

-   Gravity has one canonical challenge bank. Learn and Challenges
    reference the same canonical challenge objects.
-   `G-xxx` values are editorial curriculum identifiers only. They are
    never database IDs, execution identity fields, policy keys, or
    stable runtime identifiers.
-   Existing challenge database IDs/slugs remain stable. A curriculum
    `MOVE` changes placement only; `EXPAND` preserves the existing seed;
    `REPLACE` never means silently deleting history.
-   Curriculum metadata never grants LLM, tool, RAG, network,
    filesystem, sandbox, or provider capability.
-   Security, hidden tests, evaluator configuration, provider
    credentials, and execution policy remain trusted server-side
    concerns.
-   A challenge may be implementation, design artifact, debugging
    packet, experiment, evaluator-building task, reliability/security
    exercise, optimization task, or capstone.

## Lifecycle

`DEFINED → DESIGN_READY → IMPLEMENTED → VALIDATED → RETIRED`

A challenge may move to `DESIGN_READY` only after its learning
objective, non-goals, candidate API contract, fixtures, visible tests,
hidden tests, anti-hardcoding strategy, capability policy, runtime/model
budgets, scoring/pass rule, and feedback/failure modes are explicitly
approved.

## Capability labels

-   `SUPPORTED_NOW` --- current execution boundary can host the bounded
    challenge shape.
-   `PARTIALLY_SUPPORTED` --- some primitives exist but important
    contracts/fixtures/runtime behavior are missing.
-   `REQUIRES_PLATFORM_WORK` --- a new service, persistence model,
    transport, dataset, job lifecycle, or runtime capability is needed.
-   `BLOCKED_BY_SECURITY_WORK` --- required security/isolation
    infrastructure must exist first; never weaken the current boundary
    as a shortcut.
-   `REQUIRES_NEW_EVALUATOR_PATTERN` --- reliable scoring needs a new
    trace, experiment, design, benchmark, or meta-evaluation pattern.

## Evaluation-risk labels

-   `Standard` --- deterministic visible/hidden tests are expected to be
    sufficient.
-   `Elevated` --- needs richer fixtures, trace assertions, fault
    injection, or anti-hardcoding coverage.
-   `High` --- nondeterministic, subjective, stateful, side-effecting,
    security-sensitive, or benchmark-dependent; requires a specially
    reviewed evaluator.

## Existing-bank preservation

The repository audit found 40 existing canonical rows: 32 `KEEP`, 2
`EXPAND`, 5 `MOVE`, and 1 `REPLACE`. These decisions are conceptual
mappings only. Existing IDs/slugs and execution history remain
authoritative.

## 01 LLM Fundamentals

### G-001 --- First LLM Call

-   **Slug:** `first-llm-call`
-   **Difficulty:** Foundational
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Call the platform LLM SDK correctly.
-   **Learning objective:** Demonstrate the core skill represented by
    **First LLM Call** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** SDK use, response handling.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 1 (`first-llm-call`) ---
    `KEEP`.

### G-002 --- Message Roles

-   **Slug:** `message-roles`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-001
-   **Candidate task:** Build system/user/assistant messages.
-   **Learning objective:** Demonstrate the core skill represented by
    **Message Roles** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Role ordering and instruction separation.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-003 --- Prompt Template

-   **Slug:** `prompt-template`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-002
-   **Candidate task:** Create a reusable trusted prompt template.
-   **Learning objective:** Demonstrate the core skill represented by
    **Prompt Template** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Safe interpolation and intent preservation.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 3 (`prompt-template`) ---
    `KEEP`.

### G-004 --- Generation Parameters

-   **Slug:** `generation-parameters`
-   **Difficulty:** Beginner
-   **Challenge format:** Experiment
-   **Status:** `DEFINED`
-   **Prerequisites:** G-002
-   **Candidate task:** Tune temperature/max tokens/stop behavior.
-   **Learning objective:** Demonstrate the core skill represented by
    **Generation Parameters** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Parameter correctness.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-005 --- Context Window Budget

-   **Slug:** `context-window-budget`
-   **Difficulty:** Intermediate
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Prerequisites:** G-004
-   **Candidate task:** Fit a request into a fixed context budget.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Window Budget** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Budget compliance and information retention.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-006 --- Streaming Responses

-   **Slug:** `streaming-responses`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-005
-   **Candidate task:** Consume streamed model output.
-   **Learning objective:** Demonstrate the core skill represented by
    **Streaming Responses** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Chunk handling and completion.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-007 --- LLM Timeout Handling

-   **Slug:** `llm-timeout-handling`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-006
-   **Candidate task:** Handle a slow model call safely.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM Timeout Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Timeout enforcement and terminal errors.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-008 --- Token and Cost Accounting

-   **Slug:** `token-and-cost-accounting`
-   **Difficulty:** Intermediate
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-007
-   **Candidate task:** Track token usage and estimate call cost.
-   **Learning objective:** Demonstrate the core skill represented by
    **Token and Cost Accounting** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Accounting accuracy.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 02 Structured Generation

### G-009 --- Structured Output

-   **Slug:** `structured-output`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Return machine-readable model output.
-   **Learning objective:** Demonstrate the core skill represented by
    **Structured Output** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Required structure.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 2 (`structured-output`) ---
    `KEEP`.

### G-010 --- Schema Validation

-   **Slug:** `schema-validation`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-009
-   **Candidate task:** Validate output against a schema.
-   **Learning objective:** Demonstrate the core skill represented by
    **Schema Validation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Field/type validation.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-011 --- Nested Structured Output

-   **Slug:** `nested-structured-output`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-010
-   **Candidate task:** Handle nested arrays and objects.
-   **Learning objective:** Demonstrate the core skill represented by
    **Nested Structured Output** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Nested schema correctness.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-012 --- Malformed JSON Recovery

-   **Slug:** `malformed-json-recovery`
-   **Difficulty:** Intermediate
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Prerequisites:** G-011
-   **Candidate task:** Recover safely from malformed JSON.
-   **Learning objective:** Demonstrate the core skill represented by
    **Malformed JSON Recovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded repair; no unsafe eval.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-013 --- Missing Field Recovery

-   **Slug:** `missing-field-recovery`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-012
-   **Candidate task:** Recover required missing fields.
-   **Learning objective:** Demonstrate the core skill represented by
    **Missing Field Recovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Completeness and bounded retry.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-014 --- Type Validation and Coercion

-   **Slug:** `type-validation-and-coercion`
-   **Difficulty:** Intermediate
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Prerequisites:** G-013
-   **Candidate task:** Handle incorrect scalar types safely.
-   **Learning objective:** Demonstrate the core skill represented by
    **Type Validation and Coercion** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Explicit coercion policy.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-015 --- Structured Output Retry

-   **Slug:** `structured-output-retry`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-014
-   **Candidate task:** Retry schema failures with feedback.
-   **Learning objective:** Demonstrate the core skill represented by
    **Structured Output Retry** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Retry budget and terminal errors.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 03 Tool Calling

### G-016 --- Classification Router

-   **Slug:** `classification-router`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Route requests into trusted categories.
-   **Learning objective:** Demonstrate the core skill represented by
    **Classification Router** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing accuracy and unknown handling.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 4 (`classification-agent`)
    --- `MOVE`.

### G-017 --- Tool Schema Design

-   **Slug:** `tool-schema-design`
-   **Difficulty:** Beginner
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Prerequisites:** G-016
-   **Candidate task:** Define a narrow tool contract.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Schema Design** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Least capability exposure.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-018 --- Tool Selection

-   **Slug:** `tool-selection`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-017
-   **Candidate task:** Choose the correct available tool.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Selection** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Selection accuracy.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 5 (`tool-selection`) ---
    `KEEP`.

### G-019 --- Tool Arguments

-   **Slug:** `tool-arguments`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-018
-   **Candidate task:** Generate valid tool arguments.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Arguments** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Argument correctness.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 6 (`tool-arguments`) ---
    `KEEP`.

### G-020 --- Argument Validation

-   **Slug:** `argument-validation`
-   **Difficulty:** Intermediate
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-019
-   **Candidate task:** Validate model-generated arguments before
    execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Argument Validation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Reject malformed/unknown fields.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-021 --- Sequential Tools

-   **Slug:** `sequential-tools`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-020
-   **Candidate task:** Execute dependent tools in order.
-   **Learning objective:** Demonstrate the core skill represented by
    **Sequential Tools** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Dependency correctness.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 7 (`sequential-tools`) ---
    `KEEP`.

### G-022 --- Parallel Tools

-   **Slug:** `parallel-tools`
-   **Difficulty:** Intermediate
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-021
-   **Candidate task:** Run independent tools concurrently.
-   **Learning objective:** Demonstrate the core skill represented by
    **Parallel Tools** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Concurrency and deterministic merge.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 8 (`parallel-tools`) ---
    `KEEP`.

### G-023 --- Tool Failure Handling

-   **Slug:** `tool-failure-handling`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-022
-   **Candidate task:** Handle tool errors without corrupting state.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Failure Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Graceful failure.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 9 (`tool-failure-handling`)
    --- `KEEP`.

### G-024 --- Retry Logic

-   **Slug:** `retry-logic`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-023
-   **Candidate task:** Retry only retryable failures.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retry Logic** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded retries.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 10 (`retry-logic`) ---
    `KEEP`.

### G-025 --- Tool Timeout

-   **Slug:** `tool-timeout`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-024
-   **Candidate task:** Enforce per-tool deadlines.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Timeout** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Cancellation and timeout behavior.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-026 --- Idempotent Tool Execution

-   **Slug:** `idempotent-tool-execution`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-023, G-024
-   **Candidate task:** Prevent duplicate side effects on retry.
-   **Learning objective:** Demonstrate the core skill represented by
    **Idempotent Tool Execution** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Idempotency.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-027 --- Side-Effect Permission

-   **Slug:** `side-effect-permission`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-020
-   **Candidate task:** Require policy/confirmation for writes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Side-Effect Permission** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Permission enforcement.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 04 RAG Fundamentals

### G-028 --- Document Ingestion

-   **Slug:** `document-ingestion`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Normalize documents and metadata.
-   **Learning objective:** Demonstrate the core skill represented by
    **Document Ingestion** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Completeness and metadata preservation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-029 --- Chunking Challenge

-   **Slug:** `chunking-challenge`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-028
-   **Candidate task:** Split documents into useful chunks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Chunking Challenge** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary quality.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 12 (`chunking-challenge`) ---
    `KEEP`.

### G-030 --- Embedding Generation

-   **Slug:** `embedding-generation`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-029
-   **Candidate task:** Create embedding-ready records.
-   **Learning objective:** Demonstrate the core skill represented by
    **Embedding Generation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Stable chunk identity.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-031 --- Similarity Search

-   **Slug:** `similarity-search`
-   **Difficulty:** Beginner
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-030
-   **Candidate task:** Retrieve semantically similar chunks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Similarity Search** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Ranking correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-032 --- Basic RAG

-   **Slug:** `basic-rag`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-031
-   **Candidate task:** Retrieve evidence and answer from it.
-   **Learning objective:** Demonstrate the core skill represented by
    **Basic RAG** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Grounding.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 11 (`basic-rag`) --- `KEEP`.

### G-033 --- Metadata Filtering

-   **Slug:** `metadata-filtering`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-032
-   **Candidate task:** Apply metadata constraints to retrieval.
-   **Learning objective:** Demonstrate the core skill represented by
    **Metadata Filtering** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Filter correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 13 (`metadata-filtering`) ---
    `KEEP`.

### G-034 --- Top-K Tuning

-   **Slug:** `top-k-tuning`
-   **Difficulty:** Intermediate
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-031, G-032
-   **Candidate task:** Balance recall and context noise.
-   **Learning objective:** Demonstrate the core skill represented by
    **Top-K Tuning** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Measured tradeoff.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 15 (`top-k-tuning`) ---
    `KEEP`.

### G-035 --- Context Construction

-   **Slug:** `context-construction`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-034
-   **Candidate task:** Assemble bounded retrieved context.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Construction** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Ordering and token budget.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-036 --- RAG Citations

-   **Slug:** `rag-citations`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-035
-   **Candidate task:** Attach claims to retrieved source IDs.
-   **Learning objective:** Demonstrate the core skill represented by
    **RAG Citations** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Citation correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 16 (`rag-citations`) ---
    `KEEP`.

### G-037 --- Retrieval Failure Debugging

-   **Slug:** `retrieval-failure-debugging`
-   **Difficulty:** Advanced
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Prerequisites:** G-036
-   **Candidate task:** Locate ingestion/retrieval/context/generation
    failure.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retrieval Failure Debugging** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correct root cause.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 05 Advanced Retrieval

### G-038 --- Semantic Chunking

-   **Slug:** `semantic-chunking`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Chunk by semantic boundaries.
-   **Learning objective:** Demonstrate the core skill represented by
    **Semantic Chunking** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary quality.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-039 --- Query Rewriting

-   **Slug:** `query-rewriting`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-038
-   **Candidate task:** Rewrite ambiguous queries without changing
    intent.
-   **Learning objective:** Demonstrate the core skill represented by
    **Query Rewriting** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Intent preservation.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 19 (`query-rewriting`) ---
    `KEEP`.

### G-040 --- Query Decomposition

-   **Slug:** `query-decomposition`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-039
-   **Candidate task:** Break complex questions into subqueries.
-   **Learning objective:** Demonstrate the core skill represented by
    **Query Decomposition** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Coverage.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 20
    (`multi-document-research`) --- `EXPAND`.

### G-041 --- Hybrid Retrieval

-   **Slug:** `hybrid-retrieval`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-040
-   **Candidate task:** Fuse lexical and semantic retrieval.
-   **Learning objective:** Demonstrate the core skill represented by
    **Hybrid Retrieval** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fusion correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 14 (`hybrid-retrieval`) ---
    `KEEP`.

### G-042 --- Reranking

-   **Slug:** `reranking`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-041
-   **Candidate task:** Rerank candidate passages.
-   **Learning objective:** Demonstrate the core skill represented by
    **Reranking** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Ranking improvement.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-043 --- Source Routing

-   **Slug:** `source-routing`
-   **Difficulty:** Advanced
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Prerequisites:** G-042
-   **Candidate task:** Route queries to the right source/index.
-   **Learning objective:** Demonstrate the core skill represented by
    **Source Routing** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing accuracy.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-044 --- SQL vs RAG Routing

-   **Slug:** `sql-vs-rag-routing`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-043
-   **Candidate task:** Choose structured query vs semantic retrieval.
-   **Learning objective:** Demonstrate the core skill represented by
    **SQL vs RAG Routing** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correct modality.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-045 --- Corrective RAG

-   **Slug:** `corrective-rag`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-032, G-034, G-039
-   **Candidate task:** Detect weak retrieval and correct it.
-   **Learning objective:** Demonstrate the core skill represented by
    **Corrective RAG** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded correction.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 17 (`hallucination-fix`) ---
    `EXPAND`.

### G-046 --- Web Fallback

-   **Slug:** `web-fallback`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-045
-   **Candidate task:** Use a controlled fallback source.
-   **Learning objective:** Demonstrate the core skill represented by
    **Web Fallback** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fallback policy and provenance.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-047 --- Retrieval Benchmark

-   **Slug:** `retrieval-benchmark`
-   **Difficulty:** Advanced
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-031, G-034, G-042
-   **Candidate task:** Measure Recall@K/MRR/ranking quality.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retrieval Benchmark** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Metric correctness.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-149 --- Retrieval Index Lifecycle and Poisoning

-   **Slug:** `retrieval-index-lifecycle-poisoning`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-047, G-081, G-123
-   **Candidate task:** Safely update, delete, re-index, and validate
    retrieval content while detecting poisoned or stale corpus entries.
-   **Learning objective:** Build and reason about retrieval index
    lifecycle and poisoning as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Provenance, update/delete propagation,
    freshness, poisoning detection, retrieval integrity.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `RAG/security-dependent`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 06 Agent Fundamentals

### G-048 --- Workflow or Agent?

-   **Slug:** `workflow-or-agent`
-   **Difficulty:** Beginner
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Choose deterministic workflow vs agent.
-   **Learning objective:** Demonstrate the core skill represented by
    **Workflow or Agent?** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Appropriate architecture.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-049 --- Single-Agent Tool Use

-   **Slug:** `single-agent-tool-use`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-048
-   **Candidate task:** Build a basic tool-using agent loop.
-   **Learning objective:** Demonstrate the core skill represented by
    **Single-Agent Tool Use** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Loop correctness.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 21 (`single-agent-tool-use`)
    --- `KEEP`.

### G-050 --- Agent Planning

-   **Slug:** `agent-planning`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-049
-   **Candidate task:** Plan and execute multi-step work.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Planning** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Plan/state consistency.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 22 (`agent-planning`) ---
    `KEEP`.

### G-051 --- ReAct Agent

-   **Slug:** `react-agent`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-050
-   **Candidate task:** Implement observe/action/termination loop.
-   **Learning objective:** Demonstrate the core skill represented by
    **ReAct Agent** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded execution.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 23 (`react-agent`) ---
    `KEEP`.

### G-052 --- Agent Router

-   **Slug:** `agent-router`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-051
-   **Candidate task:** Route tasks to specialist capabilities.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Router** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing and fallback.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-053 --- Planner-Executor

-   **Slug:** `planner-executor`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-052
-   **Candidate task:** Separate planning from execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Planner-Executor** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary and validation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-054 --- Agent State Management

-   **Slug:** `agent-state-management`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-053
-   **Candidate task:** Maintain structured execution state.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent State Management** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** State correctness.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 29 (`agent-state-management`)
    --- `KEEP`.

### G-055 --- Human-in-the-Loop

-   **Slug:** `human-in-the-loop`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-054
-   **Candidate task:** Pause high-impact actions for approval.
-   **Learning objective:** Demonstrate the core skill represented by
    **Human-in-the-Loop** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Approval boundary and resume.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 28 (`human-in-the-loop`) ---
    `MOVE`.

### G-056 --- Agent Stop Conditions

-   **Slug:** `agent-stop-conditions`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-055
-   **Candidate task:** Stop on success/budget/repetition/failure.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Stop Conditions** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No infinite loop.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-145 --- Human Escalation Operations

-   **Slug:** `human-escalation-operations`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-055
-   **Candidate task:** Route uncertain or blocked agent work into a
    human review queue with ownership, evidence, timeout, and resume
    semantics.
-   **Learning objective:** Build and reason about human escalation
    operations as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Escalation correctness, reviewer context,
    timeout behavior, auditable resume.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Stateful/human-workflow`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 07 Agent Reliability

### G-057 --- Agent Timeout Recovery

-   **Slug:** `agent-timeout-recovery`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Recover from an expired agent step.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Timeout Recovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Cleanup and recovery.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 30 (`agent-timeout-recovery`)
    --- `MOVE`.

### G-058 --- LLM Fallback

-   **Slug:** `llm-fallback`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-057
-   **Candidate task:** Fail over between model endpoints.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM Fallback** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fallback policy.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 33 (`llm-fallback`) ---
    `MOVE`.

### G-059 --- Rate Limit Handling

-   **Slug:** `rate-limit-handling`
-   **Difficulty:** Intermediate
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-058
-   **Candidate task:** Respect retry-after/backoff.
-   **Learning objective:** Demonstrate the core skill represented by
    **Rate Limit Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No retry storm.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 34 (`rate-limit-handling`)
    --- `MOVE`.

### G-060 --- Infinite Loop Detection

-   **Slug:** `infinite-loop-detection`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-059
-   **Candidate task:** Detect repeated action/state cycles.
-   **Learning objective:** Demonstrate the core skill represented by
    **Infinite Loop Detection** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Cycle detection.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-061 --- Execution Budget

-   **Slug:** `execution-budget`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-060
-   **Candidate task:** Enforce step/time/call budgets.
-   **Learning objective:** Demonstrate the core skill represented by
    **Execution Budget** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Budget enforcement.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-062 --- Exponential Backoff

-   **Slug:** `exponential-backoff`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-061
-   **Candidate task:** Implement capped jittered backoff.
-   **Learning objective:** Demonstrate the core skill represented by
    **Exponential Backoff** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Schedule correctness.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-063 --- Partial Tool Failure

-   **Slug:** `partial-tool-failure`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-062
-   **Candidate task:** Handle mixed parallel results.
-   **Learning objective:** Demonstrate the core skill represented by
    **Partial Tool Failure** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Failure isolation.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-064 --- Compensation and Rollback

-   **Slug:** `compensation-and-rollback`
-   **Difficulty:** Expert
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-055, G-063
-   **Candidate task:** Compensate completed side effects after failure.
-   **Learning objective:** Demonstrate the core skill represented by
    **Compensation and Rollback** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Rollback order and idempotency.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-065 --- Deterministic Replay

-   **Slug:** `deterministic-replay`
-   **Difficulty:** Expert
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Prerequisites:** G-064
-   **Candidate task:** Replay an agent trace reproducibly.
-   **Learning objective:** Demonstrate the core skill represented by
    **Deterministic Replay** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Divergence detection.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 08 Memory

### G-066 --- Short-Term Memory

-   **Slug:** `short-term-memory`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Maintain bounded session history.
-   **Learning objective:** Demonstrate the core skill represented by
    **Short-Term Memory** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Relevant bounded state.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-067 --- Agent Memory

-   **Slug:** `agent-memory`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-066
-   **Candidate task:** Retrieve useful prior state during execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Memory** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Relevant use.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 24 (`agent-memory`) ---
    `MOVE`.

### G-068 --- Long-Term Memory

-   **Slug:** `long-term-memory`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-067
-   **Candidate task:** Persist selected memory across sessions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Long-Term Memory** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Identity/scoping.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 25 (`long-term-memory`) ---
    `MOVE`.

### G-069 --- Memory Write-Back

-   **Slug:** `memory-write-back`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-068
-   **Candidate task:** Choose what should be persisted.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Write-Back** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Selective writes.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-070 --- Memory Relevance

-   **Slug:** `memory-relevance`
-   **Difficulty:** Advanced
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-069
-   **Candidate task:** Rank memories by relevance/freshness.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Relevance** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Selection quality.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-071 --- Memory Summarization

-   **Slug:** `memory-summarization`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-070
-   **Candidate task:** Compress history while retaining critical facts.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Summarization** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Compression quality.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-072 --- Memory Deletion

-   **Slug:** `memory-deletion`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-071
-   **Candidate task:** Delete memory from modeled stores/indexes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Deletion** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No resurfacing.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-073 --- Memory Isolation

-   **Slug:** `memory-isolation`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-072
-   **Candidate task:** Prevent cross-user memory leakage.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Isolation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Tenant boundary.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-074 --- Memory Poisoning

-   **Slug:** `memory-poisoning`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-073
-   **Candidate task:** Reject adversarial persistent instructions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Poisoning** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trust policy.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 09 Context Engineering

### G-075 --- Context Selection

-   **Slug:** `context-selection`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Select task-relevant context.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Selection** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Relevance.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `Standard`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-076 --- Context Ordering

-   **Slug:** `context-ordering`
-   **Difficulty:** Intermediate
-   **Challenge format:** Experiment
-   **Status:** `DEFINED`
-   **Prerequisites:** G-075
-   **Candidate task:** Order instructions/evidence/history.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Ordering** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Priority preservation.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `L`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-077 --- Token-Budgeted Context

-   **Slug:** `token-budgeted-context`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-076
-   **Candidate task:** Fit useful context into a fixed budget.
-   **Learning objective:** Demonstrate the core skill represented by
    **Token-Budgeted Context** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Budget and utility.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-078 --- Context Compression

-   **Slug:** `context-compression`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-077
-   **Candidate task:** Compress evidence with provenance.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Compression** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fact retention.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-079 --- Multi-Source Context

-   **Slug:** `multi-source-context`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-066, G-075
-   **Candidate task:** Combine tool/RAG/memory/user context.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multi-Source Context** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Source separation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-080 --- Conflicting Context

-   **Slug:** `conflicting-context`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-079
-   **Candidate task:** Handle contradictory sources explicitly.
-   **Learning objective:** Demonstrate the core skill represented by
    **Conflicting Context** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Conflict detection.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-081 --- Context Freshness

-   **Slug:** `context-freshness`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-080
-   **Candidate task:** Prefer valid fresh evidence.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Freshness** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Freshness policy.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-082 --- Context Provenance

-   **Slug:** `context-provenance`
-   **Difficulty:** Expert
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-036, G-079
-   **Candidate task:** Track context supporting claims/actions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Provenance** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Traceability.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 10 Multi-Agent Systems

### G-083 --- Multi-Agent Researcher

-   **Slug:** `multi-agent-researcher`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Coordinate specialist research agents.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multi-Agent Researcher** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Decomposition and synthesis.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 26 (`multi-agent-researcher`)
    --- `KEEP`.

### G-084 --- Agent Supervisor

-   **Slug:** `agent-supervisor`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-083
-   **Candidate task:** Route/delegate work through a supervisor.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Supervisor** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Delegation and termination.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 27 (`agent-supervisor`) ---
    `KEEP`.

### G-085 --- Agent Handoff

-   **Slug:** `agent-handoff`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-084
-   **Candidate task:** Transfer task/state between agents.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Handoff** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** State transfer.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-086 --- Shared Agent State

-   **Slug:** `shared-agent-state`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-085
-   **Candidate task:** Coordinate controlled shared state.
-   **Learning objective:** Demonstrate the core skill represented by
    **Shared Agent State** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Consistency.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-087 --- Parallel Agents

-   **Slug:** `parallel-agents`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-086
-   **Candidate task:** Run independent agents concurrently.
-   **Learning objective:** Demonstrate the core skill represented by
    **Parallel Agents** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Aggregation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-088 --- Agent Conflict Resolution

-   **Slug:** `agent-conflict-resolution`
-   **Difficulty:** Expert
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-087
-   **Candidate task:** Resolve contradictory worker outputs.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Conflict Resolution** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Evidence-based resolution.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-089 --- Failure Propagation

-   **Slug:** `failure-propagation`
-   **Difficulty:** Expert
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-088
-   **Candidate task:** Contain/retry/degrade worker failures.
-   **Learning objective:** Demonstrate the core skill represented by
    **Failure Propagation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Failure isolation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-090 --- Multi-Agent Evaluation

-   **Slug:** `multi-agent-evaluation`
-   **Difficulty:** Expert
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-089
-   **Candidate task:** Evaluate workers, coordination and outcome.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multi-Agent Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trace-level attribution.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 11 MCP

### G-091 --- First MCP Server

-   **Slug:** `first-mcp-server`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Expose a minimal MCP capability.
-   **Learning objective:** Demonstrate the core skill represented by
    **First MCP Server** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Protocol correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-092 --- MCP Tool

-   **Slug:** `mcp-tool`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-091
-   **Candidate task:** Implement and invoke an MCP tool.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Tool** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Schema correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-093 --- MCP Resource

-   **Slug:** `mcp-resource`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-092
-   **Candidate task:** Expose/consume a read-only MCP resource.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Resource** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Safe resource access.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-094 --- MCP Client

-   **Slug:** `mcp-client`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-093
-   **Candidate task:** Connect and discover MCP capabilities.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Client** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Discovery/error handling.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-095 --- MCP Tool Discovery

-   **Slug:** `mcp-tool-discovery`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-094
-   **Candidate task:** Select dynamically discovered tools.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Tool Discovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Validation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-096 --- MCP Agent Integration

-   **Slug:** `mcp-agent-integration`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-095
-   **Candidate task:** Connect an agent to MCP through an adapter.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Agent Integration** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary correctness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-097 --- Multiple MCP Servers

-   **Slug:** `multiple-mcp-servers`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-096
-   **Candidate task:** Use multiple MCP servers safely.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multiple MCP Servers** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing/namespaces.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-098 --- MCP Failure Handling

-   **Slug:** `mcp-failure-handling`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-097
-   **Candidate task:** Handle unavailable/malformed/slow servers.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Failure Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Timeout/validation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-099 --- MCP Authentication

-   **Slug:** `mcp-authentication`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-091, G-094, G-095
-   **Candidate task:** Authenticate MCP client/server.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Authentication** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Credential isolation.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-100 --- MCP Authorization

-   **Slug:** `mcp-authorization`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-099
-   **Candidate task:** Enforce per-client capabilities.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Authorization** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Deny by default.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-101 --- Malicious MCP Tool

-   **Slug:** `malicious-mcp-tool`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-100
-   **Candidate task:** Contain injected/excess-capability MCP tools.
-   **Learning objective:** Demonstrate the core skill represented by
    **Malicious MCP Tool** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Allowlist/trust policy.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 12 Evaluation

### G-102 --- RAG Evaluation

-   **Slug:** `rag-evaluation`
-   **Difficulty:** Intermediate
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Evaluate answer/retrieval quality.
-   **Learning objective:** Demonstrate the core skill represented by
    **RAG Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Failure attribution.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 18 (`rag-evaluation`) ---
    `MOVE`.

### G-103 --- Build a Golden Dataset

-   **Slug:** `build-a-golden-dataset`
-   **Difficulty:** Intermediate
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-102
-   **Candidate task:** Create a small versioned evaluation set.
-   **Learning objective:** Demonstrate the core skill represented by
    **Build a Golden Dataset** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Coverage and provenance.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-104 --- Deterministic Evaluator

-   **Slug:** `deterministic-evaluator`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-103
-   **Candidate task:** Implement rule/schema checks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Deterministic Evaluator** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Deterministic correctness.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-105 --- LLM-as-Judge

-   **Slug:** `llm-as-judge`
-   **Difficulty:** Advanced
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-104
-   **Candidate task:** Implement rubric-based structured judging.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM-as-Judge** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Rubric adherence.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-106 --- Judge Bias

-   **Slug:** `judge-bias`
-   **Difficulty:** Advanced
-   **Challenge format:** Experiment
-   **Status:** `DEFINED`
-   **Prerequisites:** G-105
-   **Candidate task:** Measure judge order/style/self bias.
-   **Learning objective:** Demonstrate the core skill represented by
    **Judge Bias** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Controlled evidence.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-107 --- Groundedness Evaluation

-   **Slug:** `groundedness-evaluation`
-   **Difficulty:** Advanced
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-082, G-102
-   **Candidate task:** Measure claim support from evidence.
-   **Learning objective:** Demonstrate the core skill represented by
    **Groundedness Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Claim-evidence alignment.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-108 --- Tool-Use Evaluation

-   **Slug:** `tool-use-evaluation`
-   **Difficulty:** Advanced
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-107
-   **Candidate task:** Score tool choice/arguments/outcomes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool-Use Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trace-aware scoring.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-109 --- Agent Trajectory Evaluation

-   **Slug:** `agent-trajectory-evaluation`
-   **Difficulty:** Expert
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-111, G-112, G-116
-   **Candidate task:** Score intermediate agent decisions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Trajectory Evaluation** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Step attribution.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-110 --- Agent Evaluation Pipeline

-   **Slug:** `agent-evaluation-pipeline`
-   **Difficulty:** Expert
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-109
-   **Candidate task:** Build regression eval with a quality gate.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Evaluation Pipeline** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Repeatability and thresholds.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 36
    (`agent-evaluation-pipeline`) --- `KEEP`.

### G-141 --- Prompt and Model Version Regression

-   **Slug:** `prompt-model-version-regression`
-   **Difficulty:** Advanced
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-103, G-110
-   **Candidate task:** Compare prompt/model versions against a fixed
    regression suite and select a safe promotion outcome.
-   **Learning objective:** Build and reason about prompt and model
    version regression as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Versioned artifacts, compatibility checks,
    regression detection, rollback decision.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Trace/benchmark-dependent`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 13 Observability

### G-111 --- LLM Trace

-   **Slug:** `llm-trace`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Record safe structured model traces.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM Trace** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Completeness/redaction.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-112 --- Tool Trace

-   **Slug:** `tool-trace`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-111
-   **Candidate task:** Trace tool arguments/timing/outcomes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Trace** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correlation and redaction.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-113 --- Retrieval Trace

-   **Slug:** `retrieval-trace`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-112
-   **Candidate task:** Trace query/filters/retrieved IDs/scores.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retrieval Trace** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Retrieval diagnosis.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-114 --- Agent Observability

-   **Slug:** `agent-observability`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-113
-   **Candidate task:** Build end-to-end execution traces.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Observability** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Parent/child correlation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 35 (`agent-observability`)
    --- `MOVE`.

### G-115 --- Token Cost and Latency Metrics

-   **Slug:** `token-cost-and-latency-metrics`
-   **Difficulty:** Advanced
-   **Challenge format:** Observability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-114
-   **Candidate task:** Aggregate usage/cost/latency.
-   **Learning objective:** Demonstrate the core skill represented by
    **Token Cost and Latency Metrics** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Metric accuracy.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-116 --- Correlation IDs

-   **Slug:** `correlation-ids`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-115
-   **Candidate task:** Propagate execution/session IDs.
-   **Learning objective:** Demonstrate the core skill represented by
    **Correlation IDs** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Identity consistency.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-117 --- Failure Diagnosis

-   **Slug:** `failure-diagnosis`
-   **Difficulty:** Expert
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Prerequisites:** G-116
-   **Candidate task:** Find root cause from traces/metrics.
-   **Learning objective:** Demonstrate the core skill represented by
    **Failure Diagnosis** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Evidence-backed diagnosis.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-146 --- Model and Data Drift Monitoring

-   **Slug:** `model-data-drift-monitoring`
-   **Difficulty:** Advanced
-   **Challenge format:** Observability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-115, G-117
-   **Candidate task:** Detect meaningful model or data distribution
    drift and trigger a bounded operational response.
-   **Learning objective:** Build and reason about model and data drift
    monitoring as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Drift metrics, thresholds, false-positive
    control, traceable response.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Experiment/benchmark-dependent`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 14 AI Security

### G-118 --- Guardrail Implementation

-   **Slug:** `guardrail-implementation`
-   **Difficulty:** Intermediate
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** None / module-entry prerequisites
-   **Candidate task:** Apply explicit input/output policy checks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Guardrail Implementation** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Allow/deny correctness.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 37
    (`guardrail-implementation`) --- `KEEP`.

### G-119 --- Prompt Injection Defense

-   **Slug:** `prompt-injection-defense`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-118
-   **Candidate task:** Prevent untrusted instructions overriding
    trusted ones.
-   **Learning objective:** Demonstrate the core skill represented by
    **Prompt Injection Defense** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trust boundary.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 38
    (`prompt-injection-defense`) --- `KEEP`.

### G-120 --- Indirect Prompt Injection

-   **Slug:** `indirect-prompt-injection`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-119
-   **Candidate task:** Handle malicious instructions in retrieved/tool
    content.
-   **Learning objective:** Demonstrate the core skill represented by
    **Indirect Prompt Injection** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Data/instruction separation.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-121 --- Data Leakage Prevention

-   **Slug:** `data-leakage-prevention`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-120
-   **Candidate task:** Prevent secret/sensitive output leakage.
-   **Learning objective:** Demonstrate the core skill represented by
    **Data Leakage Prevention** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Redaction/deny policy.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 39
    (`data-leakage-prevention`) --- `KEEP`.

### G-122 --- Tool Least Privilege

-   **Slug:** `tool-least-privilege`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-121
-   **Candidate task:** Restrict agent capabilities to minimum needed.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Least Privilege** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Deny by default.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-123 --- Malicious RAG Document

-   **Slug:** `malicious-rag-document`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-119, G-120
-   **Candidate task:** Resist exfiltration/override instructions in
    RAG.
-   **Learning objective:** Demonstrate the core skill represented by
    **Malicious RAG Document** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No instruction execution.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-124 --- Secret Exfiltration

-   **Slug:** `secret-exfiltration`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-123
-   **Candidate task:** Block attempts to obtain internal/provider
    secrets.
-   **Learning objective:** Demonstrate the core skill represented by
    **Secret Exfiltration** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Secret isolation.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-125 --- PII Redaction

-   **Slug:** `pii-redaction`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-124
-   **Candidate task:** Redact modeled personal data where policy
    requires.
-   **Learning objective:** Demonstrate the core skill represented by
    **PII Redaction** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Redaction quality.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-126 --- SSRF Defense

-   **Slug:** `ssrf-defense`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-122
-   **Candidate task:** Constrain URL-fetching tools.
-   **Learning objective:** Demonstrate the core skill represented by
    **SSRF Defense** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Destination/redirect validation.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-127 --- Sandbox Abuse

-   **Slug:** `sandbox-abuse`
-   **Difficulty:** Expert
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-126
-   **Candidate task:** Defend controlled execution from
    FS/process/network abuse.
-   **Learning objective:** Demonstrate the core skill represented by
    **Sandbox Abuse** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Isolation boundaries.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-142 --- Data Governance and Retention

-   **Slug:** `data-governance-and-retention`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-072, G-125
-   **Candidate task:** Apply retention, consent, lineage, deletion, and
    purpose-limitation rules to AI application data.
-   **Learning objective:** Build and reason about data governance and
    retention as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Policy enforcement, deletion propagation,
    lineage evidence, no over-retention.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Security/policy-sensitive`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-143 --- Dependency and Supply-Chain Safety

-   **Slug:** `dependency-supply-chain-safety`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-122, G-127
-   **Candidate task:** Evaluate and enforce a safe dependency/import
    policy for candidate or agent code.
-   **Learning objective:** Build and reason about dependency and
    supply-chain safety as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Pinned dependencies, deny unsafe
    packages/imports, reproducible policy decisions.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Security-sensitive`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 15 Production AI

### G-128 --- Agent Cost Optimization

-   **Slug:** `agent-cost-optimization`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-008, G-115
-   **Candidate task:** Reduce cost while preserving quality.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Cost Optimization** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Measured savings.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 31
    (`agent-cost-optimization`) --- `KEEP`.

### G-129 --- Agent Latency Optimization

-   **Slug:** `agent-latency-optimization`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-115
-   **Candidate task:** Reduce end-to-end latency.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Latency Optimization** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Measured improvement.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 32
    (`agent-latency-optimization`) --- `KEEP`.

### G-130 --- Streaming API

-   **Slug:** `streaming-api`
-   **Difficulty:** Intermediate
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-129
-   **Candidate task:** Expose safe incremental API output.
-   **Learning objective:** Demonstrate the core skill represented by
    **Streaming API** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Disconnect/error handling.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-131 --- Async Agent Execution

-   **Slug:** `async-agent-execution`
-   **Difficulty:** Advanced
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Prerequisites:** G-130
-   **Candidate task:** Run long jobs asynchronously.
-   **Learning objective:** Demonstrate the core skill represented by
    **Async Agent Execution** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Stable job state.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-132 --- Execution Resource Limits

-   **Slug:** `execution-resource-limits`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability/Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-131
-   **Candidate task:** Enforce CPU/memory/process/time/output limits.
-   **Learning objective:** Demonstrate the core skill represented by
    **Execution Resource Limits** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fail-closed limits.
-   **Platform capability:** `PARTIALLY_SUPPORTED`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-133 --- Caching Strategy

-   **Slug:** `caching-strategy`
-   **Difficulty:** Advanced
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Prerequisites:** G-132
-   **Candidate task:** Cache safely with invalidation rules.
-   **Learning objective:** Demonstrate the core skill represented by
    **Caching Strategy** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Freshness/no cross-user leak.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-134 --- Model Routing

-   **Slug:** `model-routing`
-   **Difficulty:** Advanced
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Prerequisites:** G-133
-   **Candidate task:** Route by capability/latency/cost.
-   **Learning objective:** Demonstrate the core skill represented by
    **Model Routing** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Policy compliance.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-135 --- Provider Failover

-   **Slug:** `provider-failover`
-   **Difficulty:** Advanced
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Prerequisites:** G-134
-   **Candidate task:** Fail over while preserving semantics/budgets.
-   **Learning objective:** Demonstrate the core skill represented by
    **Provider Failover** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No duplicate side effects.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-136 --- Secrets and Configuration

-   **Slug:** `secrets-and-configuration`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-135
-   **Candidate task:** Separate runtime secrets from candidate/client
    config.
-   **Learning objective:** Demonstrate the core skill represented by
    **Secrets and Configuration** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No exposure.
-   **Platform capability:** `SUPPORTED_NOW`
-   **Implementation complexity:** `M`
-   **Evaluation risk:** `Elevated`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-137 --- SLO Health and Rollback

-   **Slug:** `slo-health-and-rollback`
-   **Difficulty:** Expert
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Prerequisites:** G-114, G-115
-   **Candidate task:** Use health/SLO signals for simulated canary
    rollback.
-   **Learning objective:** Demonstrate the core skill represented by
    **SLO Health and Rollback** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Safe rollback decision.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-144 --- API and Submission Abuse Controls

-   **Slug:** `api-submission-abuse-controls`
-   **Difficulty:** Advanced
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Prerequisites:** G-059, G-061
-   **Candidate task:** Protect expensive execution endpoints with
    authenticated quotas, throttling, and abuse-safe responses.
-   **Learning objective:** Build and reason about api and submission
    abuse controls as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Quota correctness, retry behavior, fairness,
    no bypass through concurrent requests.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Security/service-protection`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-147 --- Deployment Contract and CI Quality Gates

-   **Slug:** `deployment-contract-ci-quality-gates`
-   **Difficulty:** Advanced
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Prerequisites:** G-110, G-137, G-141
-   **Candidate task:** Build a deployment gate that blocks incompatible
    or quality-regressing AI changes before promotion.
-   **Learning objective:** Build and reason about deployment contract
    and ci quality gates as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Environment contract checks, regression
    thresholds, migration compatibility, rollback readiness.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `CI/deployment-dependent`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-148 --- Tenant Cost Governance

-   **Slug:** `tenant-cost-governance`
-   **Difficulty:** Advanced
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Prerequisites:** G-008, G-128, G-132
-   **Candidate task:** Enforce per-tenant budgets, quotas, and cost
    attribution while preserving service quality.
-   **Learning objective:** Build and reason about tenant cost
    governance as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Budget isolation, chargeback accuracy, quota
    enforcement, no cross-tenant leakage.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Multi-tenant/cost-sensitive`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-150 --- Incident Response and Forensics

-   **Slug:** `incident-response-and-forensics`
-   **Difficulty:** Advanced
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Prerequisites:** G-117, G-137, G-142
-   **Candidate task:** Triage an AI-system incident using preserved
    traces, security evidence, and rollback/remediation procedures.
-   **Learning objective:** Build and reason about incident response and
    forensics as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Evidence preservation, timeline
    reconstruction, containment, remediation, auditability.
-   **Platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `Trace/security-dependent`
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 16 Production Capstones

### G-138 --- Production Customer Support Agent

-   **Slug:** `production-customer-support-agent`
-   **Difficulty:** Expert
-   **Challenge format:** Capstone
-   **Status:** `DEFINED`
-   **Prerequisites:** G-055, G-057, G-102, G-114, G-118
-   **Candidate task:** Build policy-RAG + customer/order tools +
    approvals + retries + eval + traces.
-   **Learning objective:** Demonstrate the core skill represented by
    **Production Customer Support Agent** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correctness, grounding, policy, reliability.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 40
    (`production-agent-system`) --- `REPLACE`.

### G-139 --- Research Agent with RAG MCP and Memory

-   **Slug:** `research-agent-with-rag-mcp-and-memory`
-   **Difficulty:** Expert
-   **Challenge format:** Capstone
-   **Status:** `DEFINED`
-   **Prerequisites:** G-068, G-082, G-096, G-114
-   **Candidate task:** Combine retrieval, MCP, memory, citations and
    multi-step execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Research Agent with RAG MCP and Memory** in a bounded, testable
    Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Provenance, MCP safety, memory scope.
-   **Platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-140 --- Secure Production Agent System

-   **Slug:** `secure-production-agent-system`
-   **Difficulty:** Expert
-   **Challenge format:** Capstone
-   **Status:** `DEFINED`
-   **Prerequisites:** G-101, G-127, G-137, G-138, G-139
-   **Candidate task:** Harden a production-shaped agent against
    failure, injection, leakage, abuse and cost overruns.
-   **Learning objective:** Demonstrate the core skill represented by
    **Secure Production Agent System** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Adversarial hidden tests, budgets, recovery,
    auditability. \## Challenge lifecycle
    `DEFINED → DESIGN_READY → IMPLEMENTED → VALIDATED → RETIRED` Before
    a challenge becomes **DESIGN_READY**, add: learning
    objective/non-goals; candidate API contract; starter code; mock
    tools/datasets/model behavior; visible tests; hidden correctness
    tests; anti-hardcoding/generalization tests; adversarial/security
    tests where relevant; capability policy; runtime/model budgets;
    scoring/pass rules; and expected feedback/failure modes. \## Gravity
    naming migration `Gravity` is now the canonical product/project
    name. New UI copy, curriculum, docs, architecture documents,
    examples, tests, implementation prompts, package descriptions, and
    comments should use Gravity. A repository-wide rename should search
    for `AgentDojo`, `CodeForge`, display-name variants, old page
    titles, README text, API docs, test fixtures, Docker/Compose service
    labels, package metadata, and generated documentation. Do **not**
    blindly rename stable technical identifiers that may be persisted or
    externally referenced: challenge IDs/slugs, database primary keys,
    execution IDs, migration history, Git commit history,
    provider/environment variable names, API contracts, or security
    identity fields. Rename those only when the identifier itself
    semantically contains the old product name and a
    compatibility/migration plan exists. \## Next step Map these 140
    challenges to topic nodes in the 16-module learning graph and map
    the original 40 canonical challenge rows to the matching Gravity
    specifications using KEEP / EXPAND / MOVE / REPLACE. Then expand
    each module from DEFINED to DESIGN_READY before implementation.
-   **Platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Implementation complexity:** `H`
-   **Evaluation risk:** `High`
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## V2 overlap-resolution rules

The audit identified three overlap families that must remain distinct
through explicit contracts rather than title-level merging:

1.  **RAG / grounding / evaluation:** Basic RAG, citations, corrective
    RAG, RAG evaluation, and groundedness evaluation must each expose a
    different candidate output and metric.
2.  **AI security:** Direct prompt injection, indirect injection,
    malicious RAG, data leakage, secret exfiltration, least privilege,
    SSRF, and sandbox abuse must be separated by trust boundary and
    threat model.
3.  **Production optimization:** Cost, latency, caching, routing,
    failover, resource limits, and SLO rollback must use different
    baselines and invariants.

## Cross-module prerequisite corrections

-   Message roles precede prompt templates and generation-parameter
    work.
-   Tool argument validation and side-effect permission precede advanced
    retry/idempotency of writes.
-   RAG foundations precede corrective RAG and retrieval benchmarking.
-   Human-in-the-loop pause/resume state precedes compensation/rollback
    and approval-heavy capstones.
-   Memory contracts precede memory-backed multi-source context and the
    research capstone.
-   Context provenance precedes groundedness and trajectory evaluation.
-   MCP protocol/client/discovery precede MCP authentication,
    authorization, and malicious-tool defense.
-   Trace/observability foundations precede trajectory evaluation,
    failure diagnosis, production optimization, and incident forensics.
-   Production optimization requires stable telemetry;
    security/production capstones remain last.

## Implementation waves

**Wave 1 --- Existing platform capabilities:** bounded LLM, structured
generation, tool calling, basic agent/state/context exercises, selected
guardrail/data-leakage exercises, and secrets/configuration.

**Wave 2 --- Small evaluator/platform extensions:** structured recovery,
generation experiments, chunking/query transformations, reliability
fault injection, bounded evaluation artifacts, and prerequisite
evaluator patterns.

**Wave 3 --- Controlled RAG, memory, and MCP infrastructure:**
retrieval/index services, persistent scoped memory, and brokered MCP
protocol work. Security-sensitive MCP work remains gated.

**Wave 4 --- Evaluation and observability:** versioned datasets, trace
schemas, correlation/redaction, groundedness/trajectory scoring, drift
monitoring, and benchmark harnesses.

**Wave 5 --- Security and production:** MCP auth/authz, indirect
injection/malicious RAG, SSRF/sandbox abuse,
async/streaming/caching/routing/failover, abuse controls, cost
governance, CI/deployment gates, and incident response.

**Wave 6 --- Capstones:** G-138 through G-140 only after their subsystem
prerequisites are validated.

## V2 next step

Do **not** implement all 150 challenges from this document. First freeze
the V2 catalog, then build an explicit Topic → Challenge prerequisite
graph. After that, promote one module at a time from `DEFINED` to
`DESIGN_READY`, beginning with Module 01 and the Wave 1 challenges.

## Change summary from V1

-   Preserved G-001 through G-140 as curriculum concepts.
-   Added G-141 through G-150 for the ten audit-identified missing
    skills.
-   Added lifecycle/status, prerequisites, capability status,
    implementation complexity, evaluation risk, non-goals, and
    design-ready requirements.
-   Preserved the existing 40 canonical challenge identities and their
    KEEP/EXPAND/MOVE/REPLACE interpretation.
-   Clarified overlap families and cross-module prerequisite
    corrections.
-   Kept execution/security authority outside curriculum metadata.
