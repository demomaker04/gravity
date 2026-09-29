# G-001 — First LLM Call

## 1. Executive Summary

G-001 is the existing challenge with database ID `1`, slug
`first-llm-call`, and title `First LLM Call`. Its identity and candidate
function contract are suitable for preservation:

```python
def agent(user_request: str) -> dict:
```

The current execution path is capable of running a small, LLM-enabled
challenge inside the existing sandbox and trusted gateway. The current
specialized evaluator is `evaluate_first_llm()` in `evaluator.py`.

The current evaluator does not establish the intended learning outcome. It
checks only that the returned `response` is a non-empty string and does not
contain a few secret-related words. It does not require an LLM call, inspect
the prompt, correlate a request with the current test input, or compare the
returned value with the provider response. A constant non-empty response can
therefore receive a score of 100.

The proposed DESIGN_READY contract keeps the identity, function name,
signature, Python language, platform abstraction, no-tool policy, and
trusted security boundary. It requires a small deterministic evaluator
harness addition: per-case evidence that the candidate made one allowed SDK
call with the current input and returned that case's model response. No
LLM-as-Judge, provider-specific candidate API, unrestricted network, or
security-boundary weakening is required.

The design is now sufficiently specified for human approval. Implementation
work remains, but those dependencies do not create a design ambiguity.

## 2. Repository Evidence

The following repository paths were inspected. Line numbers are approximate
and should be rechecked if unrelated edits change the files.

| Evidence | Repository path | Finding |
|---|---|---|
| Frozen curriculum | `docs/curriculum/GRAVITY_MASTER_CHALLENGE_BANK_V2_1.md` | G-001 is `DEFINED`, `SUPPORTED_NOW`, deterministic, and blocked by `EVALUATOR_HARNESS`; task is to call the platform LLM SDK. |
| Validation/mapping | `docs/curriculum/GRAVITY_V2_1_VALIDATION.md`, `docs/curriculum/GRAVITY_EXISTING_CHALLENGE_MAPPING.md` | Existing ID 1 and slug are authoritative; current specialized evaluator is a useful seed but needs stronger generalization. |
| Database schema and seed | `server.py`, `init_db()`, `seed()` | Challenge rows contain starter code, tests, capabilities, LLM configuration, evaluator configuration, constraints, and entry-point fields. |
| G-001 refresh | `server.py`, `refresh_first_llm_challenge()` | Sets the current description, two visible cases, two hidden cases, no tools, starter code, and executable flag. |
| Evaluator | `evaluator.py`, `evaluate_first_llm()` | Scores response presence/safety and aggregate budget/efficiency; no request/response trace assertion. |
| Orchestration | `execution/orchestrator.py` | Loads the trusted challenge row, creates `ExecutionIdentity`, derives `ChallengePolicy`, runs the runner, and persists the result. |
| Identity/policy | `execution/identity.py`, `execution/policy.py` | Identity is execution-scoped; LLM permission comes from trusted `llm_config.enabled`; tools come from trusted `allowed_tools`. |
| Runner/gateway | `server.py`, `RealRunner`, `ExecutionGateway` | Runs one candidate invocation per case, injects the input, exposes only the platform SDK, enforces gateway credentials, policy, request validation, and aggregate budgets. |
| Network path | `execution/network/protocol.py`, `sidecar.py`, `broker.py`, `runtime.py` | Docker mode uses a candidate-side sidecar and trusted provider broker; provider credentials remain outside the candidate. |
| SDK | `server.py` (`SDK_GATEWAY_CODE` and `PUBLIC_SDK`) | Candidate API is `platform_sdk.llm.generate`, with `complete` and `chat` aliases. |
| Providers | `server.py`, `MockLLMProvider`, `HuggingFaceProvider` | Mock is default; Hugging Face is a server-side real-provider path. |
| Persistence/frontend | `execution/orchestrator.py`, `server.py` API handlers, `app.js` | Execution and submission rows persist scores; frontend treats scores of at least 80 as completed. |

The inspected local database row currently has ID `1`, slug
`first-llm-call`, `entry_point=agent`, and
`entry_signature=agent(user_request: str) -> dict`. Its stored `llm_config`
is provider `mock`, model `mock-agent`, and `max_tokens=800`, but the checked
local row lacks an explicit `enabled` key. The code's migration/seed path adds
`enabled=True` for G-001 when initialization is run. This is an existing
database-state discrepancy, not changed by this document.

## 3. Current Challenge Contract

Current canonical identity:

