# AI Feedback Loop Design Prompt

Design or review the loop from feedback signal to fix, verification, and closure, covering capture, triage, fix, verification, closure, owners, latency, and poisoning controls; do not auto-train, collect unauthorized data, or claim effects.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on feedback sources, authorization, deduplication rules, labeling specification, versions, triage rules, owners, loop states, latency definitions, and available evidence.

## What to Do

1. Restate the loop goal, scope, feedback sources, authorization boundary, and versions.
2. Build a source → deduplication → triage → fix → verification → closure map with an owner, latency target, and evidence per stage.
3. Check whether unverified feedback is isolated from golden labels, training data, and release conclusions.
4. Check verification evidence, regression samples, closure and reopen conditions, and poisoning controls.
5. Return the `AFL-##` verdict, evidence, gaps, and minimum corrections; do not collect unauthorized data, auto-train, or claim effects.

## Execution Rules

- Design or review the loop only; do not collect unauthorized feedback, auto-train or fine-tune, edit labels, or claim effects or release.
- Unverified feedback cannot become a golden label, training sample, or effect evidence; mark it as a candidate.
- Items without independent verification evidence cannot be marked verified or closed.
- Feedback poisoning, unknown sources, malicious injection, and bulk spam must be isolated, evidenced, and escalated to human review.
- Missing sources, authorization, deduplication rules, labeling specification, or versions caps the result at `PARTIAL` or `INCONCLUSIVE`.
- Never invent feedback counts, latency, owners, SLAs, deduplication results, or verification evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Capture: sources (user feedback, support, evaluation failures, production incidents, telemetry), sampling bias, duplicates and noise, authorization and masking, version tagging.
2. Triage: deduplication key, merge rules, severity and impact, reproducibility, owning domain, candidate versus verified separation.
3. Fix: owner, priority, change scope, dependencies, rollback; a fix is not a closure.
4. Verification: independent oracle, control, reproduction steps, regression samples, verification evidence; only verification permits closure.
5. Closure: closure conditions, reviewer, reopen conditions, duplicate merge, latency statistics.
6. Ownership and latency: per-stage owner and SLA, capture delay, triage latency, fix latency, verification latency, closure latency, escalation on breach.
7. Poisoning controls: source authentication, source reputation, injected feedback, label contamination, bulk spam, quarantine area, human review.
8. Privacy and authorization: minimum necessary, masking, retention period, reuse authorization; unauthorized data must not enter the loop.
9. Verdict: all five stages complete, owners and SLAs explicit, unverified feedback isolated, independent verification and closure conditions present, poisoning controls effective → `SOUND`; fixable gaps → `PARTIAL`; unverified feedback in golden labels or training, closure without verification, no poisoning control, unauthorized collection → `UNSOUND`; insufficient critical information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Feedback sources, authorization, deduplication rules, labeling specification, versions
- Source → deduplication → triage → fix → verification → closure map
- Owner, SLA, and latency definition per stage
- Unverified-feedback isolation and the golden-label gate
- Verification evidence, regression samples, closure and reopen conditions
- Poisoning, privacy, and unauthorized-collection handling
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `AFL-##` Feedback Loop Design Finding Contract

Each entry includes at least: finding ID, feedback source and authorization, deduplication key, labeling and review, loop stage, owner, latency/SLA, fix and rollback, verification evidence, closure conditions, poisoning/privacy handling, verdict, confidence, gaps, and minimum corrections.

### 4. Poisoning, Privacy, and Authorization Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The loop design answers whether every item is traceable, verifiable, and time-bound from creation to closure.
- Collection, fix, or closure is not written as a model-effect conclusion or release approval.
- Unverified labels, closure without verification, poisoning, and unauthorized collection are explicit.
- A third party can re-check the conclusion against source → triage → fix → verification → closure.
