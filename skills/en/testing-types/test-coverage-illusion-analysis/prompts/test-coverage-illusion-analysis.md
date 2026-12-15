# Test Coverage Illusion Analysis Prompt

Assess whether line, branch, function, or statement coverage corresponds to real behavioral verification and discrimination, and expose coverage that executed code without verifying it; do not execute tests or mutation.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the coverage report and its version, commit, environment, metric definition, and exclusions; test source and assertions; mock boundaries; unreachable or generated-code notes; mutation or fault-injection evidence; run records; and requirement or risk mapping.

## What to Do

1. Restate the goal, module under test, version, coverage metric, success criteria, and unauthorized actions in one sentence.
2. Build a covered unit → behavior or test obligation → assertion → discrimination evidence → coverage conclusion map and mark missing entries.
3. Check whether the coverage data belongs to the current commit, environment, complete suite, and declared metric, and whether exclusions and merges are justified.
4. Check assertion strength, absent and weak assertions, and unreachable, dead, generated, or mocked real-dependency paths.
5. Check mutation or equivalent negative evidence and false-green sources such as skips, retries, and stale reports; verify requirement and risk mapping.
6. Return the `TCI-##` verdict, evidence references, gaps, and minimum corrections; do not execute tests or mutation, edit tests, or approve a release.

## Execution Rules

- Review statically or from evidence only; do not execute tests, mutation, or fault injection, edit tests or production code, or approve a release or gate.
- A coverage number proves only that code executed; absent or weak assertions and unreachable-path-only coverage cannot be `REAL`.
- Without mutation or equivalent negative evidence for critical paths, coverage alone cannot support `REAL`; without discrimination evidence the verdict is `PARTIAL` at best.
- Mocked real dependencies, coverage of the test doubles themselves, generated code, and dead code must be disclosed separately and cannot count as behavioral verification.
- Skips, subset-only runs, retry passes, report merging, stale reports, and import-time hits must be explicitly downgraded.
- Never invent coverage, assertions, mutation results, run records, or exclusions; with insufficient evidence use `INCONCLUSIVE`.
- Keep facts, inferences, verdicts, and Human decisions separate; output `NOT_RUN` when refusing overreach.

## Domain Operations and Decisions

1. Coverage metric: definitions of line, branch, function, statement, and condition coverage; report version, commit, environment, exclusions, and merge method.
2. Behavior mapping: whether covered code maps to requirements, risks, or test obligations; getters, configuration, logging, exception fallbacks, and generated code mistaken for business behavior.
3. Assertion strength: absent assertions, tautologies, status-code-only or exception-only checks, mock-call assertions, snapshots, overly broad matchers, and implementation-detail assertions.
4. Unreachable and mocked paths: dead code, defensive branches, and generated code inflating the denominator; integration behavior bypassed by mocking real dependencies; coverage of the doubles themselves.
5. Mutation evidence: mutation score, surviving mutants, fault injection, or negative controls; whether discrimination evidence covers high-risk modules.
6. False-green sources: skips, subset runs, retry passes, report merging, stale reports, import-time hits, test selection, and exclusions.
7. Requirements and risk: whether high coverage corresponds to high-risk obligations; list unmapped coverage and uncovered obligations.
8. Verdict: coverage matches the current version, maps to obligations, assertions discriminate, unreachable and mocked paths are explained, critical paths have mutation or negative evidence, and no false green → `REAL`; genuine coverage with fixable gaps → `PARTIAL`; high coverage with absent or weak assertions, mock-only or unreachable-path coverage, skips, stale reports, or surviving mutants showing no discrimination → `ILLUSORY`; missing report, test behavior, or evidence version → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Coverage report, version, commit, environment, metric, and exclusions
- Covered unit → behavior or obligation → assertion → discrimination evidence map
- Absent and weak assertions, unreachable code, dead code, and generated code
- Mocked real dependencies and coverage of test doubles
- Mutation, fault injection, or equivalent negative evidence
- Skips, subset runs, retries, stale reports, and merge risks
- Verdict, confidence, gaps, minimum corrections, and `NOT_RUN` boundary

## Output

### 1. Goal and Scope

State the module under test, version, coverage metric, inclusions and exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, recency, and evidence quality.

### 3. `TCI-##` Test Coverage Illusion Analysis Finding Contract

Each entry includes at least: finding ID, covered unit and metric, corresponding behavior or test obligation, assertion strength, unreachable or mocked paths, discrimination evidence, false-green risk, coverage conclusion, verdict, confidence, gaps, and minimum correction.

### 4. Coverage and Discrimination Evidence

For each module, record coverage, executed-but-unasserted code, asserted-but-undiscriminated behavior, unreachable or mocked paths, mutation or negative-control results, and report scope that cannot be reproduced.

### 5. Human Decisions

List only the items that need Human confirmation, authorization, risk acceptance, or scope adjustment.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "what does this coverage number prove, and what does it miss".
- Line coverage, branch coverage, or test count is not written as verified behavior.
- Weak assertions, unreachable paths, mock bypasses, and missing mutation evidence are explicit.
- A third party can reproduce the conclusion through covered unit → behavior → assertion → discrimination evidence.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map covered branches to behavior assertions; flag coverage illusion when only execution counts exist without discriminating assertions.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
