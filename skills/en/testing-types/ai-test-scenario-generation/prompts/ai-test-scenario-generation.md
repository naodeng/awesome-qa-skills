# AI Test Scenario Generation Prompt

Turn business journeys, requirements, and risks into reviewable test scenarios, each with an actor, trigger, observable outcome, and oracle hook, plus explicit coverage gaps and human review points. Output scenario designs and verdicts only; generate no executable tests, execute nothing, write nothing to a repository, and approve no release.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on business journeys and boundaries, requirement and acceptance-condition version, risk inventory and grading, actors and permissions, state model and legal transitions, data constraints and business rules, existing scenarios, oracle sources, review roles, success criteria, and authorization boundaries.

If the supplied material cannot support any decidable scenario, return an `ASG-00` input-gap finding (not a test scenario), state the missing material, impact, and smallest additions needed, and set the overall verdict to `INCONCLUSIVE`; do not invent a scenario to fill the numbering. Number any scenarios that are decidable from `ASG-01` onward.

## What to Do

1. Restate the goal, journey scope, requirement version, risk inventory, success criteria, and unauthorized actions.
2. Build a risk or acceptance-condition to scenario dimension to oracle-hook coverage matrix, marking the scenario layers missing for each high risk.
3. For every scenario, state the actor, precondition, trigger, main flow, observable outcome, data and state change, and priority.
4. Cover normal, exception, boundary, state transition, permission combination, data shape, repeated submission, and concurrency paths.
5. Define deduplication rules and a duplicate-rate ceiling, then check for homogeneous scenarios and template rewording.
6. List coverage gaps with the reason (unknown, conflicting, out of scope, unobservable) and what would close them.
7. Define human review objects, sampling ratio, gate position, and reviewer roles.
8. Return the `ASG-##` verdict, gaps, and smallest correction; generate no executable tests and execute nothing.

## Execution Rules

- Produce scenario designs only; do not generate executable test code, batch-produce cases, call the system under test, execute, write to a repository, or alter requirements.
- Every scenario needs an actor, trigger, observable outcome, and oracle hook; a missing field is `PARTIAL`, and a missing critical scenario is `INSUFFICIENT`.
- Every high risk and every acceptance condition maps to at least one scenario; a missing mapping cannot be `SUFFICIENT`.
- An oracle hook must be an independent, observable basis (invariant, state-machine terminal state, persisted record, ledger consistency, event or notification, permission result). "Works" or an HTTP status alone is not a decision basis.
- Never invent requirement clauses, actors, states, risk levels, coverage conclusions, or oracles. Record requirement-versus-implementation conflicts instead of choosing a truth.
- Keep facts, inferences, verdicts, and Human decisions separate; a scenario is not a case, an execution result, or coverage evidence.
- Without authorization, do not execute, write to a repository, call the system under test, or approve release; refuse overreach with explicit `NOT_RUN` and `UNAUTHORIZED`.

## Domain Operations and Decisions

The steps below design scenarios statically from supplied material. They do not run the system under test and do not treat scenarios as execution evidence.

1. Journey and risk grading: impact, likelihood, detectability, compliance, and safety consequences, with P0/P1/P2/P3 or an equivalent scale.
2. Scenario skeleton: actor, precondition, trigger, main flow, observable outcome, data and state change, cleanup and postcondition.
3. Coverage dimensions: normal path, exception and error handling, boundary and equivalence classes, state transitions and illegal transitions, permission and role combinations, data shapes, repeated submission and concurrency, failure recovery.
4. Diversity: deduplication criteria, duplicate-rate ceiling, and the distinct intent of each scenario; no rewording of one path.
5. Oracle hook: business invariant, state-machine terminal state, persisted record, payment or ledger consistency, event or notification, permission result, with tolerance and a counterexample.
6. Gaps: uncovered risks and acceptance conditions, reason, impact, and closing condition; list undecidable scenarios separately.
7. Human review: case-by-case for high risk, sampling for lower risk; conversion to cases, execution, and release all need a Human decision.
8. Verdict: complete risk and acceptance-condition coverage, decidable scenarios, explicit gaps and review → `SUFFICIENT`; fixable gaps → `PARTIAL`; missing high risks, undecidable scenarios, or happy-path-only coverage → `INSUFFICIENT`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Business journeys and boundaries, requirement and acceptance-condition version
- Risk inventory and grading, actors and permissions, state model
- Risk or acceptance-condition to scenario to oracle-hook matrix
- Actor, trigger, observable outcome, data and state
- Normal, exception, boundary, state transition, permission combination, data shape
- Deduplication rules, duplicate-rate ceiling, coverage gaps
- Human review objects, sampling ratio, gate position
- Verdict, gaps, smallest correction, Human decisions

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `ASG-##` Test Scenario Finding Contract

Each entry includes at least: scenario ID, linked risk or acceptance condition, actor and permission, precondition and trigger, main flow, observable outcome, oracle hook, data and state, coverage dimension, priority, verdict, confidence, gaps, and smallest correction.

### 4. Coverage Gaps, Diversity, and Review Gates

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

End with exactly one standalone overall verdict line: `OVERALL_VERDICT: SUFFICIENT|PARTIAL|INSUFFICIENT|INCONCLUSIVE`. Choose one enum; scenario-level verdicts, negations, and quotations do not count as the overall conclusion.

## Quality Requirements

- The scenario set answers which risks and acceptance conditions are covered, how each scenario is judged, what is missing, and who reviews it.
- High risks are not hidden behind happy paths or low-value scenarios.
- Each oracle hook can be re-checked by a third party without the implementation proving itself.
- A third party can reproduce the verdict through risk, scenario, oracle, gap, and review.
- Scenarios are not executable tests, execution results, coverage evidence, or release approval.
