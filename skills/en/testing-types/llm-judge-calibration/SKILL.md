---
name: llm-judge-calibration
description: Use this skill when an LLM judge must be calibrated against a frozen human-labeled set and admitted through pre-agreed risk thresholds; triggers include LLM judge calibration, judge confusion matrix review, LLM Judge 校准, and Judge 准入校准.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Judge Calibration

## When to Use

- You need to decide whether a judge config can support scoring or a gate, not merely whether its overall accuracy looks high.
- You need a confusion matrix, stratified error, and abstention rate from a frozen human-labeled set and an independent calibration set.
- You need to check misses of severe errors against pre-agreed risk thresholds before admission.
- You need to prevent tuning on the holdout, post-hoc threshold changes, or using the same data for both tuning and acceptance.
- Not for judge design review, pairwise bias analysis, repeat-run reliability, or inter-annotator agreement.

## Output Format Options

- Default to Markdown plus `LJC-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `CALIBRATED`, `PARTIAL`, `UNCALIBRATED`, `INCONCLUSIVE`.
- Record `NOT_RUN` when refusing overreach or when calibration was not performed; it is a boundary marker, not one of the four verdicts.
- Keep the calibration verdict separate from the admission decision: the verdict is an evidence conclusion and admission is a Human decision.

## How to Use

1. Read and follow `prompts/llm-judge-calibration.md`.
2. Fix the frozen human-labeled set (version/fingerprint), label definitions, strata, judge config, risk thresholds, admission criteria, and data-split provenance.
3. Verify that the calibration set is independent of tuning data and that the holdout was not contaminated by tuning or threshold changes; otherwise the evidence is invalid.
4. Compute the overall and stratified confusion matrix, severe-error misses, and abstention rate, then compare item by item with the pre-frozen thresholds.
5. Return the `LJC-##` verdict, gaps, and minimum corrections; do not tune, change thresholds, or approve admission.

## Reference Files

- Always read `prompts/llm-judge-calibration.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when they exist and the task needs them; never assume an absent asset.

## Domain Execution Essentials

1. **Frozen labels:** versioned, immutable human labels with provenance, annotators, adjudication, and label definitions; any label change requires a new version and a re-run.
2. **Independence:** calibration/acceptance data must not be used for tuning, prompt edits, or threshold changes; record split fingerprints, sample IDs, and freeze time.
3. **Confusion matrix:** per-class or per-grade TP/FP/FN/TN counts and derived metrics; never only a single overall accuracy.
4. **Stratified error:** report error and severe-error misses by the pre-declared risk strata (severity, category, language, length, and so on); a high overall score cannot hide a failed severe stratum.
5. **Risk thresholds:** thresholds are frozen before results are seen; check severe-error ceiling, per-stratum floor, abstention-rate ceiling, and every other pre-agreed gate.
6. **Abstention rate:** report overall and per stratum; high abstention is not a pass and can make evidence insufficient or fail admission outright.
7. **Admission rule:** all mandatory thresholds met with independent, sufficient evidence → `CALIBRATED`; high overall but missed severe errors or a failed gate → `UNCALIBRATED`; only non-blocking gaps → `PARTIAL`; insufficient or contaminated evidence → `INCONCLUSIVE`.
8. **No tuning on the holdout:** if found, the result is void, mark `INCONCLUSIVE`, and require a re-run on untouched data.

## Core Constraints

- Review statically only within the authorization given; do not tune, edit the judge config, change thresholds, or approve admission or release.
- Never tune repeatedly on the holdout, and never move thresholds or strata after seeing results to pass a gate.
- Never invent labels, samples, counts, confusion matrices, stratified results, thresholds, or judge outputs.
- Overall accuracy never replaces the severe-error check and stratified gates; a missed severe error is never admitted.
- Unfrozen labels, a non-independent calibration set, thresholds not agreed in advance, or too few samples → `INCONCLUSIVE`, never `CALIBRATED`.
- For production, privacy, or security work, use masked samples and least privilege; refuse overreach explicitly.

## Delivery Checklist

- [ ] Frozen label-set version, label definitions, strata, judge config, and risk thresholds are fixed.
- [ ] The calibration set is independent of tuning data and the holdout was not contaminated by tuning or threshold changes.
- [ ] The confusion matrix has per-class counts; stratified error and severe-error misses are reported.
- [ ] The abstention rate is reported overall and per stratum against the pre-agreed ceiling.
- [ ] The verdict follows the aggregation rule; no `CALIBRATED` verdict when severe errors were missed.
- [ ] Nothing was tuned, no threshold was changed, and admission/release was not approved; the Human decision is recorded separately.

## Common Pitfalls

- Looking only at overall accuracy and ignoring severe-error misses and stratified failures.
- Using tuning data as if it were an independent calibration set.
- Setting thresholds or changing strata after seeing the results.
- Treating a high abstention rate as robust behavior.
- Writing a `CALIBRATED` verdict as an approved release.

## Best Practices

- Freeze data, config, and thresholds before running calibration, then record their fingerprints.
- Keep evidence in a stratum → sample count → severe-error misses → threshold → result table.
- Set a separate ceiling for severe errors and judge misses against the pre-agreed tolerance.
- Keep the calibration verdict and the Human admission decision as two separate records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-judge-calibration.md](prompts/llm-judge-calibration.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
