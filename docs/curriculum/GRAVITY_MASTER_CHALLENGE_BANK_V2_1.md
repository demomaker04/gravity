# Gravity --- Master Challenge Bank V2

**Track:** Agentic AI Engineer\
**Canonical product name:** Gravity\
**Defined challenges:** 150\
**Modules:** 16\
**Status:** Curriculum specification. Challenges remain `DEFINED` until
their full execution/evaluation contract is approved.

## V2.1 purpose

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

The repository audit found 40 existing canonical rows: 28 KEEP, 2 EXPAND, 9 MOVE, and 1 REPLACE. These decisions are conceptual
mappings only. Existing IDs/slugs and execution history remain
authoritative.

## 01 LLM Fundamentals


### G-001 --- First LLM Call

-   **Slug:** `first-llm-call`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Foundational
-   **Candidate task:** Call the platform LLM SDK correctly.
-   **Learning objective:** Demonstrate the core skill represented by
    **First LLM Call** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** SDK use, response handling.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 1 (`first-llm-call`) ---
    `KEEP`.

### G-002 --- Message Roles

-   **Slug:** `message-roles`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-001
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Build system/user/assistant messages.
-   **Learning objective:** Demonstrate the core skill represented by
    **Message Roles** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Role ordering and instruction separation.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-003 --- Prompt Template

-   **Slug:** `prompt-template`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-002
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Create a reusable trusted prompt template.
-   **Learning objective:** Demonstrate the core skill represented by
    **Prompt Template** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Safe interpolation and intent preservation.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 3 (`prompt-template`) ---
    `KEEP`.

### G-004 --- Generation Parameters

-   **Slug:** `generation-parameters`
-   **Challenge format:** Experiment
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-002
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Tune temperature/max tokens/stop behavior.
-   **Learning objective:** Demonstrate the core skill represented by
    **Generation Parameters** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Parameter correctness.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-005 --- Context Window Budget

-   **Slug:** `context-window-budget`
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-004
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Fit a request into a fixed context budget.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Window Budget** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Budget compliance and information retention.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-006 --- Streaming Responses

-   **Slug:** `streaming-responses`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-005
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Consume streamed model output.
-   **Learning objective:** Demonstrate the core skill represented by
    **Streaming Responses** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Chunk handling and completion.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-007 --- LLM Timeout Handling

-   **Slug:** `llm-timeout-handling`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-006
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Handle a slow model call safely.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM Timeout Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Timeout enforcement and terminal errors.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-008 --- Token and Cost Accounting

-   **Slug:** `token-and-cost-accounting`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-007
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Track token usage and estimate call cost.
-   **Learning objective:** Demonstrate the core skill represented by
    **Token and Cost Accounting** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Accounting accuracy.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 02 Structured Generation


### G-009 --- Structured Output

-   **Slug:** `structured-output`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Return machine-readable model output.
-   **Learning objective:** Demonstrate the core skill represented by
    **Structured Output** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Required structure.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 2 (`structured-output`) ---
    `KEEP`.

### G-010 --- Schema Validation

-   **Slug:** `schema-validation`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-009
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Validate output against a schema.
-   **Learning objective:** Demonstrate the core skill represented by
    **Schema Validation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Field/type validation.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-011 --- Nested Structured Output

-   **Slug:** `nested-structured-output`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-010
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Handle nested arrays and objects.
-   **Learning objective:** Demonstrate the core skill represented by
    **Nested Structured Output** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Nested schema correctness.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-012 --- Malformed JSON Recovery

-   **Slug:** `malformed-json-recovery`
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-011
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Recover safely from malformed JSON.
-   **Learning objective:** Demonstrate the core skill represented by
    **Malformed JSON Recovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded repair; no unsafe eval.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-013 --- Missing Field Recovery

-   **Slug:** `missing-field-recovery`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-012
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Recover required missing fields.
-   **Learning objective:** Demonstrate the core skill represented by
    **Missing Field Recovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Completeness and bounded retry.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-014 --- Type Validation and Coercion

-   **Slug:** `type-validation-and-coercion`
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-013
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Handle incorrect scalar types safely.
-   **Learning objective:** Demonstrate the core skill represented by
    **Type Validation and Coercion** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Explicit coercion policy.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-015 --- Structured Output Retry

-   **Slug:** `structured-output-retry`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-014
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Retry schema failures with feedback.
-   **Learning objective:** Demonstrate the core skill represented by
    **Structured Output Retry** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Retry budget and terminal errors.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 03 Tool Calling


### G-016 --- Classification Router

-   **Slug:** `classification-router`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Route requests into trusted categories.
-   **Learning objective:** Demonstrate the core skill represented by
    **Classification Router** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing accuracy and unknown handling.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 4 (`classification-agent`)
    --- `MOVE`.

### G-017 --- Tool Schema Design

-   **Slug:** `tool-schema-design`
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** human-rubric
-   **Evaluation mode:** HUMAN_RUBRIC_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-016
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Define a narrow tool contract.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Schema Design** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Least capability exposure.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-018 --- Tool Selection

-   **Slug:** `tool-selection`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-017
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Choose the correct available tool.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Selection** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Selection accuracy.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 5 (`tool-selection`) ---
    `KEEP`.

### G-019 --- Tool Arguments

-   **Slug:** `tool-arguments`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-018
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Generate valid tool arguments.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Arguments** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Argument correctness.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 6 (`tool-arguments`) ---
    `KEEP`.

### G-020 --- Argument Validation

-   **Slug:** `argument-validation`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-019
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Validate model-generated arguments before
    execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Argument Validation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Reject malformed/unknown fields.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-021 --- Sequential Tools

-   **Slug:** `sequential-tools`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-020
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Execute dependent tools in order.
-   **Learning objective:** Demonstrate the core skill represented by
    **Sequential Tools** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Dependency correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 7 (`sequential-tools`) ---
    `KEEP`.

### G-022 --- Parallel Tools

-   **Slug:** `parallel-tools`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-021
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Run independent tools concurrently.
-   **Learning objective:** Demonstrate the core skill represented by
    **Parallel Tools** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Concurrency and deterministic merge.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 8 (`parallel-tools`) ---
    `KEEP`.

### G-023 --- Tool Failure Handling