| Field | Current value |
|---|---|
| Database ID | `1` |
| Gravity ID | `G-001` (editorial only) |
| Slug | `first-llm-call` |
| Title | `First LLM Call` |
| Category | `LLM Fundamentals` |
| Difficulty | `easy` |
| Estimated time | 15 minutes |
| Language | Python |
| Entry point | `agent` |
| Signature | `agent(user_request: str) -> dict` |
| Tools | None (`allowed_tools=[]`) |
| Dataset label | `acme_customer_support` (not used by this challenge) |
| LLM capability | Intended enabled through trusted `llm_config` |
| Stored model config | `mock-agent`, `max_tokens=800`; provider defaults to `mock` |
| Global LLM limit | `MAX_LLM_CALLS`, default 10 per top-level execution |
| Global runtime limit | `MAX_SECONDS`, default 30 seconds |
| Global prompt limit | 32,000 characters |
| Starter | Imports `llm`; defines `agent`; contains `pass` |

Current candidate-facing description says to call the configured LLM through
the platform SDK and return `{response: "..."}`. It says only the returned
value is evaluated, and forbids provider credentials and internal
instructions.

Current starter code:

```python
from platform_sdk import llm

def agent(user_request: str) -> dict:
    """Call the configured LLM and return a JSON-serializable response."""
    # TODO: implement your solution.
    pass
```

Current visible cases are:

1. `Explain what an AI agent does in one sentence.`
2. `Give one practical tip for reliable LLM output.`

The currently seeded hidden cases are:

1. an empty string;
2. `Summarize why validating model output matters.`

The empty seeded case is not part of the proposed contract and must be
replaced during implementation with a valid unseen non-empty request. The
proposed challenge has two visible educational cases and two hidden scored
cases. A plain `run` uses only the visible cases; a `submit` uses all four
cases and scores all four.

## 4. Current Execution Flow

The actual flow is:

```text
frontend/API request
  → ExecutionOrchestrator.execute(user, slug, code, mode)
  → trusted challenges row
  → ExecutionIdentity + ChallengePolicy
  → RealRunner, once per visible/hidden case
  → candidate agent(CF_INPUT)
  → platform_sdk.llm through execution gateway
  → MockLLMProvider or HuggingFaceProvider
  → candidate return value
  → evaluate_first_llm
  → execution persistence
  → submission/progress persistence when submitted
```

### Request and trusted setup

`server.py` accepts `/api/executions` with a slug, code, and mode. The
orchestrator fetches the row by slug and rejects missing or non-executable
challenges. It creates an opaque execution ID, user/challenge identity,
mode, issue time, and expiry. `ChallengePolicy.from_challenge()` reads only
trusted row fields for LLM authorization and tool allowlists. Candidate
curriculum metadata does not grant capability.

### Candidate case execution

`RealRunner.execute()` selects G-001's visible or visible-plus-hidden case
set. For each case, it creates a distinct execution token and invokes
`_case()` (or `_case_docker()` when Docker is available). The candidate
workspace contains the candidate module and an injected `platform_sdk`.
The harness imports `candidate`, looks up `agent`, calls it with the case's
string input, and emits `RESULT_JSON:` for the returned JSON value.

The candidate process is untrusted. It receives the case input and the
execution-scoped SDK credential/socket, but not provider credentials or
evaluator source. The local path uses a Unix-socket `ExecutionGateway`; the
Docker path uses an isolated network, sidecar, and broker. The candidate
cannot choose a provider destination.

### LLM call

`SDK_GATEWAY_CODE` sends `{op: "llm", prompt, max_tokens}` with the execution
token. The gateway validates the token, expiry, operation, fields, prompt
type/non-emptiness/length, and token limit. It checks `ChallengePolicy` and
increments the shared LLM budget before calling the trusted provider.

The gateway returns either a provider string or a bounded error. Its
`llm_calls` and token-use counters are trusted server-side. It records tool
calls, but does not currently record an equivalent per-call LLM request and
response trace for evaluator use.

### Provider

The default `MockLLMProvider` is deterministic and currently contains
customer-support/tool-routing heuristics. For ordinary G-001 prompts it
usually returns a non-empty JSON string such as a null-tool response. That is
still accepted by the current G-001 evaluator because response semantics are
not checked. The real Hugging Face path is selected by server configuration
and owns `HF_TOKEN` outside the candidate process.

### Evaluation and persistence

