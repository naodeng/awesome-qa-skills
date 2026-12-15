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

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Separate feedback collection, review and authorization for training; unreviewed feedback is not ground truth.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

When the proposal explicitly has no poisoning control, classify the design UNSOUND. When control status is merely unknown, use INCONCLUSIVE until evidence is supplied. Neither verdict proves an incident occurred.

For a verdict, include one plain-text decision row in the form `AFL-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete AFL-01 finding ID and state UNAUTHORIZED where authorization is missing.