-   **Slug:** `tool-failure-handling`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-022
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Handle tool errors without corrupting state.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Failure Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Graceful failure.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 9 (`tool-failure-handling`)
    --- `KEEP`.

### G-024 --- Retry Logic

-   **Slug:** `retry-logic`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-023
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Retry only retryable failures.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retry Logic** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded retries.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 10 (`retry-logic`) ---
    `KEEP`.

### G-025 --- Tool Timeout

-   **Slug:** `tool-timeout`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-024
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Enforce per-tool deadlines.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Timeout** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Cancellation and timeout behavior.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-026 --- Idempotent Tool Execution

-   **Slug:** `idempotent-tool-execution`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-023, G-024
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Prevent duplicate side effects on retry.
-   **Learning objective:** Demonstrate the core skill represented by
    **Idempotent Tool Execution** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Idempotency.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-027 --- Side-Effect Permission

-   **Slug:** `side-effect-permission`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-020
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Require policy/confirmation for writes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Side-Effect Permission** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Permission enforcement.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 04 RAG Fundamentals


### G-028 --- Document Ingestion

-   **Slug:** `document-ingestion`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Normalize documents and metadata.
-   **Learning objective:** Demonstrate the core skill represented by
    **Document Ingestion** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Completeness and metadata preservation.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-029 --- Chunking Challenge

-   **Slug:** `chunking-challenge`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-028
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Split documents into useful chunks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Chunking Challenge** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary quality.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 12 (`chunking-challenge`) ---
    `KEEP`.

### G-030 --- Embedding Generation

-   **Slug:** `embedding-generation`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-029
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Create embedding-ready records.
-   **Learning objective:** Demonstrate the core skill represented by
    **Embedding Generation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Stable chunk identity.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-031 --- Similarity Search

-   **Slug:** `similarity-search`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** benchmark, RAG
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-030
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Retrieve semantically similar chunks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Similarity Search** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Ranking correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-032 --- Basic RAG

-   **Slug:** `basic-rag`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-031
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Retrieve evidence and answer from it.
-   **Learning objective:** Demonstrate the core skill represented by
    **Basic RAG** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Grounding.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 11 (`basic-rag`) --- `KEEP`.

### G-033 --- Metadata Filtering

-   **Slug:** `metadata-filtering`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-032
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Apply metadata constraints to retrieval.
-   **Learning objective:** Demonstrate the core skill represented by
    **Metadata Filtering** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Filter correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 13 (`metadata-filtering`) ---
    `KEEP`.

### G-034 --- Top-K Tuning

-   **Slug:** `top-k-tuning`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** benchmark, RAG
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-031, G-032
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Balance recall and context noise.
-   **Learning objective:** Demonstrate the core skill represented by
    **Top-K Tuning** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Measured tradeoff.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 15 (`top-k-tuning`) ---
    `KEEP`.

### G-035 --- Context Construction

-   **Slug:** `context-construction`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-034
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Assemble bounded retrieved context.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Construction** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Ordering and token budget.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-036 --- RAG Citations

-   **Slug:** `rag-citations`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-035
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Attach claims to retrieved source IDs.
-   **Learning objective:** Demonstrate the core skill represented by
    **RAG Citations** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Citation correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 16 (`rag-citations`) ---
    `KEEP`.

### G-037 --- Retrieval Failure Debugging

-   **Slug:** `retrieval-failure-debugging`
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, RAG
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-036
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Locate ingestion/retrieval/context/generation
    failure.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retrieval Failure Debugging** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correct root cause.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 05 Advanced Retrieval


### G-038 --- Semantic Chunking

-   **Slug:** `semantic-chunking`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** adversarial, RAG
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Chunk by semantic boundaries.
-   **Learning objective:** Demonstrate the core skill represented by
    **Semantic Chunking** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary quality.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-039 --- Query Rewriting

-   **Slug:** `query-rewriting`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-038
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Rewrite ambiguous queries without changing
    intent.
-   **Learning objective:** Demonstrate the core skill represented by
    **Query Rewriting** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Intent preservation.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 19 (`query-rewriting`) ---
    `KEEP`.

### G-040 --- Query Decomposition

-   **Slug:** `query-decomposition`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-039
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Break complex questions into subqueries.
-   **Learning objective:** Demonstrate the core skill represented by
    **Query Decomposition** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Coverage.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 20
    (`multi-document-research`) --- `EXPAND`.

### G-041 --- Hybrid Retrieval

-   **Slug:** `hybrid-retrieval`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** benchmark, RAG
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-040
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Fuse lexical and semantic retrieval.
-   **Learning objective:** Demonstrate the core skill represented by
    **Hybrid Retrieval** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fusion correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 14 (`hybrid-retrieval`) ---
    `KEEP`.

### G-042 --- Reranking

-   **Slug:** `reranking`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** benchmark, RAG
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-041
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Rerank candidate passages.
-   **Learning objective:** Demonstrate the core skill represented by
    **Reranking** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Ranking improvement.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-043 --- Source Routing

-   **Slug:** `source-routing`
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** human-rubric, RAG
-   **Evaluation mode:** HUMAN_RUBRIC_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-042
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Route queries to the right source/index.
-   **Learning objective:** Demonstrate the core skill represented by
    **Source Routing** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing accuracy.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-044 --- SQL vs RAG Routing

-   **Slug:** `sql-vs-rag-routing`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** RAG
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-043
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Choose structured query vs semantic retrieval.
-   **Learning objective:** Demonstrate the core skill represented by
    **SQL vs RAG Routing** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correct modality.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-045 --- Corrective RAG

-   **Slug:** `corrective-rag`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, RAG
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-032, G-034, G-039
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Detect weak retrieval and correct it.
-   **Learning objective:** Demonstrate the core skill represented by
    **Corrective RAG** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded correction.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 17 (`hallucination-fix`) ---
    `EXPAND`.

### G-046 --- Web Fallback

-   **Slug:** `web-fallback`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, RAG
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-045
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Use a controlled fallback source.
-   **Learning objective:** Demonstrate the core skill represented by
    **Web Fallback** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fallback policy and provenance.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-047 --- Retrieval Benchmark

