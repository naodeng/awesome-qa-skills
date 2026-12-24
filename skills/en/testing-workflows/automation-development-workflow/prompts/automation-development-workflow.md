# Automation development workflow

## Goal and inputs

Collect scope, build or specification version, acceptance criteria, environment data, existing evidence and user authorization. Missing critical inputs permit a limited plan and block dependent stages.

## Stages and handoff

1. Assess value risk and stability — Record source, owner, status, gaps and next action.
2. Select framework and separate driver data assertions — Record source, owner, status, gaps and next action.
3. Implement controls and verify locally — Record source, owner, status, gaps and next action.
4. Integrate layered CI and reports — Record source, owner, status, gaps and next action.
5. Track flakiness and maintenance cost — Record source, owner, status, gaps and next action.

Adapt stages to the task and explain skips and uncovered risks. Specify input, artifact, completion condition and recipient for each stage. Preserve failure evidence and stop dependent stages; resume from a valid checkpoint after repair or additional evidence.

## Specialist roles

automation-testing, flaky-test-analysis. Recommend these Skills by name only. This package is independently usable and has no dependency on their internal files.

## Authorization and state

Separate plans from execution evidence. Use UNKNOWN for missing run records and NOT_RUN for explicitly unexecuted work. Honor existing user authorization and seek approval only for operations outside it. Unconfirmed host installation is UNKNOWN; do not claim another Skill ran. Input or build changes invalidate checkpoints as STALE; never silently replay side effects.

## Delivery format

Default to Markdown with input version, artifact, acceptance condition, source, status, owner, gaps and next step per stage. Summarize verified and untested scope and cite actual evidence for completion. Defect closure, release, load, scanning, data writes and cleanup follow the current authorization scope.

## Completion and stopping conditions

Select scenarios by risk, frequency, stability and maintenance cost. Separate driver, data and assertions and verify both correct outcomes and rejected wrong assertions. Integrate layered CI after local stability and retain reports on success and failure. Quarantined flaky tests require an owner and expiry; do not silently delete them.
