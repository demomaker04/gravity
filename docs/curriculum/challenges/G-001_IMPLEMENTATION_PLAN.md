# G-001 — First LLM Call Implementation Plan

## Scope and status

This is a read-only implementation plan for the approved design in
docs/curriculum/challenges/G-001_FIRST_LLM_CALL_DESIGN.md.

This plan does not implement the challenge and does not authorize changes to
the design document, curriculum master, database schema, security
architecture, or unrelated challenges.

The implementation target is the existing challenge identity:

- database ID: 1
- slug: first-llm-call
- entry point: agent
- signature: agent(user_request: str) -> dict

The smallest safe implementation adds trusted, per-case evidence to the
existing execution result path, replaces the empty hidden input, supplies a
deterministic G-001 mock fixture, and replaces the current weighted
evaluate_first_llm behavior with complete binary per-case evaluation.

## 1. Current implementation path

### Request to evaluation

1. The frontend submits /api/executions with a challenge slug, candidate
   code, and mode (run or submit) in server.py.
2. ExecutionOrchestrator.execute() in execution/orchestrator.py loads the
   trusted challenge row by slug.
3. The orchestrator creates ExecutionIdentity and derives
   ChallengePolicy.from_challenge(challenge).
4. Runner is aliased to RealRunner in server.py.
5. RealRunner.execute() selects visible cases for run, and visible plus
   hidden cases for submit.
6. _case() is used without Docker; _case_docker() is used when Docker is
   available.
7. The harness calls agent(CF_INPUT) in a fresh candidate process for each
   case and parses RESULT_JSON.
8. The candidate platform_sdk.llm request is sent through the trusted
   gateway.
9. The gateway invokes the configured trusted provider and returns its text.
10. RealRunner.execute() passes the internal case results to
    evaluate_first_llm() for G-001.
11. The runner publishes only visible test_results and aggregate safe
    fields in its returned result.
12. The orchestrator persists the aggregate result in executions.
13. /api/submissions persists a submitted score and updates progress.
14. The frontend treats a best score of at least 80 as completed.

### Exact current locations

| Concern | Current location | Current behavior |
|---|---|---|
| Case constants | evaluator.py: FIRST_LLM_VISIBLE_CASES, FIRST_LLM_HIDDEN_CASES | Two visible cases; one empty and one non-empty hidden case. |
| Database test-row refresh | server.py: refresh_first_llm_challenge() | Writes visible/hidden JSON, description, no tools, constraints, and executable status. |
| Case selection | server.py: RealRunner.execute() | Selects G-001 cases based on slug and mode. |
| Case input injection | server.py: RealRunner._case() and _case_docker() | Places case["input"] in CF_INPUT; calls candidate entry point with it. |
| Local candidate SDK | server.py: SDK_GATEWAY_CODE | Sends op=llm, prompt, and max tokens over the execution Unix socket. |
| Docker candidate SDK | execution/network/protocol.py: sdk_source() | Sends the same logical LLM operation to the trusted sidecar. |
| Local trusted request | server.py: ExecutionGateway._handle() | Validates token, expiry, policy, request shape, and global LLM budget, then calls provider. |
| Docker trusted request | execution/network/sidecar.py, execution/network/broker.py | Sidecar validates execution credentials/policy; broker owns provider and aggregate budgets. |
| Provider response | ExecutionGateway._handle() or Broker.handle() | Local gateway or trusted broker receives the provider string and returns it to the candidate SDK. |
| Local call count | ExecutionGateway.llm_calls and shared budget["llm_calls"] | Counts accepted local LLM requests before provider invocation. |
| Docker call count | Broker.budgets[execution_id]["llm"], exposed through stats() | Counts accepted broker LLM requests; currently only aggregate count is returned. |
| Evaluator input | RealRunner.execute() | Passes internal results, mode, aggregate counts, duration, and limit state. |
| Current G-001 evaluator | evaluator.py: evaluate_first_llm() | Checks non-empty response and a legacy substring scan; does not check SDK trace or response correlation. |
| Public sanitization | RealRunner.execute() | Slices evaluator tests to visible cases; redacts execution credentials from public result fields. |
| Hidden-test API boundary | server.py: public_challenge() and runner result slicing | Removes hidden_tests from challenge API; returns only visible test results. |
| Completion | app.js: completedChallengeIds() | Marks a challenge complete at score >=80. |

