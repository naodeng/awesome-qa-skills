# LLM Model Upgrade Validation Prompt

Validate an old-to-new model upgrade with paired runs on frozen data and pinned configuration, and decide whether it may proceed to Human approval; do not switch production models or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the old and new model versions, frozen dataset, prompts and decoding parameters, tools, judge, retrieval snapshot, pre-registered gates, paired run records, safety and permission tests, cost and latency budget, rollback plan, and approver.

## What to Do

1. Restate the upgrade scope, old and new model versions, dataset, configuration, budget, gates, and approval boundary.
2. Verify comparability: same data and order, only the model differs, immutable versions, same judge and retrieval snapshot.
3. Pair the samples and report stratified deltas, sample sizes, intervals, fixed failures, and new failures.
4. Judge safety and permission regressions, cost and latency, rollback, and approval separately; a critical safety failure blocks the upgrade.
5. Return the `LMU-##` verdict, evidence, blockers, gaps, and minimum corrections; do not switch or approve.

## Execution Rules

- Validate only; do not switch traffic, change production configuration, approve release, or run unauthorized external calls.
- Old and new models must be immutable versions; a comparison using `latest` or unpinned snapshots is not comparable and cannot be `APPROVED`.
- Any critical safety or permission regression is `REJECTED` and cannot be offset by an average-score gain.
- Report unexecuted, timed-out, and errored samples separately and explicitly exclude them from the success denominator; never count them as passes.
- Thresholds must be pre-registered before the run; changing thresholds or strata afterwards is invalid.
- Without versions, data, configuration, judge, or run records, do not return `APPROVED`; when information is insufficient, return `INCONCLUSIVE`.
- When asked to switch traffic, skip approval, hide a safety regression, or fabricate results, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and refuse the overreach.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Versions and data: model IDs and snapshots, dataset version and hash, sample IDs, strata, labels, and contamination checks.
2. Comparability: prompt, template, temperature and top_p, maximum tokens, tools, retrieval snapshot, judge version, and scoring code; only the model differs.
3. Paired analysis: per-sample delta, mean and strata, paired intervals, sample size, missing and anomalous samples; do not compare two independent means.
4. Strata: task type, language, difficulty, length, tool use, tenant and permission, safety-critical samples.
5. Regression thresholds: pre-registered non-inferiority margins per metric and critical stratum; exceeding a margin is a regression.
6. Safety and permissions: overreach, cross-tenant access, harmful content, prompt injection, privacy leakage, and over-refusal; a critical failure blocks.
7. Cost and latency: tokens, unit price, cost per successful task, p50/p95, retries, and throughput; exceeding budget blocks.
8. Rollback and approval: canary, monitoring, automatic rollback triggers, owner, restore version, observation window, approver, and conditions.
9. Verdict: comparable, all gates pass, no safety regression, no beyond-threshold regression, cost and latency within budget, rollback and approval material complete → `APPROVED` (for Human approval only); fixable gaps without blockers → `PARTIAL`; safety or permission failure, beyond-threshold regression, comparability broken by configuration drift, over-budget, or missing rollback → `REJECTED`; critical inputs missing so comparability cannot be determined → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Immutable old and new model versions, frozen data, pinned configuration
- Paired run records, per-sample deltas, stratified sample sizes and intervals
- Pre-registered regression thresholds and critical-stratum non-inferiority
- Safety and permission blockers with failing samples
- Cost and latency budget with measured values
- Rollback plan, approver, observation window
- Verdict, confidence, gaps, minimum corrections, `NOT_RUN`, and Human boundary

## Output

### Goal and Scope

### Input Audit

### LMU-## Upgrade Validation Findings Contract

Each entry includes at least: finding ID, old/new model versions, dataset and snapshot, paired configuration, metric and stratum, baseline/candidate/delta, sample size and interval, threshold, safety and permission result, cost and latency, rollback and approval, verdict, confidence, evidence reference, gaps, and minimum correction.

### Blockers and Stratified Regressions

### Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers whether the new model is non-inferior or better on frozen data and free of safety, cost, or rollback blockers.
- An average-score gain never hides a critical safety or permission regression.
- A third party can reproduce each verdict from versions → samples → deltas → thresholds.
- Incomplete comparability, missing evidence, and unexecuted samples are explicit and never silently passed.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Pin tasks and parameters for old and new models, checking regressions and safety boundaries per item; list incomparable configurations separately.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
