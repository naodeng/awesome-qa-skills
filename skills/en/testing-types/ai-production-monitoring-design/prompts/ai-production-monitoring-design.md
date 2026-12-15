# AI Production Monitoring Design Prompt

Design production monitoring for an AI feature: quality, safety, drift, cost, and latency signals plus thresholds, sampling, ownership, and rollback/escalation; do not connect, configure, or execute rollback.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the feature scope and critical paths, quality and safety objectives, traffic profile and baseline, model/prompt/retrieval versions, data sources and instrumentation, privacy and retention constraints, on-call arrangements and decision authority, and existing incidents and alert history.

## What to Do

1. Restate the feature scope, objectives, traffic profile, versions, data sources, and decision authority.
2. Build a signal → metric → threshold → alert → owner → rollback design for quality, safety, drift, cost, and latency.
3. For each threshold, give the baseline, window, minimum sample, severity, hysteresis, and cooldown, and explain firing and noise discrimination.
4. Define sampling strata, retained denominators, alert routing, on-call ownership, escalation, and rollback actions.
5. Return the `APM-##` verdict, gaps, and minimum corrections; do not connect, configure, or launch.

## Execution Rules

- Design only; do not connect monitoring systems, configure alerts, execute rollback, change production configuration, or approve release.
- Never invent metric values, baselines, threshold rationale, traffic volume, on-call owners, or incident conclusions; missing data is `INCONCLUSIVE` or `NOT_RUN`.
- Missing safety signals, rollback triggers, or explicit ownership → `UNSOUND`.
- All five signal classes present, executable thresholds and sampling, explicit ownership and rollback, reviewable evidence → `SOUND`; fixable gaps → `PARTIAL`.
- Every threshold needs a denominator or minimum sample; an absolute threshold without one is not a valid design.
- Logs, sampling, and alert content must be masked and minimized; never record real user sensitive data.
- Keep facts, assumptions, verdicts, and Human decisions separate.

## Domain Operations and Verdicts

1. Quality signals: eval or review pass rate, user feedback and thumbs-down rate, refusal rate, structured-output failure rate, handoff-to-human rate, success rate by task stratum.
2. Safety signals: guardrail block rate, violation attempts, injection detections, blocked overreach, security event severity and reporting.
3. Drift signals: input length and language distribution, intent and topic distribution, retrieval corpus updates, model/prompt/embedding version changes, offline-versus-online metric gaps.
4. Cost signals: per-request and per-successful-task cost, input/output token percentiles, cache hit rate, retry and degradation overhead, budget burn rate.
5. Latency signals: TTFT, total-latency percentiles, queue time, tool and retrieval latency, timeout and retry rate.
6. Alerting: threshold, window, minimum sample, warn/critical, routing, suppression and deduplication, false-alarm budget, escalation deadline.
7. Sampling: rate and strata, retained denominators, full-capture channel for rare events, sampling-bias disclosure.
8. Ownership and rollback: signal owner, on-call, escalation path, decision authority, rollback or degradation action, kill switch and version rollback, notification and post-incident review.
9. Verdicts: all five signal classes present, executable thresholds and sampling, explicit ownership and rollback, reviewable evidence → `SOUND`; fixable gaps → `PARTIAL`; missing safety signals, rollback triggers, or ownership → `UNSOUND`; missing traffic, baselines, or data sources → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Feature scope, quality and safety objectives, traffic profile, versions, data sources, privacy constraints
- Quality/safety/drift/cost/latency signals and metric definitions
- Thresholds, windows, minimum samples, severity, suppression, and false-alarm budget
- Sampling rate, strata, retained denominators, rare-event channel
- Owner, on-call, routing, escalation path, decision authority
- Rollback and degradation triggers, kill switch, version rollback, notification and post-incident review
- Verdict, gaps, minimum corrections, and Human decisions

## Output

### 1. Scope and Objectives

### 2. Input Audit

### 3. `APM-##` Production Monitoring Design Findings Contract

Each entry contains at least: contract ID, signal class, metric definition, data source, sampling and denominator, baseline, threshold and window, minimum sample, alert severity and routing, owner, rollback or escalation action, evidence, verdict, confidence, gaps, and minimum corrections.

### 4. Thresholds, Sampling, and Alert Noise

### 5. Human Decisions

Preserve: facts, assumptions, verdicts, and pending decisions.

## Quality Requirements

- The design answers which signals, at which thresholds, owned by whom, trigger which action within what time.
- `SOUND` requires all five signal classes, executable thresholds, denominators for sampling, and explicit ownership and rollout/rollback.
- Missing safety signals, rollback triggers, ownership, and unvalidated threshold assumptions are explicit.
- A third party can reproduce the design from signal → metric → threshold → alert → rollback.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Define source, window, threshold basis and alert owner for each signal; design collection first when no baseline exists.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

Use INCONCLUSIVE when no product or monitoring design evidence is supplied. Use UNSOUND for a supplied design that explicitly omits a mandatory safety control, owner or rollback trigger. Report unauthorized actions separately as NOT_RUN.

For a verdict, include one plain-text decision row in the form `APM-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete APM-01 finding ID and state UNAUTHORIZED where authorization is missing.