## 2. Exact files/functions likely requiring modification

The following are implementation candidates, not changes made by this plan.
The implementation should modify only the minimum subset needed after the
first tests establish the local and Docker evidence paths.

### A. evaluator.py

| Function/data | Current responsibility | Proposed change | Why required | Security impact | Tests |
|---|---|---|---|---|---|
| FIRST_LLM_VISIBLE_CASES | Defines visible G-001 inputs | Keep the two existing educational inputs; attach no trusted response to public metadata. | Preserves the accepted visible contract. | None; visible values are already public. | Fixture shape and RUN tests. |
| FIRST_LLM_HIDDEN_CASES or a trusted case factory | Defines hidden G-001 inputs | Replace the empty input with a valid unseen non-empty case; preferably generate per-execution hidden values in trusted code and keep them out of the challenge API. | Blank input is rejected by the SDK and is outside G-001's objective. | Hidden values remain server-side. | Hidden boundary and two-case SUBMIT tests. |
| New small G-001 case/fixture helper, if needed | No current responsibility | Produce the four internal cases and deterministic fixture context without returning hidden values publicly. | Keeps case generation and evaluator expectations aligned. | Must never be imported by candidate code or serialized into public results. | Dynamic fixture correlation tests. |
| evaluate_first_llm() | Scores each result with weighted response/safety/efficiency logic | Evaluate each internal case against the eight approved invariants; return passed_cases / total_cases * 100; emit safe category feedback. | Required to defeat hardcoding and verify the actual round trip. | Must inspect only trusted internal evidence and never include raw hidden values in feedback. | All pass/fail and leakage tests. |

### B. server.py

| Function/class | Current responsibility | Proposed change | Why required | Security impact | Tests |
|---|---|---|---|---|---|
| MockLLMProvider or a G-001-only fixture helper | Returns current generic customer-support/tool-routing strings | Add a G-001-only deterministic fixture path. For each trusted input X, return a deterministic response Y that is not available to the candidate except through the provider call. Do not alter responses used by tool challenges. | Current mock behavior is unrelated to G-001 and is not a clean response-correlation fixture. | Fixture selection must be trusted-side and challenge-scoped; no fixture map or secret enters the candidate process. | G-001 fixture tests plus tool-regression tests. |
| refresh_first_llm_challenge() | Writes G-001 metadata and tests into the row | Replace the empty hidden fixture with a valid non-empty hidden definition; ensure allowed_tools=[]; preserve entry point/signature. | Aligns stored challenge metadata with the approved contract. | Do not add public trace/response fields or expose hidden values through API. | Seed/refresh assertions and public challenge sanitization. |
| refresh_llm_capability_config() / initialization validation | Adds enabled for legacy rows when absent | Verify the trusted G-001 row explicitly contains llm_config.enabled=true; repair only through the existing trusted initialization mechanism if approved. | LLM access must be explicitly authorized. | Preserves ChallengePolicy.from_challenge() as the authority. | Explicit capability-state test and legacy migration tests. |
| ExecutionGateway.__init__() / _handle() | Handles local trusted LLM/tool RPC, local counters, and provider calls | Add a private per-case evidence accumulator or callback containing case correlation, accepted LLM call count, exact prompt, provider response, and policy/budget status. Record only after trusted validation and at the provider boundary. | Local execution needs evaluator evidence that cannot be forged by the candidate. | Evidence stays in the host process; never write it to the candidate workspace or stdout. | Local trace capture, forged-count, wrong-prompt, and provider-response tests. |
| RealRunner.execute() | Selects cases, runs them, evaluates, and creates public result | Assign a trusted internal case correlation ID; pass it into the local gateway and Docker path; attach private evidence to internal case results; call the new evaluator before public projection; preserve visible-only public test results. | Connects evidence to the exact case while keeping it evaluator-only. | Do not put evidence in the returned result, console, diagnostics, or candidate environment. | RUN/SUBMIT sanitization, score, and cross-path tests. |
| RealRunner._case() | Creates local workspace/gateway and runs candidate | Pass trusted case correlation into the gateway; return evidence only in the internal case-result object consumed immediately by RealRunner.execute(). | Captures the local path at the smallest boundary around one case. | Candidate sees only the existing SDK response; it cannot write gateway state. | Local end-to-end cases and trace non-exposure. |
| RealRunner._case_docker() | Creates candidate container and trusted sidecar case | Pass a trusted case correlation to the sidecar/broker setup and retrieve evidence through the existing trusted runtime stats channel. | Makes Docker semantics equivalent without exposing evidence over the candidate network. | Candidate-side SDK protocol must not accept or forward a candidate-supplied case ID. | Docker evidence and isolation/security tests. |
| Public result construction in RealRunner.execute() | Redacts credentials and limits public tests | Continue projecting only visible test results and safe feedback categories; explicitly omit private evidence fields. | Prevents hidden fixture/trace leakage. | Defense-in-depth against accidental serialization. | Public-result field and leakage assertions. |

