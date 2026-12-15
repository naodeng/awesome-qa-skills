# Test Oracle Validation Prompt

Validate whether a test oracle is derived from an authoritative requirement or invariant, independent of the implementation under test, able to detect the target fault, and free of false-pass behavior; do not execute tests, edit code, or approve a release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the oracle text and version, requirement clauses or invariants and their versions, behavior under test and observable postconditions, fault model and target defect, source of expected values, run and mutation evidence, and environment limits.

## What to Do

1. Restate the oracle object, scope, requirement or invariant source, behavior under test, and decision purpose.
2. Build a requirement or invariant → oracle → observable result → target fault → evidence map and mark missing mappings.
3. Check authority and independence: whether expected values come from an authoritative clause and whether they are computed by the implementation under test or a same-source helper.
4. Check discrimination: whether mutation or negative evidence shows the oracle fails on the target fault; when it was not run, treat discrimination as unproven.
5. Check false-pass risk, coverage, and ambiguity: tautologies, wide tolerances, status-code-only checks, swallowed exceptions, missing success or failure or boundary or side-effect coverage, and requirement-implementation conflicts.
6. Return the `TOV-##` verdict, evidence citations, gaps, confidence, and minimum corrections; do not execute, edit, or approve.

## Execution Rules

- Validate the oracle only; do not design or rewrite it, execute tests or mutations, edit test or production code, or approve a release or gate.
- Every oracle maps to at least one authoritative clause or explicit invariant; an expected value without a source cannot be `VALID`.
- Expected values must be independent of the implementation under test; a circular oracle, tautological assertion, or swallowed exception cannot be `VALID` and may be `INVALID`.
- Discrimination needs evidence: mutation testing, an independent negative sample, a hand-computed golden value, or an equivalent control; a critical oracle without such evidence is `PARTIAL` at most.
- When requirements and implementation conflict, do not choose the truth; record the conflict and decide `PARTIAL` or `INCONCLUSIVE` based on evidence.
- Never invent requirements, expected values, mutation results, run records, or user intent; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Oracle surface: expected value, postcondition, state assertion, error contract, side effects and idempotency, data invariant.
2. Authority: requirement clauses, acceptance criteria, business rules, state machines, SLAs, frozen golden data; record source, version, and scope.
3. Independence: expected values must not come from the function under test, its internal helpers, or the same faulty implementation; golden values need an independent source and generation record.
4. Discrimination: mutate or inject an equivalent fault for the target defect and require the oracle to fail; use a correct implementation to confirm it does not fail constantly.
5. False pass: tautological assertions, status-code-only or no-exception-only checks, wide tolerances, broad regexes, swallowed exceptions, snapshots updated unconditionally, hard-coded current output.
6. Coverage: success, failure, boundary, null, permission denied, concurrency or retry, and no-side-effect postconditions each have an oracle.
7. Ambiguity and conflict: vague requirements, conflicting clauses, environment differences; record pending decisions and do not choose business truth.
8. Evidence and reproduction: oracle version, requirement version, fault model, mutation tool and run ID, negative sample, control run.
9. Verdict: authoritative and independent, detects the target fault, no false pass, complete coverage and handled ambiguity → `VALID`; fixable gaps → `PARTIAL`; circular oracle, tautology, still passing on the target fault, or contradicting the authoritative clause → `INVALID`; insufficient key input or evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Oracle object, scope, requirement or invariant source and version
- Behavior under test, observable postconditions, fault model
- Expected-value independence and golden-value source
- Mutation or negative discrimination evidence and control run
- False-pass risks and coverage of success, failure, boundary, and side effects
- Ambiguity, conflict, and unverified scope
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `TOV-##` Test Oracle Validation Finding Contract

Each entry includes at least: finding ID, oracle, authoritative source and version, behavior under test, observable postcondition, independence, discrimination evidence, false-pass risk, coverage, ambiguity, verdict, confidence, gaps, and minimum corrections.

### 4. Discrimination and False-Pass Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "on what basis does this oracle decide correctness, and can it detect the target defect".
- Do not write assertion presence, a passing test, or static plausibility as oracle validity.
- Circular oracles, tautological assertions, false passes on the target fault, and missing discrimination evidence are explicit.
- Conclusions are reproducible by a third party from source → independence → discrimination evidence → coverage.