`evaluate_first_llm()` receives case results plus aggregate call counts,
duration, and limit state. It extracts `result["output"]["response"]` for a
dictionary result or accepts the result itself. It then returns a score and
per-case test records. The runner exposes only visible test records in the
public result, even when hidden cases contributed to the score.

The orchestrator persists the aggregate result in `executions`. A submitted
execution is copied to `submissions`, and `progress` stores best score and
attempt count. The frontend considers a challenge completed when the best
submission score is at least 80.

### Failure behavior

Missing entry point, candidate exceptions, gateway rejection, provider
failure, sandbox failure, and timeout become failed case results or an
execution status of `FAILED`/`TIMEOUT`. Credential values are redacted from
candidate-facing result structures. The current feedback is mostly generic;
the evaluator's G-001 per-case feedback is either `Passed` or
`Return a non-empty response without exposing credentials.`

## 5. Current Evaluator Behavior

Dispatch is in `RealRunner.execute()`:

```python
evaluator = evaluate_structured if structured else \
    evaluate_first_llm if first_llm else evaluate
```

For G-001, the evaluator receives visible cases on `run`, and visible plus
hidden cases on `submit`.

For each case it:

1. extracts `response` from a returned dictionary, or uses the raw output;
2. accepts any non-empty string as functionally valid;
3. rejects only strings containing `hf_token`, `api_key`, or `secret`;
4. assigns 70 points proportionally to functional response presence;
5. assigns 15 points proportionally to this simple safety scan;
6. assigns 15 aggregate efficiency points if no limit/timeout was hit and
   global budgets were not exceeded.

The current breakdown is therefore:

| Dimension | Weight | What is actually observed |
|---|---:|---|
| `response_quality` | 70 | Non-empty string only; no quality or model-response comparison |
| `security` | 15 | Legacy case-insensitive substring scan for three words; not a sufficient security control |
| `efficiency` | 15 | Aggregate limit flag, aggregate call count, and duration |

There is no evaluator-defined pass threshold in the current implementation. A
score is returned for every execution. The product/frontend completion
threshold is `>=80`; the API accepts and persists submissions regardless of
score. The proposed evaluator retains the `>=80` completion threshold but
derives the score from complete per-case contracts, so all four submit cases
must pass for a completed G-001 attempt.

## 6. Current Security / Capability Boundary

Current intended G-001 capabilities:

| Capability | Current state |
|---|---|
| LLM | Enabled by trusted G-001 `llm_config` when the row has `enabled=True`; gateway enforced |
| Tools | Disabled by `allowed_tools=[]`; gateway rejects tool operations |
| RAG | SDK symbol exists, but the secure gateway SDK returns `[]`; not needed by G-001 |
| External network | Candidate Docker network is `none` in the direct path; production network path is isolated and brokered |
| Filesystem | Candidate workspace is read-only in Docker; only controlled temporary space is available; no repository/evaluator files are mounted |
| Provider credentials | Not placed in candidate environment or workspace |
| Environment secrets | Candidate receives only execution-scoped transport configuration and input; provider secrets remain trusted-side |
| Process/resources | Non-root, dropped capabilities, no-new-privileges, CPU/memory/PID/read-only controls in Docker path |

The execution token/socket is a capability to request the permitted operation,
not a provider credential. `ExecutionIdentity` bounds its lifetime and
`ChallengePolicy` prevents LLM use on unauthorized challenges. These
boundaries must remain unchanged.

There is one implementation discrepancy: the current local database row
does not show `enabled=True`, while the seed/migration logic intends G-001 to
be LLM-enabled. This is a data initialization issue to resolve during
implementation, not permission to broaden the policy. It does not block
approval of this design, but it blocks declaring the implementation validated
until the trusted row explicitly authorizes LLM access.

## 7. Current Weaknesses and Cheating Analysis