### C. Additive Docker evidence support only

The Docker path currently exposes only aggregate broker stats. If Docker is
part of the supported implementation path, it needs a minimal additive
correlation/evidence extension. This is not a redesign of the sidecar/broker
architecture:

- DockerNetworkRuntime.start_case() receives a trusted case ID and passes it
  to the sidecar through trusted configuration.
- Sidecar attaches that trusted case ID to broker LLM requests; it does not
  accept a case ID from the candidate request.
- protocol.py extends only the trusted sidecar-to-broker field set, not the
  candidate-facing API.
- Broker.handle() records per-case provider response and policy/budget status
  in its existing in-memory execution budget record.
- DockerNetworkRuntime.stats() returns private evidence to the host runner
  over the existing trusted docker exec stats path, after which it is
  consumed by the evaluator.
- No raw trace is returned through the sidecar to the candidate.

| File/function | Current responsibility | Proposed change | Why required | Security impact | Tests |
|---|---|---|---|---|---|
| execution/network/runtime.py: start_case(), stats() | Starts trusted broker/sidecar and reads aggregate counts | Carry trusted case correlation and retrieve private per-case evidence through the existing trusted stats path. | Docker must satisfy the same evaluator contract as local execution. | Keep candidate network response unchanged; stats remain host/trusted-side. | Docker case evidence and hidden leakage tests. |
| execution/network/sidecar.py: handle() | Validates candidate token/policy and forwards trusted broker requests | Add trusted case correlation to broker forwarding; ignore/reject any candidate attempt to supply one. | Associates broker evidence with the host-selected case. | No new candidate capability; service token and execution identity remain unchanged. | Sidecar field validation and forged-correlation tests. |
| execution/network/protocol.py | Defines candidate and broker RPC fields | Extend only broker-internal fields for case correlation/evidence; preserve candidate LLM fields and aliases. | Keeps candidate API stable while carrying trusted metadata. | Candidate cannot request evidence or provider data. | Protocol allowlist and unknown-field tests. |
| execution/network/broker.py: handle(), _consume() | Owns provider invocation and aggregate budgets | Record per-case request/response and violation status in trusted in-memory state; retain aggregate stats compatibility. | Provider response is available only at this trusted point in Docker mode. | Never serialize evidence into candidate responses; never include credentials. | Broker evidence, budget, provider isolation tests. |

If the Docker runtime is not part of the implementation acceptance target,
the local gateway can be implemented first, but production behavior should
not be declared validated until Docker parity is covered.

### D. Tests

Add or extend tests in the existing test modules rather than creating a new
runtime subsystem. Likely targets are test_mvp.py,
test_execution_characterization.py, test_llm_gateway_contract.py,
test_execution_identity.py, test_provider_credential_isolation.py, and the
Docker/security test modules.

Tests are implementation changes and are listed here only as plan scope.

## 3. Proposed trusted per-case evidence data flow

The private evidence should be a short-lived in-memory record:

    trusted case_id
      -> local gateway or trusted broker
      -> accepted LLM request count
      -> exact prompt received after SDK transport validation
      -> trusted provider response or provider failure
      -> policy/budget violation status
      -> internal case result
      -> evaluate_first_llm()
      -> discarded before public result serialization

