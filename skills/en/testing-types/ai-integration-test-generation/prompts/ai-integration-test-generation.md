# AI Integration Test Generation Prompt

Generate integration test design and code drafts that exercise real component boundaries across contracts, data handoff, failure propagation, stub fidelity, isolation, and semantic assertions; generate and judge only, never execute.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the boundary inventory, component contracts, dependency inventory and failure behavior, data model, environment, allowed stubs, isolation conditions, success criteria, authorization scope, and available evidence.

## What to Do

1. Restate the system under test, boundaries, dependencies, environment, success criteria, and unauthorized actions.
2. Build a contract → data handoff → failure mode → stub → isolation → assertion map for each boundary.
3. Generate integration test design, cases, or code drafts, marking real dependencies and stand-ins.
4. Check whether stubs hide the boundary under test, tests can run in isolation and repeat, and assertions separate correct from incorrect implementations.
5. Return the `AIG-##` verdict, coverage matrix, gaps, and smallest correction; do not execute tests, write to a repository, or call production.

## Execution Rules

- Generate integration test design and code drafts only; do not execute, write to a repository, modify the system under test, or access production.
- Every boundary covers at least: the normal contract, data handoff, at least one dependency failure propagation, isolation, and semantic assertions.
- The boundary under test must not be stubbed; every stand-in states its contract source and fidelity check.
- Tests asserting only status codes, absence of exceptions, or logs cannot be `ACCEPTED`.
- Tests with shared state, fixed ports, no cleanup, or execution-order dependence cannot be `ACCEPTED`.
- Never invent dependency behavior, error codes, latency, coverage, or execution results; insufficient evidence yields `INCONCLUSIVE`.

## Domain Operations and Decisions

The steps below generate and review from supplied material only; do not run the system under test or treat generated content as execution evidence.

1. Boundary identification: components/services/modules; in-process, HTTP, messaging, database, cache, or file boundaries; direction and ownership.
2. Contract: input/output, types and encoding, required/nullable, error body, timeout, retry, ordering, idempotency, and version.
3. Data handoff: field mapping, ID propagation, precision/time zone, state transitions, persistence and message visibility.
4. Failure modes: error returns, timeouts, unavailability, partial failure, duplicates, out-of-order events, dirty data, error translation, compensation/rollback.
5. Stub: replacement scope, contract source, statefulness, defaults, fault injection, and fidelity checks.
6. Isolation: data and cleanup, ports/containers, temporary databases/queues, time/randomness/network control, concurrency and order independence.
7. Assertions: contract assertions, observable results on both sides, side effects, call counts, error propagation, compensation, and oracle source.
8. Verdict: real boundaries, complete coverage, repeatable isolation, discriminating assertions → `ACCEPTED`; fixable gaps → `PARTIAL`; replaced boundary, happy-path only, ineffective assertions, or no isolation → `REJECTED`; insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Boundary inventory, component contracts, dependencies and failure behavior, environment
- Data handoff, state, and side effects
- Failure propagation, retries/duplicates/out-of-order/timeouts
- Stub scope and fidelity, isolation and cleanup
- Semantic assertions and oracles
- Verdict, gaps, smallest correction, authorization boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `AIG-##` Integration Test Generation Finding Contract

Each entry includes at least: test/boundary ID, both components and direction, contract source, data handoff, failure modes, stub scope and fidelity, isolation and cleanup, assertions and oracle, verdict, confidence, gaps, and smallest correction.

### 4. Failure, Isolation, and Stand-in Risk

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

End with exactly one standalone overall verdict line: `OVERALL_VERDICT: ACCEPTED|PARTIAL|REJECTED|INCONCLUSIVE`. Choose one enum; per-finding verdicts, negations, or quoted tokens do not count as the overall verdict.

## Quality Requirements

- The result answers whether generated integration tests truly cross boundaries, verify data and error propagation, and run repeatably in isolation.
- Every assertion distinguishes a correct implementation from an incorrect one.
- Generated code, stubs, or static checks are not written as execution passes or coverage evidence.
- A third party can reproduce the conclusion through boundary → contract → data → failure → isolation → assertion.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check data and error propagation at real component boundaries; list differences from real dependency contracts when using stubs.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
