# release-testing-workflow · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Release and rollback rehearsal

Record candidate build, environment, gates, approver and untested risks. Define thresholds, windows, stop conditions and decision owner per signal. Rehearse pausing rollout, restoring a compatible build, reconciling data, smoke checks, monitoring recovery, communication and retrospective on a timeline. Mark missing restore points or permission as blockers. Do not execute changes.

## Workflow record

1. Freeze the candidate and confirm changes, owners and recovery point.
2. Review smoke, regression, performance and security evidence, listing unrun checks.
3. An authorized owner decides whether to proceed, hold or roll back against agreed gates.
4. Observe rollout stages, reconcile recovery windows and data consistency, then review incidents.

Example entry · Build R1 / error threshold unset / approver missing / hold