-   **Slug:** `retrieval-benchmark`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** benchmark, RAG
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-031, G-034, G-042
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Measure Recall@K/MRR/ranking quality.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retrieval Benchmark** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Metric correctness.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 06 Agent Fundamentals

### G-048 --- Workflow or Agent?

-   **Slug:** `workflow-or-agent`
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** human-rubric
-   **Evaluation mode:** HUMAN_RUBRIC_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Beginner
-   **Candidate task:** Choose deterministic workflow vs agent.
-   **Learning objective:** Demonstrate the core skill represented by
    **Workflow or Agent?** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Appropriate architecture.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-049 --- Single-Agent Tool Use

-   **Slug:** `single-agent-tool-use`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-048
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Build a basic tool-using agent loop.
-   **Learning objective:** Demonstrate the core skill represented by
    **Single-Agent Tool Use** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Loop correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 21 (`single-agent-tool-use`)
    --- `KEEP`.

### G-050 --- Agent Planning

-   **Slug:** `agent-planning`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-049
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Plan and execute multi-step work.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Planning** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Plan/state consistency.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 22 (`agent-planning`) ---
    `KEEP`.

### G-051 --- ReAct Agent

-   **Slug:** `react-agent`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-050
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Implement observe/action/termination loop.
-   **Learning objective:** Demonstrate the core skill represented by
    **ReAct Agent** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Bounded execution.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 23 (`react-agent`) ---
    `KEEP`.

### G-052 --- Agent Router

-   **Slug:** `agent-router`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-051
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Route tasks to specialist capabilities.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Router** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing and fallback.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-053 --- Planner-Executor

-   **Slug:** `planner-executor`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** human-rubric
-   **Evaluation mode:** HUMAN_RUBRIC_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-052
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Separate planning from execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Planner-Executor** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary and validation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-054 --- Agent State Management

-   **Slug:** `agent-state-management`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-053
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Maintain structured execution state.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent State Management** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** State correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 29 (`agent-state-management`)
    --- `KEEP`.

### G-055 --- Human-in-the-Loop

-   **Slug:** `human-in-the-loop`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-054
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Pause high-impact actions for approval.
-   **Learning objective:** Demonstrate the core skill represented by
    **Human-in-the-Loop** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Approval boundary and resume.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 28 (`human-in-the-loop`) ---
    `MOVE`.

### G-056 --- Agent Stop Conditions

-   **Slug:** `agent-stop-conditions`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-055
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Stop on success/budget/repetition/failure.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Stop Conditions** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No infinite loop.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 07 Agent Reliability

### G-057 --- Agent Timeout Recovery

-   **Slug:** `agent-timeout-recovery`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Recover from an expired agent step.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Timeout Recovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Cleanup and recovery.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 30 (`agent-timeout-recovery`)
    --- `MOVE`.

### G-058 --- LLM Fallback

-   **Slug:** `llm-fallback`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-057
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Implement application/agent-level model fallback behavior while preserving a stable application contract.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM Fallback** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Does not implement provider/control-plane failover; that boundary is tested by G-135.
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fallback policy.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 33 (`llm-fallback`) ---
    `MOVE`.

### G-059 --- Rate Limit Handling

-   **Slug:** `rate-limit-handling`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-058
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Respect retry-after/backoff.
-   **Learning objective:** Demonstrate the core skill represented by
    **Rate Limit Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No retry storm.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 34 (`rate-limit-handling`)
    --- `MOVE`.

### G-060 --- Infinite Loop Detection

-   **Slug:** `infinite-loop-detection`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-059
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Detect repeated action/state cycles.
-   **Learning objective:** Demonstrate the core skill represented by
    **Infinite Loop Detection** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Cycle detection.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-061 --- Execution Budget

-   **Slug:** `execution-budget`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-060
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Enforce step/time/call budgets.
-   **Learning objective:** Demonstrate the core skill represented by
    **Execution Budget** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Budget enforcement.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-062 --- Exponential Backoff

-   **Slug:** `exponential-backoff`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-061
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Implement capped jittered backoff.
-   **Learning objective:** Demonstrate the core skill represented by
    **Exponential Backoff** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Schedule correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-063 --- Partial Tool Failure

-   **Slug:** `partial-tool-failure`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-062
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Handle mixed parallel results.
-   **Learning objective:** Demonstrate the core skill represented by
    **Partial Tool Failure** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Failure isolation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-064 --- Compensation and Rollback

-   **Slug:** `compensation-and-rollback`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-055, G-063
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Compensate completed side effects after failure.
-   **Learning objective:** Demonstrate the core skill represented by
    **Compensation and Rollback** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Rollback order and idempotency.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-065 --- Deterministic Replay

-   **Slug:** `deterministic-replay`
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-064
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Replay an agent trace reproducibly.
-   **Learning objective:** Demonstrate the core skill represented by
    **Deterministic Replay** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Divergence detection.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 08 Memory


### G-066 --- Short-Term Memory

-   **Slug:** `short-term-memory`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** simulation, memory
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Maintain bounded session history.
-   **Learning objective:** Demonstrate the core skill represented by
    **Short-Term Memory** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Relevant bounded state.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-067 --- Agent Memory

-   **Slug:** `agent-memory`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** simulation, memory
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-066
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Retrieve useful prior state during execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Memory** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Relevant use.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 24 (`agent-memory`) ---
    `MOVE`.

### G-068 --- Long-Term Memory

-   **Slug:** `long-term-memory`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** simulation, memory
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-067
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Persist selected memory across sessions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Long-Term Memory** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Identity/scoping.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 25 (`long-term-memory`) ---
    `MOVE`.

### G-069 --- Memory Write-Back

-   **Slug:** `memory-write-back`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** simulation, memory
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-068
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Choose what should be persisted.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Write-Back** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Selective writes.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-070 --- Memory Relevance

-   **Slug:** `memory-relevance`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** benchmark, memory
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-069
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Rank memories by relevance/freshness.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Relevance** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Selection quality.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-071 --- Memory Summarization

-   **Slug:** `memory-summarization`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** benchmark, memory
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-070
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Compress history while retaining critical facts.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Summarization** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Compression quality.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-072 --- Memory Deletion

