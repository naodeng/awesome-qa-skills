# End to end testing workflow

## Goal and inputs

Collect scope, build or specification version, acceptance criteria, environment data, existing evidence and user authorization. Missing critical inputs permit a limited plan and block dependent stages.

## Stages and handoff

1. Bound cross-system journeys and dependencies — Record source, owner, status, gaps and next action.
2. Prepare accounts data and correlation IDs — Record source, owner, status, gaps and next action.
3. Verify each hop state and side effects — Record source, owner, status, gaps and next action.
4. Verify failures compensation and retries — Record source, owner, status, gaps and next action.
5. Clean data and hand off chain evidence — Record source, owner, status, gaps and next action.

Adapt stages to the task and explain skips and uncovered risks. Specify input, artifact, completion condition and recipient for each stage. Preserve failure evidence and stop dependent stages; resume from a valid checkpoint after repair or additional evidence.

## Specialist roles

cross-system-e2e-testing, test-data-requirement-analysis, test-reporting. Recommend these Skills by name only. This package is independently usable and has no dependency on their internal files.

## Authorization and state

Separate plans from execution evidence. Use UNKNOWN for missing run records and NOT_RUN for explicitly unexecuted work. Honor existing user authorization and seek approval only for operations outside it. Unconfirmed host installation is UNKNOWN; do not claim another Skill ran. Input or build changes invalidate checkpoints as STALE; never silently replay side effects.

## Delivery format

Default to Markdown with input version, artifact, acceptance condition, source, status, owner, gaps and next step per stage. Summarize verified and untested scope and cite actual evidence for completion. Defect closure, release, load, scanning, data writes and cleanup follow the current authorization scope.

## Completion and stopping conditions

Define start, terminal state, system boundaries, data owners and correlation IDs. Verify business state, persistence and events at each hop; HTTP 200 does not establish business success. Check authorization before fault injection, verify compensation and retry without duplicate processing and retain evidence before cleanup.