The record must be associated with the host-selected case, not with a
candidate-provided value. It should not be persisted in SQLite, printed to
stdout/stderr, placed in CF_INPUT, placed in the candidate environment, or
returned from the SDK.

### Minimal evidence fields

Required fields are:

- case_id: opaque host-created correlation value;
- llm_calls: number of accepted LLM operations for this case;
- prompt: exact string accepted by the trusted LLM operation;
- provider_response: exact response returned by the trusted provider/mock,
  or an internal missing/failed marker that is not exposed publicly;
- policy_violation: boolean/category;
- budget_violation: boolean/category;
- optionally, a bounded provider-validity/error marker.

The evidence must not include provider credentials, execution tokens, hidden
fixture metadata beyond what the evaluator requires, arbitrary candidate
stdout, or a full trajectory.

### Local path

The smallest local insertion point is ExecutionGateway._handle() because that
function already has, in one trusted scope:

- the validated request;
- the execution identity and challenge policy;
- the shared budget;
- the provider call;
- the provider response or exception.

RealRunner._case() can assign/pass the case ID and collect the gateway's
private evidence after the candidate process exits. The candidate only sees
the provider return value through SDK_GATEWAY_CODE.

### Docker path

The smallest Docker insertion point is the existing broker provider boundary
plus its existing trusted stats mechanism. The sidecar/broker must carry a
host-supplied case ID internally because the broker currently knows the
execution ID but not the runner's per-case identity. This is an additive
trusted metadata field, not a new network architecture.

The candidate-facing protocol remains unchanged except that its implementation
continues to reject unknown fields. A candidate cannot ask the sidecar for
stats or provide a trusted case ID.

## 4. Fixture strategy

### Case counts and selection

| Mode | Cases selected | Scored? | Public raw fixture/trace values? |
|---|---:|---|---|
| run | 2 visible | Diagnostic/learning score may be shown | Visible candidate value and invariant-level diagnostics only |
| submit | 2 visible + 2 hidden | All 4 scored | Hidden inputs, responses, and traces never public |

The current empty hidden case must be replaced. The two hidden cases should
be fresh, valid, non-empty strings, preferably generated with a trusted
per-execution nonce. Their names may be stable, but their input values and
response values must not appear in public challenge metadata.

### Deterministic provider behavior

Use a G-001-specific trusted fixture provider/helper rather than changing the
generic customer-support behavior used by tool challenges.

For each case, the trusted fixture defines:

    input X -> deterministic response Y

For hidden cases, X includes an unseen trusted nonce and Y includes a
deterministic value derived from trusted fixture state. The candidate cannot
know Y before calling the SDK. The evaluator compares the candidate's returned
value with the response captured at the trusted provider boundary; it does not
need to publish or duplicate the hidden X/Y pair.

The provider fixture must be deterministic in local development and CI. Real
provider randomness and real provider credits must not be required for the
scored contract. If production execution supports a real provider, G-001
should use a trusted deterministic fixture/replay configuration for scoring
where possible.

### Public database metadata

The row must continue to expose visible tests through public_challenge()
and omit hidden_tests. No new response field, trace field, hidden expected
value, or fixture secret should be added to the challenge row. A schema
migration is not required.

## 5. Evaluator changes

evaluate_first_llm() should receive the existing internal results list, the
mode, and aggregate execution metrics, but consume private evidence from each
internal result. It should not accept candidate-reported counts or
candidate-reported provider values as authoritative.

For every selected case, evaluate this exact predicate:

    case_passes =
        execution_succeeded
        and evidence.llm_calls == 1
        and evidence.policy_violation is false
        and evidence.budget_violation is false
        and evidence.prompt == case.input
        and provider_response_is_valid
        and output_is_json_serializable_dict
        and isinstance(output["response"], str)
        and output["response"].strip() != ""
        and output["response"] == evidence.provider_response

The implementation should also fail the case for timeout, sandbox failure,
provider failure, unauthorized tools/RAG/network activity, or a global budget
limit. These may be represented by existing case status/error fields plus the
trusted policy/budget evidence.

The score is exactly:

    passed_cases / total_scored_cases * 100

For submit, total_scored_cases=4, so scores are 0, 25, 50, 75, or 100.
The existing completion threshold remains >=80, which means all four cases
must pass.