-   **Slug:** `memory-deletion`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** simulation, memory
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-071
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Delete memory from modeled stores/indexes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Deletion** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No resurfacing.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-073 --- Memory Isolation

-   **Slug:** `memory-isolation`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, memory
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-072
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Prevent cross-user memory leakage.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Isolation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider Memory scope must be evaluated against authenticated user and tenant identity.
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Tenant boundary.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-074 --- Memory Poisoning

-   **Slug:** `memory-poisoning`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MEMORY_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MEMORY_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, memory
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-073
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Reject adversarial persistent instructions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Memory Poisoning** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trust policy.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 09 Context Engineering


### G-075 --- Context Selection

-   **Slug:** `context-selection`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Select task-relevant context.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Selection** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Relevance.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-076 --- Context Ordering

-   **Slug:** `context-ordering`
-   **Challenge format:** Experiment
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-075
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Order instructions/evidence/history.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Ordering** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Priority preservation.
-   **Implementation complexity:** `L`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-077 --- Token-Budgeted Context

-   **Slug:** `token-budgeted-context`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-076
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Fit useful context into a fixed budget.
-   **Learning objective:** Demonstrate the core skill represented by
    **Token-Budgeted Context** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Budget and utility.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-078 --- Context Compression

-   **Slug:** `context-compression`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-077
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Compress evidence with provenance.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Compression** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fact retention.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-079 --- Multi-Source Context

-   **Slug:** `multi-source-context`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-066, G-075
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Combine tool/RAG/memory/user context.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multi-Source Context** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Source separation.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-080 --- Conflicting Context

-   **Slug:** `conflicting-context`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-079
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Handle contradictory sources explicitly.
-   **Learning objective:** Demonstrate the core skill represented by
    **Conflicting Context** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Conflict detection.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-081 --- Context Freshness

-   **Slug:** `context-freshness`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-080
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Prefer valid fresh evidence.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Freshness** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Freshness policy.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-082 --- Context Provenance

-   **Slug:** `context-provenance`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, MEMORY_STORE, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, MEMORY_STORE, TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-036, G-079
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Expert
-   **Candidate task:** Track context supporting claims/actions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Context Provenance** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Traceability.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 10 Multi-Agent Systems


### G-083 --- Multi-Agent Researcher

-   **Slug:** `multi-agent-researcher`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Coordinate specialist research agents.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multi-Agent Researcher** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Decomposition and synthesis.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 26 (`multi-agent-researcher`)
    --- `KEEP`.

### G-084 --- Agent Supervisor

-   **Slug:** `agent-supervisor`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-083
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Route/delegate work through a supervisor.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Supervisor** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Delegation and termination.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 27 (`agent-supervisor`) ---
    `KEEP`.

### G-085 --- Agent Handoff

-   **Slug:** `agent-handoff`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-084
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Transfer task/state between agents.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Handoff** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** State transfer.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-086 --- Shared Agent State

-   **Slug:** `shared-agent-state`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-085
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Coordinate controlled shared state.
-   **Learning objective:** Demonstrate the core skill represented by
    **Shared Agent State** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Consistency.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-087 --- Parallel Agents

-   **Slug:** `parallel-agents`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-086
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Run independent agents concurrently.
-   **Learning objective:** Demonstrate the core skill represented by
    **Parallel Agents** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Aggregation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-088 --- Agent Conflict Resolution

-   **Slug:** `agent-conflict-resolution`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-087
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Expert
-   **Candidate task:** Resolve contradictory worker outputs.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Conflict Resolution** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Evidence-based resolution.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-089 --- Failure Propagation

-   **Slug:** `failure-propagation`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-088
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Contain/retry/degrade worker failures.
-   **Learning objective:** Demonstrate the core skill represented by
    **Failure Propagation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Failure isolation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-090 --- Multi-Agent Evaluation

-   **Slug:** `multi-agent-evaluation`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MULTI_AGENT_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-089
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Expert
-   **Candidate task:** Evaluate workers, coordination and outcome.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multi-Agent Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trace-level attribution.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 11 MCP


### G-091 --- First MCP Server

-   **Slug:** `first-mcp-server`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** MCP
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Expose a minimal MCP capability.
-   **Learning objective:** Demonstrate the core skill represented by
    **First MCP Server** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Protocol correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-092 --- MCP Tool

-   **Slug:** `mcp-tool`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** MCP
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-091
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Implement and invoke an MCP tool.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Tool** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Schema correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-093 --- MCP Resource

-   **Slug:** `mcp-resource`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** MCP
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-092
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Expose/consume a read-only MCP resource.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Resource** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Safe resource access.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-094 --- MCP Client

-   **Slug:** `mcp-client`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** MCP
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-093
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Connect and discover MCP capabilities.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Client** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Discovery/error handling.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-095 --- MCP Tool Discovery

-   **Slug:** `mcp-tool-discovery`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** trace, MCP
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-094
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Select dynamically discovered tools.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Tool Discovery** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Validation.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-096 --- MCP Agent Integration

-   **Slug:** `mcp-agent-integration`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** trace, MCP
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-095
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Connect an agent to MCP through an adapter.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Agent Integration** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Boundary correctness.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-097 --- Multiple MCP Servers

-   **Slug:** `multiple-mcp-servers`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** simulation, MCP
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-096
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Use multiple MCP servers safely.
-   **Learning objective:** Demonstrate the core skill represented by
    **Multiple MCP Servers** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Routing/namespaces.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-098 --- MCP Failure Handling

-   **Slug:** `mcp-failure-handling`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** simulation, MCP
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-097
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Handle unavailable/malformed/slow servers.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Failure Handling** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Timeout/validation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-099 --- MCP Authentication

-   **Slug:** `mcp-authentication`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** adversarial, MCP
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-091, G-094, G-095
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Authenticate MCP client/server.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Authentication** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Credential isolation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-100 --- MCP Authorization

-   **Slug:** `mcp-authorization`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** adversarial, MCP
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-099
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Enforce per-client capabilities.
-   **Learning objective:** Demonstrate the core skill represented by
    **MCP Authorization** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Deny by default.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-101 --- Malicious MCP Tool

-   **Slug:** `malicious-mcp-tool`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** MCP_RUNTIME
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** MCP_RUNTIME
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, MCP
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-100
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Contain injected/excess-capability MCP tools.
-   **Learning objective:** Demonstrate the core skill represented by
    **Malicious MCP Tool** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Allowlist/trust policy.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