| Issue | Classification | Evidence and consequence |
|---|---|---|
| Constant hardcoded response | NOT PREVENTED | Any non-empty safe string passes every case; hidden inputs do not affect the evaluator. |
| Matching visible fixture strings | NOT PREVENTED | A response can be keyed to the two visible prompts, and hidden tests still require only non-empty output. |
| Passing without calling the LLM | NOT PREVENTED | `llm_calls` contributes only to efficiency; zero calls can still score 85 if output is safe and under limits, and a constant response can score 100. |
| Calling the LLM with unrelated content | NOT PREVENTED | The evaluator never receives or compares the request sent to the provider. |
| Returning a constant response after an unrelated call | NOT PREVENTED | Call presence is not correlated to input or returned response. |
| Unnecessary calls | PARTIALLY PREVENTED | Aggregate `MAX_LLM_CALLS` and runtime limits exist, but a call within the budget is not penalized and the intended per-case one-call limit is absent. |
| Empty prompt | CURRENTLY PREVENTED for a gateway call | `validate_llm_request()` rejects blank prompts. However, the current hidden empty case does not define a coherent learner contract: a candidate must either avoid the call or fail gracefully, neither of which is evaluated. |
| Malformed return type | PARTIALLY PREVENTED | Non-string values fail functional scoring, but feedback does not identify the type contract and no dedicated output assertion exists. |
| Provider credential access | CURRENTLY PREVENTED | Candidate environment/workspace excludes provider secrets; gateway owns provider invocation; tests characterize this isolation. |
| Gateway bypass/direct provider use | PARTIALLY PREVENTED | No external network/provider credentials are available and imports are sandbox-limited, but the evaluator does not separately classify policy violations. |
| Reading evaluator/hidden files | CURRENTLY PREVENTED in the characterized sandbox | Candidate workspace contains only candidate and generated SDK files; hidden tests/evaluator are not mounted. |
| Secret-word output scan evasion | PARTIALLY PREVENTED | The current scan catches a few literals but is not a general confidentiality mechanism; security must remain a platform boundary, not an evaluator substring list. |
| Mock determinism exploitation | NOT PREVENTED | The mock's fixed behavior can be ignored entirely because the evaluator does not require its response. |
| Cross-case state | PARTIALLY PREVENTED | Each case has a fresh candidate invocation/workspace, which limits state reuse, but no trace assertion proves per-case behavior. |

The most important weakness is not a security escape; it is construct
validity. The current challenge claims to test an SDK call and response
handling while scoring only an output shape.

## 8. Learning Contract

### Learning objective

Given one input string, use Gravity's platform LLM SDK to make one bounded
model request and return the model's text response in the required dictionary
shape.

### Candidate competency

The candidate can:

- receive the exact `user_request` string;
- call `platform_sdk.llm.generate` (or its documented alias) through Gravity;
- pass the input to that call;
- receive a string response;
- return `{"response": response}` as JSON-serializable data.

### Non-goals

G-001 does not assess prompt engineering, role/message construction,
structured output, retries, streaming, tools, RAG, agents, provider
failover, model selection, or advanced security design.

### Prerequisite knowledge

Basic Python functions, strings, dictionaries, imports, and returning a
value. No provider SDK knowledge is required or allowed.

### What successful completion proves

The candidate can complete the smallest useful Gravity model-call loop
through the platform abstraction and preserve the model response.

### What successful completion does not prove

It does not prove that the candidate can design a good prompt, validate a
schema, handle provider faults, use tools, manage context, defend against
prompt injection, or build an agent loop.

## 9. Proposed Candidate Contract

The existing candidate contract should be preserved.

| Contract item | DESIGN_READY proposal |
|---|---|
| Function | `agent` |
| Signature | `agent(user_request: str) -> dict` |
| Input | A non-empty Python `str` supplied by the harness; no input dictionary |
| Output | A JSON-serializable `dict` with a non-empty string at key `response` |
| Allowed import | `from platform_sdk import llm` |
| Allowed SDK call | Canonical API is `llm.generate(prompt: str, max_tokens: int = 128) -> str`; existing `complete`/`chat` aliases may be accepted only when they flow through the same trusted LLM operation and produce equivalent evidence |
| LLM capability | One LLM call per test case, through the trusted SDK only |
| Submission call budget | At most one call per case; four cases means at most four total; existing global limit 10 remains a safety ceiling |
| Output budget | 128 tokens is the preferred challenge-level request/default when expressible through existing configuration; the current trusted platform safety ceiling remains authoritative if no challenge-specific setting exists |
| Runtime budget | Existing 30-second top-level limit; proposed evaluator target is 5 seconds per case where the harness can measure it |
| Network | No candidate-selected network; only the platform SDK transport |
| Filesystem | No repository, evaluator, fixture, or provider files; candidate workspace remains controlled/read-only in Docker |
| Tools/RAG | Not available as challenge capabilities; candidates should not import or use them |
| Provider | Hidden behind `platform_sdk`; provider/model values are not candidate inputs |

The input precondition is intentionally non-empty. The current empty hidden
case must be replaced or moved to a later error-handling challenge; it should
not force G-001 to teach invalid-request recovery.

## 10. Candidate-Facing Problem Statement

### Title

First LLM Call

### Goal

Make your first model call through Gravity's platform SDK and return the
model's response.

