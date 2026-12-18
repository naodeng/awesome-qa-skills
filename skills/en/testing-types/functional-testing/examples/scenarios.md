# functional-testing scenarios

Static inputs and output excerpts. No runtime execution.

## Defined rule

R1 Owner only. Persist integers 1–10. Reject others without mutation.

SC1 → R1/TP1, P1. Owner changes 2 to 10 and reads back 10. Reset to 2 and submit 11. Verify rejection and read back 2.

## Missing details

R2 Order timeout allows retry. Duplicate handling unspecified.

SC2 → R2, P0. Retry after timeout and observe whether resubmission is available. Capture order IDs and count. Duplicate-order criteria remain open.

## Version and role

R3 v1 uses R1 for owners only. v2 also prohibits edits while locked. Rejection retains 2.

SC3 → R3/TP3, P0. Owner submits 5 on a locked order at 2. Verify rejection and read back 2. Separately cover unlocked non-owner denial and unlocked owner success.

## Standalone export sample

[Above maximum](handoff.json) covers one AC1 branch. An owner submits 11 from 2 against a maximum of 10. Reject and retain 2.