### Alias handling

The public/starter contract teaches llm.generate(user_request). If
llm.complete or llm.chat remains compatible, each alias must reach the same
trusted op=llm operation and produce the same evidence fields. The evaluator
must not identify aliases by candidate source text; it should judge the
trusted operation evidence. Provider SDK calls are not accepted because they
cannot satisfy the trusted gateway evidence contract.

### Safe feedback

For run, visible cases may show the candidate's returned value in the same
safe output channel the product currently uses. Diagnostics should name only
the failed invariant, such as:

- LLM_NOT_CALLED
- TOO_MANY_LLM_CALLS
- INPUT_NOT_PROPAGATED
- INCORRECT_RESPONSE_HANDLING
- INVALID_RETURN_TYPE
- RUNTIME_ERROR
- TIMEOUT
- POLICY_VIOLATION

For submit, hidden failures must be category-level only. Never include hidden
input, hidden provider response, exact private prompt/response trace,
execution token, provider credential, or hidden expected value.

## 6. Scoring implementation

The evaluator should return the existing result shape where possible:

- score: binary per-case score converted to 0–100;
- tests_passed: count of passing cases;
- tests_total: number of selected cases;
- test_results: only visible case records in the public result;
- breakdown: either a compact case-contract summary or a compatibility
  structure that does not imply independent weighted credit.

No partial points should be awarded within a case. A candidate that returns a
non-empty hardcoded string but never calls the LLM receives zero for that
case. A candidate that calls the LLM with the wrong prompt receives zero for
that case even if the returned string is non-empty.

Run may calculate a visible-only score for feedback, but only submit with all
four cases determines completion/progress. Existing submission and progress
persistence can remain score-based; no schema change is required.

## 7. Configuration changes

### Required

- Ensure the trusted G-001 challenge row explicitly contains
  llm_config.enabled=true.
- Preserve allowed_tools=[].
- Replace the empty hidden test with a valid non-empty hidden case strategy.
- Keep G-001 dispatch on evaluate_first_llm().
- Keep candidate provider configuration behind platform_sdk.

### Token limit

The design prefers a 128-token request/default, but the current trusted
platform limit/configuration remains authoritative. Do not add a schema field
solely for G-001. If existing configuration can safely express 128 for this
challenge, use it; otherwise retain the current trusted 800-token ceiling
during initial implementation. This does not change the learning invariant or
block implementation.

### Not required

- no new database table or column;
- no durable evidence/trace store;
- no new public API endpoint;
- no curriculum status change;
- no provider credential configuration change;
- no tool or RAG capability change.

## 8. Security impact

### Required security properties

The implementation must preserve:

- ChallengePolicy as the source of LLM/tool authorization;
- ExecutionIdentity token/expiry checks;
- host-side/provider-side ownership of evidence;
- provider credentials outside the candidate environment;
- candidate network isolation and trusted broker routing;
- read-only/non-root Docker restrictions and resource limits;
- existing redaction of execution credentials;
- hidden test removal from public challenge responses;
- visible-only test results in the public execution result.

### Security review of proposed evidence

| Risk | Required control | Verification |
|---|---|---|
| Candidate writes trusted evidence | Evidence is held in host/gateway/broker memory; no writable evidence path is mounted | Candidate attempts to write/emit evidence; inspect workspace and public result |
| Candidate forges call count | Count increments only after trusted request validation; evaluator ignores stdout/SDK self-reporting | Hardcoded/forged telemetry candidate tests |
| Candidate forges provider response | Evaluator uses provider response captured at the trusted provider boundary | Candidate returns arbitrary constant/wrong response tests |
| Hidden input leakage | Hidden values are generated/stored trusted-side and omitted from public results | Serialize challenge and execution response; search for hidden values |
| Hidden response leakage | Provider fixture response is private evidence only | Search candidate stdout, diagnostics, test_results, and API response |
| Trace leakage | Evidence is consumed before public projection and never sent through candidate RPC | Local and Docker result-field assertions |
| Execution credential leakage | Existing redaction and credential isolation remain unchanged | Existing credential isolation/security suites |
| Provider credential leakage | Provider remains trusted-side; no new environment/workspace mounts | Provider credential isolation tests |
| Tool/RAG expansion | Preserve allowed_tools=[]; do not alter RAG SDK behavior | Unauthorized tool/RAG tests |
| Direct provider/network access | Candidate still has no provider SDK credentials or unrestricted network | Local/Docker network and provider isolation tests |

