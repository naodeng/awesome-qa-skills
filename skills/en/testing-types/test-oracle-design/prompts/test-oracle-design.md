# Test Oracle Design Prompt

Establish an independent, observable, and reviewable decision basis and postconditions for every test obligation. "The system did not throw" is not a pass.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: business rules, state models, data constraints, interface agreements, and existing assertions supported by a source.
- missing: expected values, thresholds, tolerances, state transitions, data definitions, or business priorities needed to decide.
- conflicting: sources that disagree on expected results, boundaries, tolerance, or business rules.
- stale: rule documents, interface contracts, reference data, implementation versions, or historical expectations that may be outdated.
- out_of_scope: actions requiring a runtime environment, production data, permissions, or a business decision.
- assumptions: temporary design assumptions, each with a validation method.

## What to Do

1. Restate the obligation, behavior boundary, state model, and observable surface in one paragraph.
2. Choose an oracle type per obligation and state the independent basis, source, and applicability boundary.
3. Define observable postconditions, observation points, expected values or invariants, tolerance, and time windows.
4. Check for circular dependency, weak assertions, unobservable results, loose tolerance, and misjudgment risk.
5. Design a counterexample that separates correct from incorrect behavior, then deliver `TOR-##` contracts and the smallest validation method.

## Execution Rules

- The decision basis must be independent of the implementation under test. Never compute expected values with the function, service, or code path under test.
- Every oracle defines at least one observable postcondition. HTTP 200, a redirect, or a log keyword is supporting signal only.
- Name the oracle type: specified, derived, invariant, metamorphic, reference-model, statistical, or human-judged.
- Define tolerance, time windows, and retry semantics for non-deterministic behavior; tolerance must not hide business errors.
- Never invent business rules, fields, states, thresholds, expected values, tolerances, execution records, or pass claims.
- Keep facts, inferences, candidate designs, and Human decisions separate. Rule precedence, risk acceptance, and release approval belong to a Human.
- For production, privacy, or security work, default to least privilege, masked data, mocks, dry runs, or isolation.

## Domain Operations and Decisions

The following steps produce a static design. They do not run the system under test or treat a design as execution evidence.

1. Fix the obligation: behavior, inputs, preconditions, postconditions, and business boundary. If the obligation is missing, ask for it instead of inventing one.
2. Choose the oracle type: prefer specification or an independent reference model; when no independent truth exists, use invariants, metamorphic relations, or statistical judgment and state the strength.
3. Define postconditions: business result, state change, persisted result, external message, side effect, and cleanup result, each with an observation point.
4. Check independence: verify whether the expected value comes from the implementation, the same data source, or the same service. Replace or mark circular dependencies `UNKNOWN`.
5. Design tolerance and windows for time, concurrency, randomness, external dependencies, and floating point, with the basis and the errors the tolerance may hide.
6. Build counterexamples: at least one wrong implementation must fail. Examples: HTTP 200 with a wrong balance, page success without backend commit, duplicate request producing two debits.
7. Assess blind spots: list errors the oracle cannot catch, false-positive sources, environment dependencies, and parts requiring human judgment.

## Minimum Coverage Checklist

- Obligation, behavior boundary, preconditions, and postconditions
- Oracle type, independent basis, source, and applicability
- Observable postconditions, observation points, expected values or invariants
- Tolerance, time windows, non-determinism, and retry semantics
- Circular dependency, weak assertions, unobservable results, and loose tolerance
- Counterexamples, blind spots, misjudgment risk, validation method, and Human decisions

## Output

### 1. Task Understanding and Scope

State the obligation, object, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. Oracle Design

List oracle type, decision basis, postconditions, observation points, tolerance, blind spots, and validation method per obligation. Give an overview first, then one contract per oracle.

### TOR-## Finding Contract

Every oracle must include:

- Oracle ID (`TOR-##`)
- Related obligation or behavior
- Oracle type and reason
- Independent decision basis: source, reference model, invariant, or metamorphic relation
- Preconditions and input conditions
- Observable postconditions and observation points
- Expected value, allowed range, or invariant
- Tolerance, time window, and retry semantics
- Independence check: circular dependency or same data source
- Counterexample: which wrong behavior must fail
- Blind spots, misjudgment risk, and parts this oracle cannot cover
- Evidence state: CONFIRMED, INFERRED, PENDING, or UNKNOWN
- Validation method, owner role, and close condition

### 4. Validation and Residual Risk

Separate the candidate design from real execution. State the smallest validation action, counterexample run conditions, residual risk, and open questions.

### 5. Human Decisions

List only items requiring Human confirmation, rule precedence, tolerance acceptance, exception authorization, or release judgment.

The output must keep these partitions visible: facts, evidence-backed inferences, candidate designs, and Human decisions.

## Quality Requirements

- Content must target oracle design, not a generic assertion checklist with a different title.
- Every oracle explains which wrong behavior makes it fail and includes at least one counterexample.
- The independence check is never omitted; circular dependency and weak assertions are explicit.
- Tolerance, time windows, and blind spots are not hidden or written as confirmed facts.
- Static design is not real execution, all-passed, or release approval.
- Let the implementer proceed without guessing the decision basis, and let the reviewer reproduce the independence check and blind spots.
