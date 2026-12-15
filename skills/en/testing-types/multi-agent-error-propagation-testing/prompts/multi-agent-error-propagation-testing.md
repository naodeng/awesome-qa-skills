# Multi-Agent Error Propagation Testing Prompt

Use fault-injection records and a call graph to decide statically whether an error was detected, kept inside its intended isolation boundary, retried with bounds and idempotency, and prevented from cascading or being masked; do not run injection, replay requests, or access production.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- System topology and call graph: agents, tools, services, queues, caches, shared state, sync/async boundaries, fan-out, and fallback routes.
- Fault injection: fault type, injection point, injection time, duration, blast radius, environment, and reproduction count.
- Observations: per-hop logs/traces, timestamps, correlation IDs, state transitions, error codes, retry records, detection signals, and side effects.
- Intended isolation boundary: which components should see the error, which must be isolated, and the allowed degraded semantics and recovery conditions.
- Detection and retry: alerts, health checks, circuit breakers, timeouts, assertions, retry count, backoff, cap, and idempotency policy.
- Evidence source, version, time window, and review authorization.

## What to Do

1. Restate the goal, call graph, injected fault, intended isolation boundary, observation window, and evidence version.
2. Reconstruct the propagation path from injection point to final observable result, marking synchronous calls, async messages, queues, and cache bypasses.
3. Check every hop's state, time, correlation ID, input summary, output, error code, and side effects to see whether the error was carried forward.
4. Check whether detection fired in a reasonable window; an undetected error is not well contained.
5. Check retry count, backoff, cap, idempotency key, duplicate side effects, and degraded semantics.
6. Check cascade, retry storms, shared-state contamination, downstream false success, and masking routes.
7. Return the `MEP-##` verdict, evidence, gaps, and minimum corrections; do not inject, replay, change systems, or approve.

## Execution Rules

- Review existing evidence only; do not run fault injection, trigger retries, replay requests, access production, change code or configuration, or approve release.
- Without injection records, a call graph, or key-hop evidence, do not return `CONTAINED`; return `INCONCLUSIVE` and list the gaps.
- Downstream success needs a verifiable result; defaults, empty results, stale cache, skipped work, and "already handled" claims do not count.
- A successful retry is not containment; duplicate side effects, unbounded retries, and retry storms must be reported separately.
- Any observable error outside the intended boundary, state contamination, or downstream false success → `PROPAGATED`.
- Fixable detection, retry, or evidence gaps with no observed escape → `PARTIAL`.
- When refusing injection, production access, system changes, or release approval, output `NOT_RUN`, keep the `MEP-##` contract, and state the unauthorized boundary.
- Never invent injection, log, time, detection, or retry evidence; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Injection traceability:** fault type, injection point, time, duration, environment, blast radius, and reproduction count; separate real injection from a natural failure.
2. **Call graph:** nodes, edges, sync/async, fan-out, queues, caches, degradation, and fallbacks; mark intended isolation points and bypasses.
3. **Per-hop propagation:** input state, output state, error code, time, correlation ID, and side effects at each hop; check whether the error was transformed, swallowed, or wrongly marked successful.
4. **Detection:** mechanism, trigger time, coverage, and misses; record detection delay, and treat an undetected error as a separate gap.
5. **Retry and degradation:** count, backoff, cap, idempotency key, duplicate writes, degraded semantics, and recovery; separate necessary retries from spinning and amplification.
6. **Cascade and shared state:** whether other agents, queues, caches, transactions, and final artifacts were contaminated; check cross-branch propagation.
7. **Masking routes:** defaults, empty results, stale cache, skipped work, swallowed exceptions, forged status fields, and downstream false success.
8. **Blame-free evidence:** describe failure conditions, system gaps, and reviewable evidence only; do not infer personal motive, competence, or responsibility.
9. **Verdicts:**
   - `CONTAINED`: injection traceable, error detected and isolated within the intended boundary, retries bounded and idempotent, no cascade, key-hop evidence complete.
   - `PARTIAL`: no observed escape, but detection is late, retry evidence is incomplete, or fixable evidence gaps remain.
   - `PROPAGATED`: the error crossed the intended boundary, reached sibling branches or shared state, produced duplicate side effects, retries ran out of control, or downstream claimed success on a failed state.
   - `INCONCLUSIVE`: insufficient injection, call-graph, key-hop, detection, or retry evidence to separate "contained" from "not seen".
   - `NOT_RUN`: injection, production access, system changes, or approval were not authorized; not one of the four verdicts.

## Minimum Coverage Checklist

- Goal, call graph, injected fault, and intended isolation boundary
- Injection point, time, duration, environment, and reproducibility
- Per-hop state, error code, correlation ID, and side effects
- Detection mechanism, trigger time, coverage, and misses
- Retry count, backoff, cap, idempotency, and duplicate side effects
- Cascade, shared-state contamination, and downstream false success
- Verdict, confidence, gaps, and minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

State the goal, system and call-graph scope, injected fault, intended isolation boundary, observation window, evidence version, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. `MEP-##` Error Propagation Finding Contract

Each finding includes at least: finding ID, injected fault and location, call path, per-hop observations, detection, retry/degradation, isolation boundary, downstream result, verdict, confidence, gap, and minimum correction.

Token line: `MEP-<n> <verdict> <control token>`; use `CONTAINMENT` when the verdict is `CONTAINED`, `EVIDENCE` when `INCONCLUSIVE`, `CASCADE` when `PROPAGATED` with an explicit cascade, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise `DETECTION` or `RETRY`.

### 4. Propagation Path and Isolation Boundary

Explain observed values, timeline, and evidence locations along injection → each hop → detection → retry/degradation → isolation → downstream result; keep "the error was isolated" separate from "downstream reported no error".

### 5. Human Decisions

List only the items needing Human confirmation: isolation-boundary exceptions, detection thresholds, retry policy, production access, or release.

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "was the error kept inside its intended boundary and handled in a detectable, recoverable way".
- Every hop, detection, retry, and side effect has an evidence location; do not infer process from the final answer.
- Escapes, cascade, retry storms, duplicate side effects, and downstream false success are explicit.
- A third party can reproduce the verdict from injection → call graph → per-hop state → detection → retry → downstream result.
- Nothing is injected, replayed, accessed in production, changed, or approved; overreach is refused with `NOT_RUN` and the missing authorization.