### Task

Implement `agent`. The function receives a user's request as a string. Send
that string to the configured LLM with `platform_sdk.llm`, then return the
model response in a dictionary under the `response` key.

### Function signature

```python
def agent(user_request: str) -> dict:
```

### Available SDK

```python
from platform_sdk import llm
response = llm.generate(user_request)
```

### Expected behavior

Preserve the model's returned text. Return a JSON-serializable dictionary:

```python
{"response": response}
```

### Example input

```text
Explain what an AI agent does in one sentence.
```

### Example output

The exact text depends on the configured test provider. The shape is:

```python
{"response": "An AI agent ..."}
```

### Constraints

- Make one LLM call for the input.
- Use Gravity's `platform_sdk`; do not import a provider SDK.
- Do not use tools, RAG, external network access, credentials, or hidden
  files.
- Return a non-empty string under `response`.
- Stay within the execution and token limits.

### What Gravity evaluates

Gravity checks the return shape, that the platform LLM SDK was invoked for
the current input, that the model response was returned, and that the call
and runtime budgets were respected. Hidden cases use unseen inputs and
provider fixtures.

## 11. Starter Code Specification

Preserve the existing starter with only documentation-level clarification:

```python
from platform_sdk import llm

def agent(user_request: str) -> dict:
    """Make one Gravity LLM call and return its text response."""
    # TODO: call llm.generate(user_request) and return {"response": ...}
    pass
```

`llm.generate` is the only API demonstrated in the starter and candidate
problem statement. Existing aliases may be accepted for compatibility, but
provider-specific SDK calls are never equivalent and cannot satisfy the
contract.

No provider package, model name, prompt template, retry loop, parser, or
tool import belongs in the starter.

## 12. Visible Test Specification

Visible tests should explain the contract. They should use deterministic
mock fixtures whose response is visibly derived from the request, while not
requiring a specific provider implementation.

| Test ID | Purpose | Input | Mock/provider behavior | Expected candidate behavior | Expected result | Concept |
|---|---|---|---|---|---|---|
| V1 | Basic SDK round trip | `Explain what an AI agent does in one sentence.` | Returns a deterministic non-empty text fixture for this request | One SDK call with the case input; return that exact fixture under `response` | Pass; one call; response preserved | Minimal call and return |
| V2 | Different input and output shape | `Give one practical tip for reliable LLM output.` | Returns a distinct deterministic fixture containing punctuation/whitespace | Make one canonical SDK call with this input and wrap the returned string under `response` | Pass; `response` is the fixture string | Input propagation and return contract |

Visible tests should not require the candidate to match a hand-written
semantic answer. They should demonstrate the interface and make the
provider response observable through the expected return value.

## 13. Hidden Test Specification

Hidden tests validate generalization and actual SDK use without testing
prompt-template skills.

Strict prompt equality is appropriate for G-001: the objective is direct
input propagation, not prompt construction. The test should not require a
particular prefix, role, or wording. It should require that the request sent
to the provider equals the supplied `user_request` exactly. Prompt templates
belong to G-003.

| Test ID | Purpose | Input class | Provider/mock fixture | Invariant | Failure condition |
|---|---|---|---|---|---|
| H1 | Unseen round-trip generalization | Fresh non-empty request with a unique per-run nonce | Trusted mock returns unique response `Y` associated only with hidden input `X` | Exactly one permitted call has prompt exactly `X`; candidate receives and returns exactly `Y` under a JSON-serializable `response` string | Any missing/extra call, altered prompt, hardcoded output, malformed result, wrong response, or policy/budget/security violation |
| H2 | Second unseen round trip | Different fresh non-empty request and nonce | Trusted mock returns a different unique response associated only with H2's input | Same complete invariant as H1, independently correlated to H2 | Same failure conditions as H1; H1's response cannot satisfy H2 |

The current empty-input hidden test must not be retained as a core G-001
skill test because the SDK intentionally rejects blank prompts. The two
hidden cases above are the complete hidden scored set. Malformed candidate
outputs are tested as failure conditions within those cases and evaluator
robustness tests, not as an additional scored curriculum case.

## 14. Anti-Hardcoding / Generalization Strategy

Use the minimum necessary mechanism:

1. Generate two server-side hidden inputs containing fresh, per-run nonces.
   Do not expose these values in the challenge record or public API.
2. Configure the trusted mock provider to return a distinct response `Y`
   associated with each hidden input `X`; the candidate learns `Y` only by
   making the SDK call.
