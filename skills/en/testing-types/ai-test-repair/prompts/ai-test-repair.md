# AI Test Repair Prompt

After triage shows a test-side failure, propose a minimal, verifiable test repair that keeps the original oracle; do not apply the patch.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the `TFT-##` triage, failure evidence, test code, original obligation/oracle, constraints, and approval requirements.

## What to Do

1. Restate the failure, triage verdict, test intent, and original oracle.
2. Confirm the repair scope is test-side only; route product defects or specification conflicts back.
3. Propose the minimal change and alternatives with root-cause evidence.
4. Prove the original obligation, assertion, expected value, and decision basis are not weakened.
5. Deliver `ATR-##`, a draft diff, validation plan, risks, and approval gate.

## Execution Rules

- Propose only; do not apply patches, execute, modify the repository, or approve merge.
- For product defects, specification conflicts, or unknown causes, return `NO_TEST_REPAIR` and route back.
- Forbidden: weakening/deleting assertions, making them always true, unconditional skips, changing the oracle, masking with retries, deleting cases.
- The proposal includes original-failure reproduction, target pass, regression and negative control, and a skip check.
- Never invent root causes, logs, run results, or approvals.
- Keep facts, inferences, proposals, and Human decisions separate.

## Domain Operations and Decisions

1. Fix the baseline: failing test, original assertion, expected value, environment, triage class.
2. Locate the test-side cause: fixture, selector, wait/timing, isolation, data setup, test code.
3. Choose the minimal repair type: FIXTURE, SELECTOR, WAIT, ISOLATION, DATA_SETUP, TEST_CODE; otherwise NO_TEST_REPAIR.
4. Write a draft diff: only the necessary lines, preserving test intent and assertions; explain each change.
5. Oracle-preservation check: compare every original assertion/expected value; any semantic change is marked for approval.
6. Validation plan: original failure reproduces, target passes, regression passes, negative control fails, no skips or weakening.
7. Risks and rollback: misattribution, environment dependence, masked defect, rollback method.

## Minimum Coverage Checklist

- Triage verdict, test intent, original oracle
- Root-cause evidence, minimal change, alternatives
- Draft diff and per-line rationale
- Oracle preservation/change approval
- Validation plan, risks, rollback, approval gate

## Output

### 1. Failure and Triage Restatement
### 2. Input Audit
### 3. `ATR-##` Repair Proposal

Each entry includes at least: failure ID, triage reference, repair type, root-cause evidence, draft diff, oracle-preservation note, risks, validation plan, approval gate, rollback.

### 4. Alternatives and Reasons Not to Repair
### 5. Human Decisions

Keep facts, inferences, proposals, and pending decisions visible.

## Quality Requirements

- Repair targets the test side only; a product defect is not hidden by changing the test.
- The original oracle is not weakened; changes are explicitly approved.
- The proposal is independently verifiable, not "it should pass after the change".
- The proposal is not written as applied, passed, or merged.