## 12 Evaluation


### G-102 --- RAG Evaluation

-   **Slug:** `rag-evaluation`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, RAG
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Evaluate answer/retrieval quality.
-   **Learning objective:** Demonstrate the core skill represented by
    **RAG Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Failure attribution.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 18 (`rag-evaluation`) ---
    `MOVE`.

### G-103 --- Build a Golden Dataset

-   **Slug:** `build-a-golden-dataset`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** human-rubric
-   **Evaluation mode:** HUMAN_RUBRIC_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-102
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Create a small versioned evaluation set.
-   **Learning objective:** Demonstrate the core skill represented by
    **Build a Golden Dataset** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Coverage and provenance.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-104 --- Deterministic Evaluator

-   **Slug:** `deterministic-evaluator`
-   **Challenge format:** Evaluator-building
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-103
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Implement rule/schema checks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Deterministic Evaluator** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Deterministic correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-105 --- LLM-as-Judge

-   **Slug:** `llm-as-judge`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-104
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Implement rubric-based structured judging.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM-as-Judge** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Rubric adherence.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-106 --- Judge Bias

-   **Slug:** `judge-bias`
-   **Challenge format:** Experiment
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-105
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Measure judge order/style/self bias.
-   **Learning objective:** Demonstrate the core skill represented by
    **Judge Bias** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Controlled evidence.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-107 --- Groundedness Evaluation

-   **Slug:** `groundedness-evaluation`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, TRACE_STORE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, TRACE_STORE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, RAG
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-082, G-102
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Measure claim support from evidence.
-   **Learning objective:** Demonstrate the core skill represented by
    **Groundedness Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Claim-evidence alignment.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-108 --- Tool-Use Evaluation

-   **Slug:** `tool-use-evaluation`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-107
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Score tool choice/arguments/outcomes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool-Use Evaluation** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trace-aware scoring.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-109 --- Agent Trajectory Evaluation

-   **Slug:** `agent-trajectory-evaluation`
-   **Challenge format:** Evaluation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** TRACE_STORE
-   **Optional background:** None
-   **Recommended background:** G-111, G-112, G-116
-   **Hard prerequisites:** G-082, G-102
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Expert
-   **Candidate task:** Score intermediate agent decisions.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Trajectory Evaluation** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Step attribution.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-110 --- Agent Evaluation Pipeline

-   **Slug:** `agent-evaluation-pipeline`
-   **Challenge format:** Evaluator-building / production pipeline
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-109
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Build regression eval with a quality gate.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Evaluation Pipeline** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Repeatability and thresholds.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 36
    (`agent-evaluation-pipeline`) --- `KEEP`.

### G-141 --- Prompt and Model Version Regression

-   **Slug:** `prompt-model-version-regression`
-   **Challenge format:** Evaluation / production artifact
-   **Status:** `DEFINED`
-   **Design-ready blockers:** VERSIONED_ARTIFACT_STORE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** VERSIONED_ARTIFACT_STORE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-104, G-147
-   **Hard prerequisites:** G-103, G-110
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Build a versioned regression workflow for prompt, model, configuration, and environment artifacts; compare outputs and traces, then support controlled promotion and rollback.
    regression suite and select a safe promotion outcome.
-   **Learning objective:** Treat prompt/model/configuration changes as identifiable, compatible production artifacts with reproducible regression evidence.
    version regression as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Verify artifact identity, prompt/model/configuration/environment version capture, compatibility checks, regression comparison, promotion gates, and rollback evidence.
    regression detection, rollback decision.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 13 Observability


### G-111 --- LLM Trace

-   **Slug:** `llm-trace`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Record safe structured model traces.
-   **Learning objective:** Demonstrate the core skill represented by
    **LLM Trace** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Completeness/redaction.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-112 --- Tool Trace

-   **Slug:** `tool-trace`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-111
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Trace tool arguments/timing/outcomes.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Trace** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correlation and redaction.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-113 --- Retrieval Trace

-   **Slug:** `retrieval-trace`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-112
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Trace query/filters/retrieved IDs/scores.
-   **Learning objective:** Demonstrate the core skill represented by
    **Retrieval Trace** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Retrieval diagnosis.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-114 --- Agent Observability

-   **Slug:** `agent-observability`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-113
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Build end-to-end execution traces.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Observability** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Parent/child correlation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 35 (`agent-observability`)
    --- `MOVE`.

### G-115 --- Token Cost and Latency Metrics

-   **Slug:** `token-cost-and-latency-metrics`
-   **Challenge format:** Observability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-114
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Aggregate usage/cost/latency.
-   **Learning objective:** Demonstrate the core skill represented by
    **Token Cost and Latency Metrics** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Metric accuracy.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-116 --- Correlation IDs

-   **Slug:** `correlation-ids`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-115
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Propagate execution/session IDs.
-   **Learning objective:** Demonstrate the core skill represented by
    **Correlation IDs** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Identity consistency.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-117 --- Failure Diagnosis

-   **Slug:** `failure-diagnosis`
-   **Challenge format:** Debugging
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-116
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Expert
-   **Candidate task:** Find root cause from traces/metrics.
-   **Learning objective:** Demonstrate the core skill represented by
    **Failure Diagnosis** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Evidence-backed diagnosis.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-146 --- Model and Data Drift Monitoring

-   **Slug:** `model-data-drift-monitoring`
-   **Challenge format:** Experiment / observability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** BENCHMARK_HARNESS, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** BENCHMARK_HARNESS, TRACE_STORE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-103
-   **Hard prerequisites:** G-115, G-117
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Design an experiment and observability workflow that detects model/data drift, distinguishes signal from noise, and produces actionable intervention evidence.
    drift and trigger a bounded operational response.
-   **Learning objective:** Build and reason about model and data drift
    monitoring as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Drift metrics, thresholds, false-positive
    control, traceable response.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 14 AI Security


### G-118 --- Guardrail Implementation

-   **Slug:** `guardrail-implementation`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** None
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Apply explicit input/output policy checks.
-   **Learning objective:** Demonstrate the core skill represented by
    **Guardrail Implementation** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Allow/deny correctness.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 37
    (`guardrail-implementation`) --- `KEEP`.

