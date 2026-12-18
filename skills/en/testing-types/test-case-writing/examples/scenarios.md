# test-case-writing scenarios

Static inputs and output excerpts. No runtime execution.

## Defined rule

R1 Owner only. Persist integers 1–10. Reject others without mutation.

TC1 Save upper bound, P1, Trace=[R1,TP1,SC1], source_role=[direct_input]. Owner submits 10 on an isolated order at 2 and reads back. Expect accepted and stored 10. Restore 2. NOT_RUN.

## Missing details

R2 Order timeout allows retry. Duplicate handling unspecified.

TC2 Timeout retry draft, P0, Trace=[R2], source_role=[direct_input]. After order timeout retry once. Expect submission allowed. Final count is unknown, so the consistency check is pending. NOT_RUN.

## Version and role

R3 v1 uses R1 for owners only. v2 also prohibits edits while locked. Rejection retains 2.

TC3 Lock denial, P0, Trace=[R3,TP3,SC3], source_role=[direct_input]. Owner submits 5 on a locked order at 2 and reads back. Expect rejection and stored 2. Separate from unlocked success. NOT_RUN.

## Standalone export sample

[Above maximum](handoff.json) covers one AC1 branch. An owner submits 11 from 2 against a maximum of 10. Reject and retain 2.
