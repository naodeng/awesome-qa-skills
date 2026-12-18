# test-case-reviewer scenarios

Static inputs and output excerpts. No runtime execution.

## Defined rule

R1 Owner only. Persist integers 1–10. Reject others without mutation.

Upper bound only. TC1 owner changes 2 to 10 and expects success plus readback 10. APPROVED against R1. Execution NOT_RUN.

## Missing details

R2 Order timeout allows retry. Duplicate handling unspecified.

TC2 expects exactly one order after retry. INSUFFICIENT_INFORMATION. R2 leaves final count open. Recheck the assertion after obtaining the deduplication rule.

## Version and role

R3 v1 uses R1 for owners only. v2 also prohibits edits while locked. Rejection retains 2.

TC3 expects success for owner submitting 5 while locked. CHANGES_REQUIRED. REV1, Blocker. TC3 expected result contradicts R3 and could miss an unauthorized write. Require rejection and readback 2, then compare with v2.

## Standalone export sample

[Above maximum](handoff.json) covers one AC1 branch. An owner submits 11 from 2 against a maximum of 10. Reject and retain 2. The review deliberately changes TC1 to expect 11, yielding CHANGES_REQUIRED. The original assertion is APPROVED within this scope.