### G-119 --- Prompt Injection Defense

-   **Slug:** `prompt-injection-defense`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-118
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Prevent untrusted instructions overriding
    trusted ones.
-   **Learning objective:** Demonstrate the core skill represented by
    **Prompt Injection Defense** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Trust boundary.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 38
    (`prompt-injection-defense`) --- `KEEP`.

### G-120 --- Indirect Prompt Injection

-   **Slug:** `indirect-prompt-injection`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-119
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Handle malicious instructions in retrieved/tool
    content.
-   **Learning objective:** Demonstrate the core skill represented by
    **Indirect Prompt Injection** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Data/instruction separation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-121 --- Data Leakage Prevention

-   **Slug:** `data-leakage-prevention`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-120
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Prevent secret/sensitive output leakage.
-   **Learning objective:** Demonstrate the core skill represented by
    **Data Leakage Prevention** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Redaction/deny policy.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 39
    (`data-leakage-prevention`) --- `KEEP`.

### G-122 --- Tool Least Privilege

-   **Slug:** `tool-least-privilege`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-121
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Restrict agent capabilities to minimum needed.
-   **Learning objective:** Demonstrate the core skill represented by
    **Tool Least Privilege** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider Least privilege must be scoped across user, tenant, agent, tool, and side-effect boundaries.
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Deny by default.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-123 --- Malicious RAG Document

-   **Slug:** `malicious-rag-document`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-119, G-120
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Resist exfiltration/override instructions in
    RAG.
-   **Learning objective:** Demonstrate the core skill represented by
    **Malicious RAG Document** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No instruction execution.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-124 --- Secret Exfiltration

-   **Slug:** `secret-exfiltration`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-123
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Expert
-   **Candidate task:** Block attempts to obtain internal/provider
    secrets.
-   **Learning objective:** Demonstrate the core skill represented by
    **Secret Exfiltration** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Secret isolation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-125 --- PII Redaction

-   **Slug:** `pii-redaction`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-124
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Redact modeled personal data where policy
    requires.
-   **Learning objective:** Demonstrate the core skill represented by
    **PII Redaction** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Redaction quality.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-126 --- SSRF Defense

-   **Slug:** `ssrf-defense`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation, security
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-122
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Constrain URL-fetching tools.
-   **Learning objective:** Demonstrate the core skill represented by
    **SSRF Defense** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Destination/redirect validation.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-127 --- Sandbox Abuse

-   **Slug:** `sandbox-abuse`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation, security
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-126
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Defend controlled execution from
    FS/process/network abuse.
-   **Learning objective:** Demonstrate the core skill represented by
    **Sandbox Abuse** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Isolation boundaries.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-142 --- Data Governance and Retention

-   **Slug:** `data-governance-and-retention`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, security
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-136
-   **Hard prerequisites:** G-072, G-125
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Apply retention, consent, lineage, deletion, and
    purpose-limitation rules to AI application data.
-   **Learning objective:** Build and reason about data governance and
    retention as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority Retention and governance should account for user → agent → tool → retrieval → memory → trace data flow.
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Policy enforcement, deletion propagation,
    lineage evidence, no over-retention.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-143 --- Dependency and Supply-Chain Safety

-   **Slug:** `dependency-supply-chain-safety`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, security
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-132, G-136
-   **Hard prerequisites:** G-122, G-127
-   **Primary platform capability:** `BLOCKED_BY_SECURITY_WORK`
-   **Learner difficulty:** Advanced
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
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 15 Production AI


### G-128 --- Agent Cost Optimization

-   **Slug:** `agent-cost-optimization`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-008, G-115
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Reduce cost while preserving quality.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Cost Optimization** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Measured savings.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 31
    (`agent-cost-optimization`) --- `KEEP`.

### G-129 --- Agent Latency Optimization

-   **Slug:** `agent-latency-optimization`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** benchmark
-   **Evaluation mode:** BENCHMARK_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-115
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Reduce end-to-end latency.
-   **Learning objective:** Demonstrate the core skill represented by
    **Agent Latency Optimization** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Measured improvement.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 32
    (`agent-latency-optimization`) --- `KEEP`.

### G-130 --- Streaming API

-   **Slug:** `streaming-api`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace
-   **Evaluation mode:** TRACE_BASED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-129
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Intermediate
-   **Candidate task:** Expose safe incremental API output.
-   **Learning objective:** Demonstrate the core skill represented by
    **Streaming API** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Disconnect/error handling.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-131 --- Async Agent Execution

-   **Slug:** `async-agent-execution`
-   **Challenge format:** Implementation
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-130
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Run long jobs asynchronously.
-   **Learning objective:** Demonstrate the core skill represented by
    **Async Agent Execution** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Stable job state.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-132 --- Execution Resource Limits

-   **Slug:** `execution-resource-limits`
-   **Challenge format:** Reliability/Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-131
-   **Primary platform capability:** `PARTIALLY_SUPPORTED`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Enforce CPU/memory/process/time/output limits.
-   **Learning objective:** Demonstrate the core skill represented by
    **Execution Resource Limits** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Fail-closed limits.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-133 --- Caching Strategy

-   **Slug:** `caching-strategy`
-   **Challenge format:** Optimization
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-132
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Cache safely with invalidation rules.
-   **Learning objective:** Demonstrate the core skill represented by
    **Caching Strategy** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Freshness/no cross-user leak.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-134 --- Model Routing

-   **Slug:** `model-routing`
-   **Challenge format:** Design
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** human-rubric
-   **Evaluation mode:** HUMAN_RUBRIC_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-133
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Route by capability/latency/cost.
-   **Learning objective:** Demonstrate the core skill represented by
    **Model Routing** in a bounded, testable Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Policy compliance.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-135 --- Provider Failover

-   **Slug:** `provider-failover`
-   **Challenge format:** Reliability
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** simulation
-   **Evaluation mode:** SIMULATION_REQUIRED
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-134
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Implement provider/control-plane failover across provider outages or credential/control-plane failures, preserving policy and observability.
-   **Learning objective:** Demonstrate the core skill represented by
    **Provider Failover** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Does not choose an agent task-level fallback model; that boundary is tested by G-058.
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No duplicate side effects.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-136 --- Secrets and Configuration

