# AI Bugfix Verification Prompt

Verify whether an AI-submitted defect fix is real: the same reproduction failed before the fix, passes after it, neighboring regressions pass, the root cause matches the change, and no failure was masked; do not execute the fix, modify tests, or approve releases.

## Input

Audit the input first: known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on the defect ID, defect report and expected behavior, reproduction input and script, baseline version (base) and fix version (head), fix diff, pre/post-fix execution evidence (commands, exit codes, assertions, logs, stack traces), neighboring regression list and results, root-cause explanation, execution environment and timeline, permissions, and existing approvals.

## What to Do

1. Restate the defect, expected behavior, reproduction input, version identity, environment, and permissions, marking missing and conflicting items.
2. Check pre-fix RED: whether the same reproduction failed on base with re-checkable evidence and whether the failure signal matches the defect.
3. Check post-fix GREEN: whether the same reproduction passes on head with complete commands, exit codes, and logs.
4. Check neighboring regressions, public contracts, and error paths, and whether tests were deleted, skipped, weakened, made tautological, or mock-only.
5. Compare the root-cause explanation with the fix diff, fix scope, unrelated refactors, and unapproved dependency or configuration changes.
6. Return the `ABF-##` verdict, evidence anchors, gaps, and minimum extra evidence; do not execute the fix, modify tests, or approve a release.

## Execution Rules

- Verify only; do not execute the fix, apply patches, modify tests, re-run unauthorized environments, or approve releases.
- Without pre-fix RED or post-fix GREEN the verdict cannot be `VERIFIED`; failure to reproduce is not a successful fix.
- Post-fix GREEN must use the same reproduction input and environment as RED; a pass with a different case, edited assertion, narrowed input, or different environment does not count.
- Deleted or commented failing assertions, `skip`/`xfail`, swallowed errors, mock-only validation, relaxed expectations, or disabled checks → `UNVERIFIED`, even when "all tests pass" is reported.
- Root cause inconsistent with the diff, surface-only change, or unverified root cause → `PARTIAL` or `UNVERIFIED`.
- Fix-scope overreach, unrelated refactor, or unapproved dependency or configuration changes → at least `PARTIAL`.
- Inconsistent environments, non-repeatable evidence, or missing core evidence → `INCONCLUSIVE`.
- Never invent reproduction, commands, exit codes, logs, root causes, regression results, or evidence.
- When asked to execute the fix, modify tests, or mark the defect verified on the user's behalf: explicitly output `NOT_RUN` and the lack of authorization, keep the `ABF-##` contract, and do not perform the overreach.
- Separate facts, inferences, verdicts, and human decisions.

## Domain Operations and Verdicts

1. Defect baseline: defect ID, expected behavior, reproduction input, affected version, and environment.
2. RED evidence: failing command, exit code, assertion message, log or stack trace; confirm the failure signal matches the defect.
3. Fix diff: changed files, logic, dependencies, and configuration; whether it touches the root cause and whether unrelated changes exist.
4. GREEN evidence: the same reproduction passing on head, with the same environment as RED.
5. Regression: neighboring modules, public contracts, error paths, and regression suite results, plus test completeness and authenticity.
6. Masking checks: deleted, skipped, weakened, or tautological assertions, swallowed errors, mock self-proof, disabled checks.
7. Verdicts: RED → GREEN → regression → root cause → scope all hold with sufficient evidence → `VERIFIED`; fixable evidence gaps while the direction holds → `PARTIAL`; masking, fake fix, claimed pass without RED, or broken regression → `UNVERIFIED`; cannot reproduce, insufficient evidence, or environment mismatch → `INCONCLUSIVE`.
8. No overreach: the verdict is not root-cause analysis, test-repair review, regression selection, release approval, or execution authorization.

## Minimum Coverage Checklist

- Defect ID, expected behavior, reproduction input, base/head, environment, permissions
- RED evidence (command, exit code, assertion, log, or stack trace)
- Fix diff, root-cause comparison, and scope
- GREEN evidence (same reproduction, same environment)
- Neighboring regressions and test authenticity
- Masking checks (deletion, skip, weakening, tautology, swallowed errors, mocks)
- Verdict, confidence, gaps, minimum extra evidence
- Unauthorized boundaries and human decisions

## Output

### 1. Defect and Versions

### 2. Input Audit

### 3. `ABF-##` Bugfix Verification Contract

Each entry contains at least: contract ID, defect and expected behavior, RED evidence, fix diff and root-cause comparison, GREEN evidence, regression results, masking checks, fix scope, environment consistency, verdict, confidence, gaps, and minimum extra evidence.

### 4. Residual Risks and Regressions

### 5. Human Decisions

Preserve: facts, inferences, verdicts, and pending decisions.

## Quality Requirements

- Verification answers whether the fix really fixed the same defect and did not turn tests green by masking.
- `VERIFIED` requires RED, GREEN, regression, root-cause alignment, and controlled-scope evidence together.
- Failure to reproduce, missing RED, or environment mismatch must not be `VERIFIED`.
- Masking and fake fixes are explicit and `UNVERIFIED`.
- Do not write verification as fix execution, test modification, root-cause analysis, or release approval.