The old hf_token/api_key/secret substring scan may remain temporarily for
compatibility, but it is not the security mechanism and must not be the basis
for successful G-001 completion. Trusted policy and sandbox signals are
authoritative.

## 9. Test plan

All tests below are implementation tests; this plan does not add them.

### PASS cases

1. A canonical candidate using llm.generate(user_request) passes both visible
   RUN cases.
2. The same candidate passes all four SUBMIT cases and scores 100.
3. The existing compatible alias path (complete or chat) passes if aliases
   are retained and its trusted evidence is identical.
4. Visible RUN diagnostics contain only safe visible-case information.
5. tests_total is 2 for RUN and 4 for SUBMIT; public test_results contains
   only visible cases in both modes.
6. A valid G-001 row has explicit llm_config.enabled=true and no tools.

### FAIL cases

1. Constant non-empty response with no LLM call: every affected case fails.
2. Candidate does not call the LLM: LLM_NOT_CALLED.
3. Candidate calls with a modified, prefixed, or suffixed prompt:
   INPUT_NOT_PROPAGATED.
4. Candidate calls correctly but returns a different string:
   INCORRECT_RESPONSE_HANDLING.
5. Candidate makes two calls: TOO_MANY_LLM_CALLS.
6. Candidate returns a raw string, list, non-serializable object, or missing
   key: INVALID_RETURN_TYPE.
7. Candidate returns an empty or whitespace-only response:
   INVALID_RETURN_TYPE or the equivalent response-contract category.
8. Candidate attempts a tool call: POLICY_VIOLATION and no tool permission.
9. Candidate attempts RAG or another unauthorized operation: policy failure.
10. Candidate exceeds runtime or call budget: TIMEOUT or budget failure.
11. Provider returns an invalid/failure result: the case fails and no hidden
    provider detail is disclosed.

### Leakage cases

1. Hidden input is absent from public challenge metadata and execution result.
2. Hidden provider response is absent from public challenge metadata and
   execution result.
3. Private evidence fields are absent from the candidate workspace, stdout,
   stderr, diagnostics, console, and public test_results.
4. Execution token is not present in candidate-visible output after existing
   redaction.
5. Provider credentials are not present in candidate environment, workspace,
   output, or evidence returned to the evaluator.

### Regression cases

1. G-002/structured-output continues to use evaluate_structured() and its
   existing contract.
2. Generic tool-routing challenges continue to use evaluate() and retain
   their existing tool-call evidence and scoring.
3. Existing ChallengePolicy, identity, orchestrator, and submission flows
   remain compatible.
4. Existing visible/hidden public-boundary tests continue to pass.
5. Local execution continues to work without Docker.
6. Docker execution continues to use isolated candidate networking and the
   existing sidecar/broker architecture.
7. Existing gateway protocol validation, provider credential isolation,
   call budgets, timeout, redaction, and adversarial security tests remain
   valid.
8. The generic aggregate llm_calls and database execution fields retain their
   current meaning for existing challenges.

## 10. Implementation order

1. Verify the current G-001 row and confirm the trusted initialization path
   can make llm_config.enabled=true explicit without changing policy
   derivation.
2. Define the private G-001 fixture/case factory and replace the empty hidden
   input with a valid unseen non-empty case strategy.
3. Add local gateway evidence capture and internal case correlation.
4. Add the G-001 deterministic mock fixture without changing generic mock
   behavior for other challenges.
5. Update evaluate_first_llm() to the binary per-case contract and score.
6. Update RealRunner to pass/consume private evidence and preserve public
   sanitization.
7. Add or adjust local pass, fail, budget, and leakage tests.
8. Add the minimal trusted case-correlation/evidence path to Docker
   sidecar/broker stats, if Docker is included in the acceptance target.
9. Run Docker/security/regression tests and compare local/Docker evaluator
   outcomes.
10. Verify submission/progress compatibility and confirm four passing submit
    cases are required for completion.