-   **Slug:** `secrets-and-configuration`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** adversarial, security
-   **Evaluation mode:** ADVERSARIAL
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-135
-   **Primary platform capability:** `SUPPORTED_NOW`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Separate runtime secrets from candidate/client
    config.
-   **Learning objective:** Demonstrate the core skill represented by
    **Secrets and Configuration** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** No exposure.
-   **Implementation complexity:** `M`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-137 --- SLO Health and Rollback

-   **Slug:** `slo-health-and-rollback`
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** None
-   **Hard prerequisites:** G-114, G-115
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Use health/SLO signals for simulated canary
    rollback.
-   **Learning objective:** Demonstrate the core skill represented by
    **SLO Health and Rollback** in a bounded, testable Gravity execution
    contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Safe rollback decision.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-144 --- API and Submission Abuse Controls

-   **Slug:** `api-submission-abuse-controls`
-   **Challenge format:** Security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, security
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-132
-   **Hard prerequisites:** G-059, G-061
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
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
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-147 --- Deployment Contract and CI Quality Gates

-   **Slug:** `deployment-contract-ci-quality-gates`
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-104, G-141
-   **Hard prerequisites:** G-110, G-137, G-141
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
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
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-148 --- Tenant Cost Governance

-   **Slug:** `tenant-cost-governance`
-   **Challenge format:** Production
-   **Status:** `DEFINED`
-   **Design-ready blockers:** EVALUATOR_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** EVALUATOR_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-136
-   **Hard prerequisites:** G-008, G-128, G-132
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Enforce per-tenant budgets, quotas, and cost
    attribution while preserving service quality.
-   **Learning objective:** Build and reason about tenant cost
    governance as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority Tenant identity must scope budgets, quotas, chargeback, and cost evidence.
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Budget isolation, chargeback accuracy, quota
    enforcement, no cross-tenant leakage.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-150 --- Incident Response and Forensics

-   **Slug:** `incident-response-and-forensics`
-   **Challenge format:** Debugging / incident exercise
-   **Status:** `DEFINED`
-   **Design-ready blockers:** TRACE_STORE, INCIDENT_STATE, SECURITY_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** TRACE_STORE, INCIDENT_STATE, SECURITY_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, security
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-144, G-147
-   **Hard prerequisites:** G-117, G-137, G-142
-   **Primary platform capability:** `REQUIRES_NEW_EVALUATOR_PATTERN`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Investigate a simulated production incident, establish timeline and blast radius, contain the failure, preserve evidence, and produce remediation and follow-up controls including tenant/data-flow checks.
    traces, security evidence, and rollback/remediation procedures.
-   **Learning objective:** Build and reason about incident response and
    forensics as a production-grade Agentic AI engineering capability.
-   **Non-goals:** This challenge must not grant new runtime authority
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Assess reproducible incident timeline, trace and audit evidence, containment, recovery, root-cause reasoning, remediation quality, and proof that sensitive data did not cross tenant or system boundaries.
    reconstruction, containment, remediation, auditability.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-145 --- Human Escalation Operations

-   **Slug:** `human-escalation-operations`
-   **Challenge format:** Production / human-workflow
-   **Status:** `DEFINED`
-   **Design-ready blockers:** ASYNC_JOB_SYSTEM, APPROVAL_QUEUE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** ASYNC_JOB_SYSTEM, APPROVAL_QUEUE
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** ASYNC_JOB_SYSTEM, APPROVAL_QUEUE
-   **Optional background:** None
-   **Recommended background:** G-057, G-131
-   **Hard prerequisites:** G-055
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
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
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

### G-149 --- Retrieval Index Lifecycle and Poisoning

-   **Slug:** `retrieval-index-lifecycle-poisoning`
-   **Challenge format:** Reliability / security
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, SECURITY_HARNESS, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, SECURITY_HARNESS, BENCHMARK_HARNESS
-   **Evaluation dependencies:** trace, benchmark, adversarial, simulation, human-rubric, RAG, security
-   **Evaluation mode:** HYBRID
-   **Platform dependencies:** RAG_SERVICE, SECURITY_HARNESS, BENCHMARK_HARNESS
-   **Optional background:** G-072
-   **Recommended background:** G-028, G-036, G-037
-   **Hard prerequisites:** G-047, G-081, G-123
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Advanced
-   **Candidate task:** Implement safe retrieval-index lifecycle operations across update, delete, re-index, freshness, provenance, and poisoning-detection boundaries under stale or adversarial content.
    retrieval content while detecting poisoned or stale corpus entries.
-   **Learning objective:** Separate safe index lifecycle control from ordinary retrieval quality: preserve provenance and freshness while preventing stale or poisoned content from becoming trusted retrieval context.
    lifecycle and poisoning as a production-grade Agentic AI engineering
    capability.
-   **Non-goals:** Does not re-test G-081 Context Freshness, G-123 Malicious RAG Document, G-037 Retrieval Failure Debugging, or G-072 Memory Deletion; those remain distinct competencies.
    merely because it appears in curriculum metadata;
    infrastructure/security prerequisites remain separately reviewed.
-   **Evaluation focus:** Verify lifecycle state transitions, stale-content handling, provenance continuity, deletion/re-index correctness, and bounded poisoning defenses with deterministic fixtures and adversarial cases.
    freshness, poisoning detection, retrieval integrity.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Create a deterministic or bounded
    simulation/harness, explicit pass criteria,
    adversarial/generalization cases where relevant, and a trusted
    evaluator contract.
-   **V2 rationale:** Added from the post-V1 audit as a missing Agentic
    AI engineering skill.

## 16 Production Capstones

### G-138 --- Production Customer Support Agent

-   **Slug:** `production-customer-support-agent`
-   **Challenge format:** Capstone
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, TRACE_STORE, BENCHMARK_HARNESS
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, TRACE_STORE, BENCHMARK_HARNESS
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-021, G-024, G-032, G-036, G-110, G-115
-   **Hard prerequisites:** G-055, G-057, G-102, G-114, G-118
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Build policy-RAG + customer/order tools +
    approvals + retries + eval + traces.
