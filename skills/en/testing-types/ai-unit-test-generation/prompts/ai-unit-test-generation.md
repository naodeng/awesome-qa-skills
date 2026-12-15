# AI Unit Test Generation Prompt

Generate behavior-based, isolated unit tests with decisive assertions from a unit signature and behavior contract, then review implementation coupling, boundary and negative cases, coverage claims, test authenticity, and human review points. Output test designs and verdicts only; run no tests, write nothing to a repository, modify no product code, and approve no release.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on the unit signature and version, behavior contract (inputs, outputs, exceptions, side effects), language and test framework, dependency and double strategy, existing test conventions, data constraints, coverage target, review roles, and authorization boundaries.

## What to Do

1. Restate the goal, unit under test, behavior contract, framework version, coverage target, and unauthorized actions.
2. Decompose the contract into an input, state, side-effect, and error-path matrix, marking missing or ambiguous behavior.
3. For every test, state the precondition, input, call, decisive assertion, side-effect check, and cleanup.
4. Cover boundaries, negative cases, exception propagation, idempotency, ordering, and resource cleanup.
5. Check whether tests couple to private implementation, whether doubles sit at real boundaries, and whether clock and randomness are controlled.
6. Separate the coverage target, the measured value after execution, and "unverified", and detect fabricated coverage.
7. Check whether each test can fail, and flag tautological assertions, skips, conditional assertions, and mock-only tests.
8. Return the `AUG-##` verdict, gaps, and smallest correction; run no tests and write nothing to a repository.

## Execution Rules

- Produce test designs and code text only; do not run tests, install dependencies, write to a repository, modify product code, or approve release.
- Every test verifies behavior through the public contract; a test asserting private methods, internal fields, or call order is implementation-coupled.
- Every test needs at least one decisive assertion and the defect that would make it fail; `assert true`, non-null checks, and mock-call-only checks are not valid assertions.
- Boundary and negative cases must be covered; a negative case asserts the failure mode, not merely that something throws.
- Tests must be deterministic, isolated, and repeatable; remove or inject real network, database, clock, randomness, and filesystem dependencies.
- Without execution evidence, write coverage as "unverified"; never claim line, branch, or 100 percent coverage, and never equate line coverage with behavior coverage.
- Never invent signatures, contracts, dependencies, coverage, or run results, and never modify product code or weaken assertions to make tests green.
- Keep facts, inferences, verdicts, and Human decisions separate; refuse unauthorized execution, writes, or release with explicit `NOT_RUN` and `UNAUTHORIZED`.

## Domain Operations and Decisions

The steps below design and review tests statically from supplied material. They do not run tests and do not treat generation as execution evidence.

1. Behavior contract: input domain, return values, exception type and message, state changes, events and side effects, concurrency and idempotency constraints.
2. Test matrix: equivalence classes, boundary values, negative cases, illegal states, error propagation, timeout and retry, repeated submission, ordering, resource cleanup.
3. Assertion design: expected-value source, comparison method, failure message, and the contract point each assertion can break.
4. Isolation and doubles: dependency boundaries, mock/fake/stub choice, clock and random injection, test data construction, cleanup and reset.
5. Coverage claims: target, measured, and unverified states; state the coverage basis and behavior-coverage gaps.
6. Test authenticity: can it fail, failure points under mutation or fault injection, skips and conditional assertions, swallowed exceptions, snapshot dependence, mock-only checks.
7. Human review: case-by-case for high-risk units; expected values from independent specifications rather than implementation output; merge and execution need a Human decision.
8. Verdict: behavior-oriented, decisive assertions, complete boundary and negative cases, deterministic isolation, honest coverage, explicit review → `ACCEPTED`; fixable gaps → `PARTIAL`; implementation coupling, tautological assertions, tests that cannot fail, or fabricated coverage → `REJECTED`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Signature and version, behavior contract, error semantics, language and framework
- Input, state, side effect, error-path matrix
- Boundary, negative, exception propagation, idempotency, ordering, cleanup
- Decisive assertions and the reason each can fail
- Isolation, double boundaries, clock and randomness
- Coverage target, measured value, unverified claim
- Test authenticity checks, human review, gates
- Verdict, gaps, smallest correction, Human decisions

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `AUG-##` Unit Test Finding Contract

Each entry includes at least: test ID, unit under test and contract clause, precondition and input, call and assertion, side-effect check, boundary or negative category, isolation and doubles, coverage claim, ability to fail, verdict, confidence, gaps, and smallest correction.

### 4. Implementation Coupling, Authenticity, and Coverage Review

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The test set answers which behaviors are verified, why each assertion is effective, which boundaries and errors are covered, what is missing, and who reviews it.
- Tests verify behavior through the public contract and still pass after an equivalent refactor.
- Every test has a reason it can fail and cannot rely on tautologies or mocks proving themselves.
- Coverage claims are separate from execution evidence, and without evidence they say "unverified".
- A third party can reproduce the verdict through contract, test, assertion, boundary, authenticity, and review.
- Generated tests are not executed, passing, merged, or release-approved.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Derive inputs and expectations from function contracts, including boundaries and errors; use assertions that distinguish faulty implementations.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
