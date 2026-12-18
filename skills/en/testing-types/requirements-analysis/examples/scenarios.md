# requirements-analysis scenarios

Static inputs and output excerpts. No runtime execution.

## Defined rule

R1 Owner only. Persist integers 1–10. Reject others without mutation.

R1 → TP1. Verify owner updates persist 1 and 10. Reject 0 and 11 without changing the original. R1 settles the scoped rule.

## Missing details

R2 Order timeout allows retry. Duplicate handling unspecified.

R2 → TP2. Retry is allowed. Reuse of the order ID is an assumption. Ask the owner for the final order count and lookup evidence after replay.

## Version and role

R3 v1 uses R1 for owners only. v2 also prohibits edits while locked. Rejection retains 2.

R3 → TP3. Check permission and quantity constraints separately. v2 adds a lock, so regress the v1 unlocked path. For a locked non-owner assert unchanged quantity only and clarify error precedence.

## Standalone export sample

[Above maximum](handoff.json) covers one AC1 branch. An owner submits 11 from 2 against a maximum of 10. Reject and retain 2.
