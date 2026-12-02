# Test Mock Effectiveness Analysis Prompt

Assess whether test doubles faithfully stand in for real dependencies and whether they hide real failures, covering fidelity, contract drift, over-mocking, behavior-versus-implementation assertions, and failure detectability; read-only, no mock or code edits.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the system under test and version, the real dependency contract and version, mock types and configuration, assertions, fault-injection or run records, environment, and data.

## What to Do

1. Restate the system under test, scope, real dependency contract, mock inventory, and versions.
2. Build a mock → real dependency behavior → contract surface → assertion → failure detectability → evidence map.
3. Check fidelity: return shapes, error codes and exceptions, timeouts and retries, nulls and boundaries, state and side effects.
4. Check contract drift and over-mocking: whether mocks follow the real contract and whether own code is mocked or integration can never fail.
5. Check whether assertions are behavior or implementation oriented, and whether the test fails when the real dependency fails.
6. Return the `TME-##` verdict, evidence, blind spots, and minimum corrections; do not edit mocks or code or call real services.

## Execution Rules

- Read-only analysis only; do not edit mocks, tests, or production code, and do not call real external services.
- Every mock conclusion needs configuration, contract, assertion, or fault-injection evidence; a passing test alone is not proof.
- An always-succeeding double, missing error branch, or an assertion weaker than the failure surface cannot be `EFFECTIVE`.
- A mock at a real external boundary is the premise; mocking own modules or internals is over-mocking.
- When mock configuration, contract, or assertions are missing, return `INCONCLUSIVE`; never default to `EFFECTIVE`.
- Never invent mock behavior, contracts, fault-injection results, or run records; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Fidelity: return shapes, error codes and exceptions, timeouts and retries, nulls and boundaries, state changes and side effects.
2. Contract drift: whether the mock follows real API, schema, enum, or error-semantics changes; mark uncertainty without versions.
3. Over-mocking: doubles for own code, internal modules, databases, or message brokers that never fail.
4. Behavior versus implementation: assertions on observable results rather than call counts, order, or internal arguments.
5. Failure detectability: whether the test fails on dependency errors, timeouts, duplicates, or dirty data.
6. Verdict: real boundary, covered contract surface, detectable failures, evidence → `EFFECTIVE`; fixable blind spots such as uncovered error branches or timeouts → `PARTIAL`; always-succeeding double, own-code mocks, or implementation assertions hiding real failures → `INEFFECTIVE`; missing configuration, contract, or assertion evidence → `INCONCLUSIVE`.
7. No overreach: do not edit mocks or code, call real services, or approve a release.

## Minimum Coverage Checklist

- System under test, real dependency contract and versions
- Mock inventory, types, configuration, and boundary placement
- Contract surface: returns, errors, timeouts, nulls, boundaries, side effects
- Contract drift and over-mocking checks
- Assertion types and failure detectability
- Verdict, confidence, blind spots, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `TME-##` Test Mock Effectiveness Finding Contract

Each entry includes at least: finding ID, test or file, mock or double, real dependency contract, mock behavior and fidelity, contract drift, over-mocking, assertion type, failure detectability, evidence, verdict, confidence, blind spots, and minimum corrections.

### 4. Fault Injection and Blind-Spot Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis answers "do these doubles hide real failures, and will the test fail when the real dependency fails".
- A passing test, a fully configured mock, or clean naming is not `EFFECTIVE`.
- Contract drift, over-mocking, implementation assertions, and always-succeeding doubles are explicit.
- Conclusions are reproducible from mock → contract surface → assertion → fault injection by a third party.
