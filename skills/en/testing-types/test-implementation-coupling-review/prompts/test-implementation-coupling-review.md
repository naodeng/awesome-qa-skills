# Test Implementation Coupling Review Prompt

Review whether tests are bound to private implementation, internal structure, mock interactions, or implementation details; assess brittle assertions and refactor sensitivity; separate behavior verification from structure verification; do not edit code, execute refactors, or approve merges.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on test source and version, contract under test, implementation structure, test-double configuration, assertions, refactor plan or diff, run records, coverage, and known false failures.

## What to Do

1. Restate the review scope, test inventory, contract under test, implementation boundary, and allowed refactor types.
2. Build an assertion or dependency → depended-on element → contract or internal → equivalent-refactor impact → evidence map.
3. Classify each dependency and assertion: public contract or observable behavior versus private symbol, internal call, data structure, log text, or DOM structure.
4. Check whether mocks or stubs sit at real boundaries, verify interactions instead of results, share implementation logic, or always succeed.
5. Check brittle assertions and refactor sensitivity: exact snapshots, strings or times or IDs, selectors, sleeps, overly strict exceptions, exact float equality.
6. Return the `TIC-##` verdict, coupling points, evidence, refactor risk, and minimum decoupling advice; do not edit tests or code or approve a merge.

## Execution Rules

- Review only; do not edit tests or production code, execute tests or refactors, or approve a merge or release.
- A test that a behavior-equivalent refactor breaks cannot be `DECOUPLED`.
- Every coupling conclusion needs an assertion, dependency reference, mock configuration, refactor diff, or run evidence; naming guesses are insufficient.
- Using a mock is not coupling by itself; the test is whether it sits at a real boundary and asserts observable results.
- When test code, contract, or implementation information is missing, return `INCONCLUSIVE`; never default to `DECOUPLED`.
- Never invent dependencies, refactor results, run records, or test intent; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Contract surface: public API or protocol, business rules, observable output, state and side effects, error contract.
2. Internal surface: private methods or fields, internal classes and module layout, call order or counts, SQL and query shape, log text, cache keys, DOM structure and style classes, framework internals.
3. Mocks and stubs: whether they sit at an external boundary, verify interaction counts or order, return implementation-derived values, always succeed, or bypass real integration.
4. Brittle assertions: whole-page or whole-object snapshots, exact strings or times or IDs or floats, overly narrow selectors, sleeps, overly strict exception types and messages, log assertions.
5. Refactor sensitivity: renaming, extraction, moving, algorithm replacement, batch merging, dependency upgrades; use refactor evidence when available, otherwise infer from dependency structure and state confidence.
6. Behavior versus structure: whether assertions express caller- or user-observable results; whether test names describe behavior rather than implementation steps; whether failure messages point to behavior.
7. Verdict: assertions and dependencies on the contract, mocks only at real boundaries, and equivalent refactors keep tests passing with evidence → `DECOUPLED`; mostly behavior-based with a few fixable internal dependencies → `PARTIAL`; tests depend on private implementation or internal structure or mock interactions and equivalent refactors break them → `COUPLED`; missing test, contract, or implementation information → `INCONCLUSIVE`.
8. No overreach: do not edit tests, refactor production, execute tests, or approve merges or releases.

## Minimum Coverage Checklist

- Review scope, test inventory, contract under test, allowed refactors
- Assertion and dependency inventory with contract or internal classification
- Mock or stub location, interaction assertions, and return-value source
- Brittle assertions and implementation-detail snapshots
- Equivalent-refactor scenarios and false-failure evidence
- Verdict, confidence, coupling points, gaps, minimum decoupling advice
- `NOT_RUN` and Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `TIC-##` Test Implementation Coupling Review Finding Contract

Each entry includes at least: finding ID, test or file, assertion or dependency, depended-on element, contract or internal, mock strategy, brittle assertion, equivalent-refactor impact, evidence, verdict, confidence, coupling points, and minimum decoupling advice.

### 4. Refactor Sensitivity and False-Failure Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "do these tests bind to behavior or implementation, and will an equivalent refactor cause false failures".
- Do not write passing tests, mock use, or naming conventions as decoupling.
- Private implementation dependencies, mock interaction assertions, implementation-detail snapshots, and refactor sensitivity are explicit.
- Conclusions are reproducible by a third party from assertion → dependency → contract or internal → refactor impact.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Separate public behavior assertions from private-call assertions; flag tests that fail solely on refactoring as coupling risks.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