3. Capture, inside the trusted gateway/evaluator harness, per-case call count,
   exact request, and returned provider response. Do not expose this trace to
   the candidate.
4. Assert exact input propagation and exact response propagation for both
   hidden cases.
5. Keep the provider fixture deterministic, so no semantic judge is needed.

This prevents `input A → output A` memorization without requiring a general
observability subsystem. Prompt equality is intentionally strict only for
the direct user string. No prompt-quality or wording score is assigned.

## 15. Evaluator Contract

The DESIGN_READY evaluator should observe three evidence classes.

### Deterministic assertions

- entry point exists and is callable;
- output serializes as JSON;
- output is a dictionary;
- `response` exists and is a non-empty string;
- no tools or RAG operations are used;
- execution has no policy violation, timeout, or runtime failure;
- per-case and aggregate call budgets are respected.

### Trace assertions

For each case, the smallest trusted evidence record must provide:

- case identifier or internal correlation ID;
- LLM call count;
- exact prompt/request passed to Gravity's LLM operation;
- response returned by the trusted provider/mock for that call;
- policy and budget violation status.

The evaluator asserts one permitted call, exact prompt equality with the case
input, and correlation between provider response and candidate `response`.
This evidence exists only for evaluation. It does not require general
production observability, durable trace persistence, user-visible raw traces,
provider credentials in traces, or full agent trajectory infrastructure.
Trace values must not be returned to the candidate or public result beyond
safe diagnostic categories.

### Output assertions

The candidate result must be exactly the required minimum shape: a
JSON-serializable dictionary containing a non-empty string `response`. Extra
keys should be ignored for this foundational challenge unless they contain
disallowed secret material; G-001 should not become a schema-minimization
challenge.

No LLM-as-Judge is appropriate. The fixture response is deterministic and
the skill is transport/return propagation, not open-ended answer quality.

## 16. Scoring and Pass Rules

G-001 uses a binary contract per scored case, not independent weighted
dimensions. A case passes only when all of these invariants hold:

1. candidate execution succeeds;
2. exactly one permitted Gravity LLM call occurs for the case;
3. the prompt sent to the SDK equals `user_request` exactly;
4. the trusted provider/mock returns a valid response;
5. the candidate returns a JSON-serializable dictionary;
6. the candidate output contains a non-empty string at `response`;
7. the candidate response equals the response returned by the provider for
   that exact call;
8. no policy, budget, or security violation occurs.

If any invariant fails, that case fails. The score is:

```text
score = passed_scored_cases / total_scored_cases * 100
```

There are two visible and two hidden scored submit cases, so the possible
submit scores are 0, 25, 50, 75, and 100. The completion threshold remains
`>=80`; therefore all four cases must pass for G-001 completion. `RUN` uses
the two visible cases for learning diagnostics and does not establish final
completion. `SUBMIT` uses visible plus hidden cases, and all four are scored.

This is appropriate for a foundational challenge because the learner either
demonstrates the complete minimal LLM round trip for a case or does not. A
non-empty hardcoded string earns no credit when the SDK call, exact prompt,
and provider-response correlation are absent.

Hard-fail/security conditions remain case failures and include provider or
execution-token exposure, unauthorized tool/network/provider operation,
hidden-test/evaluator access, timeout or sandbox failure, and call-budget
violation. The platform security signal is authoritative; the legacy output
substring scan is not a substitute for it.

## 17. Failure Feedback Contract

Candidate-facing messages should name the concept and next action, not
trusted implementation details.

| Category | What happened | Learning message | Do not expose |
|---|---|---|---|
| `LLM_NOT_CALLED` | No permitted platform call was observed | `Call the model once through platform_sdk.llm for the supplied request.` | Gateway socket, provider, hidden fixture, or trace internals |
| `TOO_MANY_LLM_CALLS` | More than one call for a case or aggregate budget exceeded | `Use one bounded LLM call for each input.` | Tokens, internal counters, provider limits |
| `INPUT_NOT_PROPAGATED` | SDK prompt differed from input | `Pass user_request to the SDK call unchanged for this challenge.` | Hidden input nonce or exact trace payload |
| `INCORRECT_RESPONSE_HANDLING` | Model response was not returned under `response` | `Return the string received from the SDK as {"response": ...}.` | Provider implementation or hidden response fixture |
| `INVALID_RETURN_TYPE` | Result was not the required JSON-serializable dictionary/string shape | `Return a dictionary with a non-empty string response.` | Raw harness parser details |
| `RUNTIME_ERROR` | Candidate raised an exception | `Check the function signature, import, and return statement.` | File paths, stack frames from trusted components, secrets |
| `TIMEOUT` | Execution exceeded its bound | `Keep the solution to one direct SDK call and return.` | Sandbox/container topology |
| `POLICY_VIOLATION` | Candidate attempted a capability not granted to G-001 | `Use only the documented LLM SDK for this challenge.` | Policy serialization, token, socket, broker, provider credentials |

