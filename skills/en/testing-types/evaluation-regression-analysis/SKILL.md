---
name: evaluation-regression-analysis
description: Use this skill when a candidate evaluation run must be compared with an approved baseline on matched samples to report metric deltas, stratified regressions, noise, significance, and release impact; triggers include evaluation regression analysis, baseline regression comparison, 评估回归分析, and 基线回归对比.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Regression Analysis

## When to Use

- You need to decide whether a candidate evaluation run regressed against an approved baseline, not just whether its overall score moved.
- Per-sample results must be paired to report regressions, improvements, missing samples, and stratified risk.
- Data, model, configuration, or evaluator versions may have changed, so comparability must be decided before any comparison.
- Regression evidence, noise and significance, and release impact must be reported separately and left to a Human decision.

## Output Format Options

- Default to Markdown plus `EGA-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `NO_REGRESSION`, `PARTIAL`, `REGRESSION`, `INCONCLUSIVE`.
- When re-running evals, overwriting the baseline, or approving release is refused, use `NOT_RUN` and keep the `EGA-##` contract.
- Every metric delta states the metric, direction, baseline value, candidate value, absolute and relative delta, stratum, sample count, and input version.

## How to Use

1. Read and follow `prompts/evaluation-regression-analysis.md`.
2. Fix the approved baseline ID, candidate run ID, data/model/configuration/evaluator/harness versions, and metric definitions.
3. Decide comparability first, then pair samples by sample ID and count matched, added, removed, and missing samples.
4. Compute deltas per metric and per stratum; judge regression with repeated runs, noise, and significance thresholds.
5. Return the `EGA-##` verdict, stratified regressions, release impact, and gaps; do not re-run evals, overwrite the baseline, or approve release.

## Reference Files

- Always read `prompts/evaluation-regression-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Approved baseline:** the baseline must come from an approved, frozen run with a baseline ID and approval record; a latest run without approval is not a baseline.
2. **Comparability before comparison:** dataset and version, split, model, prompt, tools, harness, evaluator, metric definitions, and sample IDs must match or be alignable; a direct comparison across data versions is incomparable and can only be `INCONCLUSIVE`.
3. **Paired per-sample results:** pair by sample ID and report matched, added, removed, and missing separately; an aggregate mean never replaces per-sample and stratified results.
4. **Metric deltas:** state direction, unit, denominator, and aggregation per metric, and report absolute and relative deltas; a reversed direction produces a wrong verdict.
5. **Stratified regression:** stratify by risk tier, feature area, task family, and user segment; a new severe failure or significant regression in a high-risk stratum is a regression even when the overall mean improves.
6. **Noise and significance:** use the predeclared repeat count, seeds, paired-difference confidence interval or test, and equivalence threshold; noise-level movement is not a regression, and missing variance evidence caps the verdict at `PARTIAL`.
7. **Release impact:** map every confirmed regression to the affected scope, release impact (block, waiver, monitor), and re-verification requirement; release impact is a Human decision, not the verdict itself.
8. **No overreach:** do not re-run evals, edit the baseline or dataset, or fabricate sample results; regression analysis is not release approval or task success.

## Core Constraints

- Analyze regression only; do not execute evals, edit the baseline, approve release, or rewrite historical results.
- When data versions, sample sets, or evaluators are incomparable, return `INCONCLUSIVE`; never return `REGRESSION` or `NO_REGRESSION`.
- Never rely on the aggregate mean alone; every conclusion must trace to per-sample or stratified evidence.
- Differences within noise or without significance evidence must not be called `REGRESSION`.
- Never invent metrics, deltas, samples, strata, or significance numbers; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Baseline ID, approval record, candidate run ID, and all versions are fixed.
- [ ] Comparability is decided and unalignable samples or metrics are flagged.
- [ ] Per-sample pairing and stratified deltas are reported, not just the overall mean.
- [ ] Noise, significance, and equivalence thresholds are handled, with verdict matching evidence.
- [ ] Release impact is separate from the verdict, and overreach and gaps are explicit.

## Common Pitfalls

- Comparing the latest run directly with the baseline without checking data versions.
- Reporting only the overall mean and hiding a high-risk stratum regression.
- Treating one run's small fluctuation as a regression, or a significant regression as noise.
- Confusing regression analysis with release approval.

## Best Practices

- Analyze along baseline approval → comparability → sample pairing → metric delta → strata and noise → release impact.
- Freeze metric definitions, directions, strata, and significance rules before reading results.
- Make every delta recomputable from sample IDs, metric definitions, and strata by a third party.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-regression-analysis.md](prompts/evaluation-regression-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