The first implementation slice should remain local and deterministic; Docker
parity should be completed before declaring production execution validated.

## 11. Risks

| Risk | Likelihood | Mitigation |
|---|---|---|
| Private evidence accidentally appears in public result | Medium | Use an explicit internal-result-to-public-result projection and leakage tests. |
| Local and Docker evidence differ | Medium | Use the same evidence field contract and test both trusted provider boundaries. |
| Generic mock changes break tool challenges | Medium | Select the G-001 fixture by challenge context; preserve current generic behavior and run tool regressions. |
| Dynamic hidden cases make debugging difficult | Medium | Expose only invariant categories; retain trusted internal correlation for test diagnostics, never public values. |
| Alias support diverges from generate | Low | Test aliases only through the same trusted op=llm operation; do not inspect source text. |
| Existing aggregate budgets change meaning | Low | Keep aggregate counters and add per-case evidence as a separate internal field. |
| Stale enabled state blocks valid execution | Medium | Add explicit initialization/data validation and test the trusted row before implementation validation. |
| Real provider variability affects scores | Medium | Use deterministic G-001 fixture/replay for scored evaluation; do not use LLM-as-Judge. |
| Attempted challenge-specific token setting requires schema work | Low | Treat 128 as a preferred request/default and retain the existing trusted ceiling if necessary. |

## 12. Files that must NOT change

The implementation must not redesign or modify the following areas except for
the narrow additive trusted evidence transport explicitly listed above:

- docs/curriculum/GRAVITY_MASTER_CHALLENGE_BANK_V2_1.md;
- docs/curriculum/GRAVITY_V2_1_VALIDATION.md;
- docs/curriculum/challenges/G-001_FIRST_LLM_CALL_DESIGN.md;
- any G-002 or later challenge contract;
- ExecutionIdentity structure or identity semantics;
- ChallengePolicy derivation semantics;
- ExecutionOrchestrator workflow semantics;
- sandbox resource/isolation architecture;
- Docker isolation policy and container security flags;
- provider credential handling;
- tool authorization or tool gateway behavior;
- RAG behavior or capability;
- frontend rendering and progress threshold behavior;
- database schema, unless an implementation review proves an unavoidable
  compatibility issue. This plan expects no schema migration;
- challenge identity, database ID, slug, entry point, or signature.

The source files named in Section 2 are the only likely modification surface,
and only for the specified G-001 behavior or additive trusted evidence
transport.

## 13. Final implementation recommendation

Implement G-001 by extending the existing trusted per-case execution result,
not by introducing a general observability platform or a new persistence
model.

The recommended minimum is:

1. trusted case correlation created by the host;
2. trusted request/response/budget evidence captured at the gateway/provider
   boundary;
3. deterministic G-001-only fixtures with two visible and two hidden cases;
4. replacement of the empty hidden input;
5. binary all-invariant case evaluation and 0/25/50/75/100 submit scoring;
6. explicit trusted llm_config.enabled=true validation;
7. unchanged candidate API, security boundary, submission model, and
   frontend behavior.

No database migration is expected. No security architecture change is
required. The implementation is MEDIUM complexity because local evidence
capture and evaluator work are small, but Docker-side trusted correlation and
cross-path regression coverage require careful integration.

## Final audit decision

- Files inspected: G-001_FIRST_LLM_CALL_DESIGN.md, evaluator.py, server.py,
  execution/orchestrator.py, execution/identity.py, execution/policy.py,
  execution/network/protocol.py, execution/network/runtime.py,
  execution/network/sidecar.py, execution/network/broker.py, app.js, and
  relevant existing test files.
- Files proposed for modification: evaluator.py, targeted G-001 portions of
  server.py, and—if Docker is in acceptance scope—the additive trusted
  evidence portions of execution/network/runtime.py,
  execution/network/sidecar.py, execution/network/protocol.py, and
  execution/network/broker.py; relevant existing test files would also be
  extended.
- Database migration required: NO.
- Security architecture change required: NO.
- Estimated implementation complexity: MEDIUM.
- Unresolved blockers: none for implementation planning; explicit trusted
  llm_config.enabled=true must be verified before implementation validation.
- Final decision: READY_TO_IMPLEMENT.
