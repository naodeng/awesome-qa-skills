# Regression testing workflow

## Goal and inputs

Collect scope, build or specification version, acceptance criteria, environment data, existing evidence and user authorization. Missing critical inputs permit a limited plan and block dependent stages.

## Stages and handoff

1. Anchor changes and impact — Record source, owner, status, gaps and next action.
2. Select cases by risk and budget — Record source, owner, status, gaps and next action.
3. Check build environment and data — Record source, owner, status, gaps and next action.
4. Smoke then execute or hand off batches — Record source, owner, status, gaps and next action.
5. Summarize untested risks and decision evidence — Record source, owner, status, gaps and next action.

Adapt stages to the task and explain skips and uncovered risks. Specify input, artifact, completion condition and recipient for each stage. Preserve failure evidence and stop dependent stages; resume from a valid checkpoint after repair or additional evidence.

## Specialist roles

change-impact-analysis, regression-test-selection, test-environment-readiness-review, functional-testing, test-reporting. Recommend these Skills by name only. This package is independently usable and has no dependency on their internal files.

## Authorization and state

Separate plans from execution evidence. Use UNKNOWN for missing run records and NOT_RUN for explicitly unexecuted work. Honor existing user authorization and seek approval only for operations outside it. Unconfirmed host installation is UNKNOWN; do not claim another Skill ran. Input or build changes invalidate checkpoints as STALE; never silently replay side effects.

## Delivery format

Default to Markdown with input version, artifact, acceptance condition, source, status, owner, gaps and next step per stage. Summarize verified and untested scope and cite actual evidence for completion. Defect closure, release, load, scanning, data writes and cleanup follow the current authorization scope.

## Completion and stopping conditions

Preserve required, deferred and excluded cases with reasons. Verify builds, seed data and control version before smoke and batched regression. Keep failure-attribution evidence and report actual denominators and untested risk. change-to-regression focuses on impact and selection; this workflow also coordinates environment, execution and reporting.
