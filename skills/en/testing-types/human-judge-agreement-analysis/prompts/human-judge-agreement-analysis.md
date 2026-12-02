# Human Judge Agreement Analysis Prompt

Assess human judge agreement, stratified performance, adjudication compliance, evidence sufficiency, and disagreement impact; do not re-label or edit labels.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the rubric version and label definitions, rater qualification and count, sample snapshot and stratification plan, blinding, original labels, metric choice and thresholds, adjudication rules and records, data fingerprint, and existing conclusions.

## What to Do

1. Restate the review target, rubric version, sample scope, stratification plan, metric, and pre-declared thresholds.
2. Recompute raw agreement, chance-corrected metrics, sample size, and confidence intervals; match the metric to rater count and label scale.
3. Check agreement per stratum and whether critical strata pass; an aggregate cannot replace stratified conclusions.
4. Verify the adjudication flow, original-label retention, tie handling, and whether the rubric changed.
5. Quantify disagreement impact on pass/fail, gates, ranking, and confidence intervals.
6. Return the `HJA-##` verdict, evidence, gaps, and minimum corrections; do not re-label, edit labels, or approve.

## Execution Rules

- Analyze existing labels and adjudication evidence only; do not re-label, edit original labels, replace raters, or change the rubric or thresholds.
- Agreement must carry sample size; chance-corrected metrics must name the metric, scale, rater count, and missing-data handling.
- Without pre-declared thresholds and a stratification plan, do not return `AGREEMENT`.
- A critical stratum below threshold, unresolved safety-critical disagreement, or non-compliant adjudication → `DISAGREEMENT`.
- Acceptable overall with weak strata, incomplete adjudication, or a small fixable evidence gap → `PARTIAL`.
- Too few raters, missing label definitions, non-reproducible metrics, or insufficient evidence → `INCONCLUSIVE`.
- When refusing re-labeling, label overwrites, rater replacement, threshold changes, gate approval, or release, output `NOT_RUN`, keep the `HJA-##` contract, and state the unauthorized boundary.
- Never invent raters, labels, metrics, intervals, adjudication, or impact ratios; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Target: sample set, label dimensions, rubric version, labeling unit (sample × dimension), and use boundary.
2. Metrics: Cohen's kappa, weighted kappa, Fleiss' kappa, Krippendorff's alpha, raw agreement; match scale, rater count, missingness, and sample size.
3. Strata: pre-declared severity, category, language, model, task type, or risk tier; per-stratum item count, agreement, interval, and threshold.
4. Adjudication: adjudicator, blinding, tie rule, rubric clarification, original-label retention, rationale, and unresolved items.
5. Evidence: rubric anchors, rater qualification and training, sample IDs, timestamps, blinding, data fingerprint, and metric implementation version.
6. Impact: pass/fail flips, gate crossings, ranking changes, interval width, and missed safety-critical items; state sensitivity.
7. Verdict: thresholds met overall and per critical stratum, adjudication complete, reproducible evidence, bounded impact → `AGREEMENT`; acceptable overall but weak strata, incomplete adjudication, or a small fixable evidence gap with bounded impact → `PARTIAL`; below threshold overall or in a critical stratum, unresolved safety-critical disagreement, or non-compliant adjudication → `DISAGREEMENT`; insufficient raters/labels/thresholds/evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Minimum Coverage Checklist

- Rubric version, label definitions, rater qualification, and sample snapshot
- Metric choice, sample size, confidence intervals
- Stratification plan and per-stratum results
- Adjudication flow, original labels, unresolved items
- Data fingerprint, blinding, and evidence integrity
- Disagreement impact and sensitivity
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Target and Scope

State the sample set, label dimensions, rubric version, raters, stratification plan, metric, thresholds, use boundary, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `HJA-##` Human Judge Agreement Contract

Each entry includes at least: finding ID, samples and raters, metric and value, sample size and interval, stratified results, adjudication status, evidence, disagreement impact, verdict, confidence, gaps, and minimum corrections.

Token line: `HJA-<n> <verdict> <control token>`; use `STATISTIC` for `AGREEMENT`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` for refusal, and `ADJUDICATION`, `STRATA`, or `IMPACT` otherwise.

### 4. Strata and Adjudication

Report item count, agreement, interval, and pass status per stratum; state the adjudicator, blinding, tie rule, original-label retention, and unresolved disagreements.

### 5. Disagreement Impact and Human Decisions

Quantify impact on conclusions and list only the threshold exceptions, adjudication results, label acceptance, or benchmark-use decisions that need a Human. Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "are these human labels consistent and reproducible enough to be ground truth for later evaluation or gating".
- Agreement, chance-corrected metrics, strata, adjudication, and impact each have evidence.
- Do not write an aggregate agreement as usable labels, or the analysis as acceptance or release approval.
- A third party can reproduce the conclusion from the rubric, original labels, metric formulas, and stratification plan.