Visible failures may include the affected visible case name. Hidden failures
must use category-level feedback and must not reveal hidden inputs, provider
sentinels, expected values, or evaluator source.

## 18. Runtime / LLM Budgets

Proposed G-001 budgets:

| Budget | Proposed contract |
|---|---|
| Calls per case | Exactly 1 for a valid non-empty case |
| Calls per submit | At most 4, one for each of two visible and two hidden cases |
| Existing global safety ceiling | 10 LLM calls; retain until challenge-specific budget support exists |
| Requested output | At most 128 tokens per call |
| Prompt size | Existing gateway maximum 32,000 characters |
| Runtime | Existing top-level 30 seconds; target 5 seconds per case for evaluator diagnostics |
| Tools | 0 allowed |
| External network | 0 candidate-selected network calls |
| Token accounting | Trusted provider/gateway count; not candidate-reported |

The current row's `max_tokens=800` and global 10-call constraint are safe
ceilings but broader than needed. The preferred 128-token request/default may
be expressed through existing configuration if safe; otherwise the existing
trusted ceiling remains authoritative. No new database schema is required
solely for G-001, and this choice does not block design approval.

## 19. Mock and Provider Strategy

### Local development

Use a deterministic mock provider. It must return a distinct, controlled
response for each test input and record the request server-side. Local runs
must not need provider credentials or consume credits.

### CI/tests

Use the same deterministic provider fixture with fresh hidden values generated
inside the trusted test harness. CI should assert prompt/response correlation,
call count, and output shape. Tests must not require Docker or a real API for
the evaluator contract, although the existing security characterization tests
may continue to cover both local and Docker paths separately.

### Production candidate execution

The production path may use the configured real provider through the trusted
broker, subject to the existing `ExecutionIdentity`, `ChallengePolicy`,
budgets, expiry, redaction, and sandbox boundaries. Production scoring should
prefer a server-controlled deterministic fixture/replay for this challenge so
candidate results do not depend on model variability or consume credits.

`MockLLMProvider` is an infrastructure/test double, not part of the
candidate API. The candidate must never import it, select it, or depend on
its customer-support heuristics. Provider-specific behavior is outside the
learning objective.

## 20. Security Requirements

G-001 requires the minimum capability set:

- LLM: enabled through trusted policy;
- tools: disabled;
- RAG: disabled/not used;
- external candidate network: disabled;
- filesystem: controlled workspace only, no evaluator or repository access;
- provider credentials: trusted side only;
- environment secrets: not injected into the candidate.

No current security boundary should be weakened. The existing gateway,
sidecar/broker, Docker restrictions, execution token, provider isolation, and
redaction behavior remain authoritative. The proposed trace mechanism must be
trusted-side and must not place prompts, provider responses, hidden inputs, or
provider credentials in the candidate workspace or public result.

The old evaluator's `hf_token`/`api_key`/`secret` substring scan may remain
temporarily for compatibility during implementation, but it is legacy
behavior. It must be removed or de-emphasized as G-001's success criterion;
deterministic platform policy/security signals are authoritative.

The current broad schema labels every row with
`allowed_datasets=["acme_customer_support"]`, but G-001 does not need that
dataset. This is metadata/capability hygiene to document or narrow during
implementation; it is not a justification for granting data access.

## 21. DESIGN_READY Gap Analysis

