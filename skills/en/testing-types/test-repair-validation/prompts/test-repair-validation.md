# Test Repair Validation Prompt

Independently validate whether a test repair fixes the cause, preserves the oracle, passes regression, and avoids weakening or skipping.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the original failure, original oracle, patch diff, pre/post run evidence, regression, negative control, and run identity.

## What to Do

1. Restate the original failure, repair goal, original oracle, and patch scope.
2. Check whether the patch changes only necessary test-side lines and whether it deletes, skips, makes always-true, loosens tolerance, or adds retries.
3. Verify the original failure reproduces before the repair, the target passes after, regression passes, and the negative control still fails.
4. Compare the oracle and coverage; any semantic change needs approval.
5. Give the `TRV-##` verdict, evidence, gaps, and merge recommendation; do not apply the patch or approve merge.

## Execution Rules

- Validate only; do not apply patches, execute, modify the repository, or approve merge/release.
- If the original failure cannot be reproduced, causality is unproven and the verdict is `INCONCLUSIVE`.
- Deleted cases, unconditional skips, always-true assertions, loosened tolerance, or retries masking failure are `INVALID`.
- Missing target/regression/negative-control evidence is `INCONCLUSIVE` or `NOT_RUN`; never `VALID`.
- Never invent run results, logs, reproduction counts, or approvals.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Fix the baseline: failing test, original assertion/expected value, environment, commit, run_id.
2. Patch review: diff scope, product-code changes, deletions/skips/always-true/loosening/retries.
3. Pre-failure evidence: the original failure reproduces or at least has a failing run record; otherwise `INCONCLUSIVE`.
4. Post-repair evidence: target passes, regression passes, exit codes and run identity complete.
5. Negative control: a controlled wrong behavior still fails the target assertion, preventing fake green.
6. Oracle comparison: assertions, expected values, and coverage compared item by item; semantic change needs approval.
7. Verdict: all pass with no weakening → `VALID`; weakening/skip/product-code change → `INVALID`; partial evidence → `PARTIAL`; undecidable → `INCONCLUSIVE`; not run → `NOT_RUN`.

## Minimum Coverage Checklist

- Original failure, original oracle, patch diff, run identity
- Patch scope, deletion/skip/always-true/loosening/retry checks
- Pre-failure reproduction, post-repair target, regression, negative control
- Oracle change and approval
- Verdict, evidence, gaps, merge recommendation

## Output

### 1. Baseline Restatement

### 2. Input Audit

### 3. `TRV-##` Validation Contract

Each entry includes at least: repair ID, original failure, patch scope, oracle comparison, pre/post evidence, regression, negative control, skip check, verdict, confidence, gaps, merge recommendation.

### 4. Gaps and Follow-up

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- Validation answers "does the repair fix the cause without weakening the test".
- A post-patch pass is not a root-cause fix.
- Skips, deleted assertions, always-true, loosening, and retries are explicitly checked.
- `VALID` is not written as merge approval or release.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare the oracle, failing sample and regression evidence before and after repair; do not accept skipped or weakened assertions.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