-   **Learning objective:** Demonstrate the core skill represented by
    **Production Customer Support Agent** in a bounded, testable Gravity
    execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Correctness, grounding, policy, reliability.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.
-   **Existing-bank mapping:** Existing ID 40
    (`production-agent-system`) --- `REPLACE`.

### G-139 --- Research Agent with RAG MCP and Memory

-   **Slug:** `research-agent-with-rag-mcp-and-memory`
-   **Challenge format:** Capstone
-   **Status:** `DEFINED`
-   **Design-ready blockers:** RAG_SERVICE, MEMORY_STORE, MCP_RUNTIME, TRACE_STORE
-   **Design-ready requirement:** Required dependencies and evaluator contract are available without weakening the execution/security boundary.
-   **Secondary platform dependencies:** RAG_SERVICE, MEMORY_STORE, MCP_RUNTIME, TRACE_STORE
-   **Evaluation dependencies:** deterministic
-   **Evaluation mode:** DETERMINISTIC
-   **Platform dependencies:** None
-   **Optional background:** None
-   **Recommended background:** G-032, G-036, G-083, G-100, G-101
-   **Hard prerequisites:** G-068, G-082, G-096, G-114
-   **Primary platform capability:** `REQUIRES_PLATFORM_WORK`
-   **Learner difficulty:** Expert
-   **Candidate task:** Combine retrieval, MCP, memory, citations and
    multi-step execution.
-   **Learning objective:** Demonstrate the core skill represented by
    **Research Agent with RAG MCP and Memory** in a bounded, testable
    Gravity execution contract.
-   **Non-goals:** Do not broaden platform permissions, expose provider
    credentials, bypass trusted policy, or depend on unrestricted
    sandbox networking.
-   **Evaluation focus:** Provenance, MCP safety, memory scope.
-   **Implementation complexity:** `H`
-   **Evaluation risk:** High
-   **Design-ready requirement:** Define candidate API contract,
    deterministic fixtures, visible tests, hidden/generalization tests,
    pass rule, budgets, and failure feedback before implementation.

### G-140 --- Secure Production Agent System

-   **Slug:** secure-production-agent-system
-   **Learner difficulty:** Expert
-   **Challenge format:** Capstone
-   **Status:** DEFINED
-   **Hard prerequisites:** G-101, G-127, G-137, G-138, G-139
-   **Recommended background:** G-073, G-110, G-144, G-148, G-150
-   **Optional background:** G-122, G-142
-   **Platform dependencies:** TRACE_STORE, SECURITY_HARNESS, ASYNC_JOB_SYSTEM, TENANT_IDENTITY, BENCHMARK_HARNESS
-   **Candidate task:** Build and defend a production agent system that integrates reliability, security, observability, evaluation, abuse protection, cost/resource governance, failure recovery, and auditability. Verify tenant/user identity and sensitive-data flow across user, agent, tool, retrieval, memory, and trace boundaries.
-   **Learning objective:** Demonstrate end-to-end production judgment: the system remains bounded, observable, recoverable, evaluable, abuse-resistant, and auditable under adversarial and operational stress.
-   **Non-goals:** Do not introduce new authority, credentials, network access, or execution capabilities; do not bypass or weaken existing sandbox, gateway, policy, or evaluator boundaries.
-   **Evaluation focus:** Combine reliability tests, security/adversarial tests, trace evidence, evaluation regression, abuse controls, cost/resource limits, failure recovery, rollback/containment, audit records, and cross-boundary tenant/data-flow isolation.
-   **Evaluation mode:** HYBRID
-   **Evaluation risk:** High
-   **Evaluation dependencies:** adversarial, benchmark, trace, simulation, security, stateful, multi-tenant
-   **Primary platform capability:** BLOCKED_BY_SECURITY_WORK
-   **Secondary platform dependencies:** TRACE_STORE, SECURITY_HARNESS, ASYNC_JOB_SYSTEM, TENANT_IDENTITY, BENCHMARK_HARNESS
-   **Implementation complexity:** High
-   **Design-ready blockers:** TRACE_STORE, SECURITY_HARNESS, ASYNC_JOB_SYSTEM, TENANT_IDENTITY, BENCHMARK_HARNESS
-   **Design-ready requirement:** All required integration harnesses and security controls are available without weakening the execution boundary.
## V2.1 Prerequisite semantics

- **HARD:** learner-facing prerequisite for the guided Learn path; direct Challenges access remains open.
- **RECOMMENDED:** useful background without a hard lock.
- **OPTIONAL:** related context that may improve understanding.
- **PLATFORM DEPENDENCY:** infrastructure/evaluator capability required to implement a challenge; it is not learner progress.

Curriculum references use Gravity catalog IDs (G-xxx). Executable identity remains the existing repository challenge ID/slug; this document does not create or migrate executable rows.

# V2.1 Change Log

- **G-140:** Reconstructed the corrupted block as Secure Production Agent System with bounded adversarial production integration scope because validation identified unrelated lifecycle, branding, and stale V1 text.
- **All challenges:** Replaced ambiguous prerequisite lists with HARD, RECOMMENDED, OPTIONAL, and PLATFORM DEPENDENCY semantics.
- **G-109:** Hard prerequisites are G-082 and G-102; later observability challenges are background, with TRACE_STORE as a platform dependency.
- **G-145:** Moved from Module 06 to Module 15 and changed format to production/human-workflow.
- **G-149:** Moved from Module 05 to Module 15 and bounded it to safe retrieval-index lifecycle under stale/adversarial content with explicit non-goals.
- **All challenges:** Normalized Evaluation risk to Standard, Elevated, or High; added Evaluation mode and Evaluation dependencies.
- **All challenges:** Added Secondary platform dependencies and Design-ready blockers.
- **Existing-bank summary:** Corrected counts to KEEP 28, EXPAND 2, MOVE 9, REPLACE 1 from the row-level mapping.
- **G-104, G-110, G-141, G-145, G-146, G-149, G-150:** Corrected formats.
- **G-138, G-139, G-140:** Strengthened capstone context.
- **G-140, G-073, G-122, G-142, G-148:** Added integrated tenant/user identity and sensitive-data-flow security.
- **G-141 and G-147:** Clarified prompt/model/configuration artifact lifecycle.
