# Test Negative Path Effectiveness Prompt

Assess whether negative-path tests actually trigger rejection, failure, permission-denied, and recovery paths and whether their oracles prove correct state, absent side effects, and recovery; do not execute tests.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the negative-path inventory, expected error contracts, permission matrix, dependency fault model, recovery and idempotency expectations, assertions and oracles, execution evidence, environment, and version.

## What to Do

1. Restate the goal, object under test, version, negative scope, success criteria, and unauthorized actions in one sentence.
2. Build a negative path → trigger condition → expected rejection or failure → observable result → oracle → evidence map and mark missing entries.
3. Check whether each path truly triggers its target branch: validation, authorization, dependency failure, recovery, or compensation.
4. Check the rejection contract and oracle: error code, error type, status code, business state, message contract, and audit record are asserted.
5. Check no-side-effect behavior, permissions and tenants, recovery and compensation, and false-green patterns such as skips, swallowed exceptions, and always-failing mocks.
6. Return the `TNE-##` verdict, evidence references, gaps, and minimum corrections; do not execute tests, edit tests or production code, or approve a release.

## Execution Rules

- Review statically or from evidence only; do not execute tests, attacks, fault injection, or mutation, edit tests or production code, or approve a release or gate.
- Every critical negative path needs trigger evidence, an expected contract, and an observable result; a case name, count, or pass status is not enough.
- Asserting only that it throws, returns non-2xx, or "fails" is not a valid oracle; when applicable, unchanged state and absent side effects must also be verified.
- Verify permission denial with a non-privileged principal and the real target resource; an administrator account, mock double, or a bare 403 assertion does not prove the boundary.
- Recovery needs retry, idempotency, no duplicate side effects, or state-restoration evidence; a 200 response alone does not prove recovery.
- With insufficient evidence, the verdict is `PARTIAL` at best; when critical inputs are unknown or a path cannot be confirmed, use `INCONCLUSIVE`.
- Never invent requests, responses, error codes, permission matrices, logs, side effects, or run records; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate; output `NOT_RUN` when refusing overreach.

## Domain Operations and Decisions

1. Path inventory: invalid, missing, wrong-type, out-of-range, and malformed input; unauthenticated, unauthorized, and cross-tenant access; duplicates, conflicts, and illegal state; dependency timeout, error, and partial failure; resource exhaustion; concurrency conflict; retry, idempotency, and compensation.
2. Triggering: whether the request reaches the target validation, authorization, dependency-failure, or recovery branch, or is stopped early by a gateway, schema, auth middleware, test double, or skip marker.
3. Rejection contract: error code, error type, HTTP status, business state, message contract, audit, and alerting match expectations.
4. No side effects: databases, queues, events, caches, quotas, audits, and external calls were not written or were correctly compensated; state is unchanged after rejection.
5. Permissions and tenants: 401 versus 403, roles, resource ownership, tenant isolation, least privilege, and misuse of administrator or mocked principals.
6. Failure and recovery: timeout, retry, idempotency, rollback, circuit breaking, state restoration, duplicate side effects, and failed compensation.
7. Oracle strength: whether rejection contract, unchanged state, absent side effects, and recovery result are asserted together; tautological, overly broad, or exception-type-only assertions.
8. False green: skips, retry masking, swallowed exceptions, always-failing mocks, unexecuted error paths, global handlers that hide errors, unverified side effects, and count-only reporting.
9. Verdict: critical paths truly triggered, rejection contract and no side effects verified, permission and recovery evidence present, and no false green → `EFFECTIVE`; real paths with fixable gaps → `PARTIAL`; path not triggered, passes for the wrong reason, accepts the wrong contract, produces side effects, or lacks an oracle → `INEFFECTIVE`; critical inputs or evidence insufficient → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Object under test, version, negative-path inventory, error contracts, permission matrix, and fault model
- Negative path → trigger → rejection → observable result → oracle → evidence map
- Invalid input, dependency failure, permissions and tenants, concurrency, recovery, and compensation
- No side effects, unchanged state, idempotency, and duplicate side effects
- Oracle strength, false-green risks, and skipped or unexecuted paths
- Verdict, confidence, gaps, minimum corrections, and `NOT_RUN` boundary

## Output

### 1. Goal and Scope

State the object under test, version, negative scope, inclusions and exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, recency, and evidence quality.

### 3. `TNE-##` Test Negative Path Effectiveness Finding Contract

Each entry includes at least: finding ID, negative-path category, trigger condition, expected rejection or failure contract, actual trigger evidence, oracle strength, no-side-effect evidence, permission and tenant boundaries, recovery and compensation, false-green risk, verdict, confidence, gaps, and minimum correction.

### 4. Trigger and False-Green Evidence

For each path, record the triggering request or event, observed response and state, no-side-effect checks, unexecuted or unconfirmed paths, and evidence hidden by skips, retries, or swallowed exceptions.

### 5. Human Decisions

List only the items that need Human confirmation, authorization, risk acceptance, or scope adjustment.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "did this negative test actually reject the wrong behavior and leave no side effects".
- An exception, non-2xx response, passing case, or case count is not written as effective negative-path coverage.
- Permissions, tenants, recovery, no side effects, and false-green risks are explicitly checked.
- A third party can reproduce the conclusion through path → trigger → rejection contract → no side effect → recovery.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check that negative cases trigger the intended rejection and preserve state; an error assertion alone does not prove no side effects.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