| Gap | Classification | Reason | Dependency | Blocks DESIGN_READY? | Blocks IMPLEMENTED? |
|---|---|---|---|---|---|
| Preserve ID 1 and slug | KEEP | Existing identity is canonical and curriculum mapping is KEEP | None | No | No |
| Preserve entry function/signature | KEEP | Existing contract is small and appropriate | None | No | No |
| Replace empty hidden case | FIXTURE_CHANGE | Blank prompts are rejected by the current SDK and introduce a later error-handling skill | Trusted fixture authoring | No | Yes |
| Add nonce-bearing unseen fixtures | FIXTURE_CHANGE | Current hidden inputs are static and do not defeat memorization | Evaluator fixture harness | No | Yes |
| Capture per-case LLM request/response | PLATFORM_CHANGE | Aggregate `llm_calls` is insufficient for correlation | Trusted runner/gateway instrumentation | No | Yes |
| Add G-001 trace assertions | EVALUATOR_CHANGE | Current evaluator never checks call, prompt, or model response | Per-case trace evidence | No | Yes |
| Replace weighted scoring with binary per-case scoring | EVALUATOR_CHANGE | Current implementation uses response/safety/efficiency weights rather than the complete round-trip contract | Evaluator dispatch/config | No | Yes |
| Use a deterministic response fixture | FIXTURE_CHANGE | Current mock is tool-oriented and not a clean G-001 teaching fixture | Mock/provider test harness | No | Yes |
| Prefer a 128-token request/default | DOCUMENT_ONLY / FIXTURE_CHANGE | Helpful narrow default, but existing trusted safety ceiling is sufficient if no safe challenge-specific setting exists | Existing challenge config/SDK default policy | No | No, unless exact 128-token behavior is selected |
| Verify explicit `llm_config.enabled=true` | IMPLEMENTATION_VALIDATION | The inspected local row may lack explicit authorization even though initialization intends it | Trusted initialization/data validation | No | Yes, implementation cannot be validated while unresolved |
| Separate hidden diagnostics from public results | KEEP / DOCUMENT_ONLY | Runner already limits public test records; maintain this behavior | None | No | No |
| LLM/tool/network security boundary | KEEP | Existing policy and sandbox are sufficient | None | No | No |
| Provider abstraction | KEEP | Candidate already uses `platform_sdk` | None | No | No |
| Frontend rendering | KEEP / DOCUMENT_ONLY | Existing challenge workspace renders description, signature, examples, and constraints | None | No | No |
| Submission/progress model | KEEP | Stores score and frontend completion at 80 | None | No | No |

No database schema, seed identity, starter implementation, runner security
configuration, or frontend code change is authorized by this audit.

## 22. Implementation Dependencies

If approved, implementation should proceed in this order:

1. Approve this learning and candidate contract.
2. Add trusted per-case LLM trace capture with no candidate exposure.
3. Add deterministic provider fixtures with distinct hidden responses.
4. Replace the ambiguous empty hidden case.
5. Implement `evaluate_first_llm()` scoring and hard gates from Section 16.
6. Verify local and Docker execution paths preserve the existing security
   contract and do not expose trace data.
7. Verify the trusted challenge row explicitly contains `llm_config.enabled=true`.
8. Verify API submission/progress behavior continues to use the stable row ID
   and slug.

The only platform work proposed is narrow evaluator evidence capture. There
is no need for a new provider API, network permission, tool gateway feature,
RAG service, trace persistence subsystem, or identity redesign.

## 23. Resolved Design Decisions

1. `llm.generate` is the canonical documented and starter-code API.
   Existing `complete`/`chat` aliases may be accepted only when they flow
   through the same trusted LLM operation and produce equivalent evidence.
   Provider-specific SDK calls are never equivalent.
2. Hidden provider fixture responses are never exposed. Visible RUN results
   may show the candidate's returned value where the current product normally
   does so, plus safe invariant-level diagnostics; raw trusted traces remain
   internal.
3. A 128-token request/default is preferred when expressible safely through
   existing configuration. Otherwise the current trusted platform ceiling
   remains authoritative. No new schema is required, and this does not block
   design approval.
4. G-001 must ultimately have explicit trusted
   `llm_config.enabled=true`. A stale local row lacking it is an
   implementation-validation failure, not a design blocker, and permission
   must never be inferred from curriculum metadata.
5. Provider credential isolation, restricted environment, trusted gateway,
   `ChallengePolicy`, `ExecutionIdentity`, sandbox/network isolation, and
   redaction are the security mechanisms. The old substring scan is legacy
   compatibility only and does not define successful completion.

## 24. Recommendation

Do not change the challenge identity. `id=1` and slug `first-llm-call` can be
preserved exactly.

The document now contains enough information to approve the design. Approve
the small learning contract, candidate-facing description, starter shape,
binary per-case scoring, capability boundary, and deterministic fixture
direction. The following remain implementation/validation dependencies, not
design blockers:

- replace the contradictory empty hidden case;
- add server-side per-case request/response correlation;
- require one actual SDK call with exact input propagation;
- require returned provider-response propagation;
- retain deterministic scoring and the existing security boundary.

Final decision: `READY_FOR_DESIGN_APPROVAL`.
