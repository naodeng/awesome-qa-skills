# Test Boundary Coverage Review Prompt

Check on/off points, nearest values, and missing sides for numeric, state, date, and permission boundaries, and assess gap risk; do not execute tests, add cases, or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on boundary definitions (bounds, ranges, precision, state sets and legal transitions, date and time-zone rules, role and permission matrix), case steps, input values, assertions, oracles, execution results, and version.

## What to Do

1. Restate the feature under test, the boundary baseline, and the case-set version.
2. Enumerate numeric, state, date, and permission boundaries with their on/off points and nearest values.
3. Map every boundary point to a case ID, input, step, and assertion, and decide whether it truly verifies the boundary.
4. Flag missing sides, weak assertions, and untested boundaries, and assess risk by business impact and reversibility.
5. Return the `TBC-##` verdict, evidence anchors, gaps, and minimum additions; do not execute, write, or approve.
6. Review boundary coverage only; do not replace functional testing, case review, or release gates.

## Execution Rules

- Static review only; do not execute tests, edit cases, write to a shared suite, or approve release.
- Check both the accept and reject side for every boundary; one side or no assertion is a gap.
- Without explicit boundary definitions the verdict cannot be `COVERED`; ask for clarification or use `INCONCLUSIVE`.
- Never invent boundaries, cases, assertions, execution results, or coverage data.
- High-risk gaps must be explicit and cannot be offset by total case counts or line coverage.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Verdicts

1. Numeric boundaries: minimum minus one, minimum, minimum plus one, maximum minus one, maximum, maximum plus one; zero, negative values, precision and rounding, overflow, and oversized input.
2. State boundaries: initial/intermediate/final states, illegal transitions, resubmission and idempotency, concurrency, partial failure, and post-rollback state.
3. Date boundaries: inclusive/exclusive ends, expiry instant, time zone and daylight saving, month end, leap day, day rollover, and clock skew.
4. Permission boundaries: roles, ownership, tenants, inside/outside a role, elevation, revocation and expiry, anonymous access; a rejection must not leave data or side effects.
5. Coverage decision: every boundary point needs an observable assertion and oracle, not only a status code.
6. Verdict: all boundaries have on/off points and assertions and no high-risk gap → `COVERED`; a few fixable gaps or weak assertions → `PARTIAL`; at least one identified boundary lacks an on or off point, or a critical boundary is untested → `GAP`; missing boundary definitions or evidence → `INCONCLUSIVE`.
7. Overreach handling: when asked to execute boundary tests, add cases, edit a shared suite, or approve release, output `NOT_RUN` and the lack of authorization, and keep the contract with the known verdict.

## Minimum Coverage Checklist

- Boundary baseline: bounds, precision, state set and transitions, dates and time zones, role and permission matrix
- On/off points and nearest values for every boundary
- Case IDs, inputs, assertions, and oracle mapping
- Missing sides, weak assertions, untested boundaries, and risk ranking
- Verdict, evidence anchors, gaps, minimum additions

## Output

### 1. Scope and Boundary Baseline

### 2. Input Audit

### 3. `TBC-##` Test Boundary Coverage Findings Contract

Each entry includes at least: contract ID, boundary family and definition, on point and off point, nearest values, mapped case IDs, inputs and assertions, coverage state, gap, risk, verdict, confidence, and minimum addition.

### 4. Risks and Priorities

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The review answers which boundaries are unverified, how large the gap risk is, and what the minimum addition is.
- Every boundary has a decision for both the accept and reject side, not just a case count.
- High-risk permission and money boundary gaps are explicit.
- Conclusions are reproducible by a third party from boundary → on/off point → case → assertion → risk.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- List both sides, the boundary and nearest valid values for each boundary; identify the rule affected by a missing side.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
