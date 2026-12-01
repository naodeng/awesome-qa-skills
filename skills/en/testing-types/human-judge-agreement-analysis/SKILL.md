---
name: human-judge-agreement-analysis
description: Use this skill when human judge labels must be checked for inter-rater agreement, stratified agreement, adjudication completeness, evidence quality, and disagreement impact before the labels are used as ground truth; triggers include human judge agreement analysis, inter-rater agreement review, 人工 Judge 一致性分析, and 标注一致性核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Human Judge Agreement Analysis

## When to Use

- You need to decide whether labels from multiple human judges are consistent enough on the same sample set to serve as ground truth.
- You need stratified agreement by severity, category, language, model, or risk tier instead of a single aggregate number.
- You need to verify that disagreement adjudication follows the pre-declared protocol and that original labels and adjudication records are reproducible.
- You need to assess disagreement impact: pass/fail flips, wrongly admitted gates, and widened confidence intervals.
- You need to separate "the raters look consistent" from "the labels are reliable evidence".

## Output Format Options

- Default to Markdown plus the `HJA-##` agreement analysis contract; tables or JSON keep the same fields.
- Verdicts: `AGREEMENT`, `PARTIAL`, `DISAGREEMENT`, `INCONCLUSIVE`.
- End each finding with a token line: `HJA-<n> <verdict> <control token>`; control tokens are `STATISTIC`, `ADJUDICATION`, `STRATA`, `EVIDENCE`, `IMPACT`, and `UNAUTHORIZED`.
- Record `NOT_RUN` when an action is refused or not executed, keep the `HJA-##` contract, and state the unauthorized boundary; it is not an agreement verdict.

## How to Use

1. Read and follow `prompts/human-judge-agreement-analysis.md`.
2. Fix the rubric version, label definitions and anchors, rater qualification, sample snapshot, blinding, metric choice, stratification plan, and agreement thresholds.
3. Recompute raw agreement and chance-corrected agreement (Cohen's kappa, weighted kappa, Fleiss' kappa, or Krippendorff's alpha) with sample size and confidence intervals.
4. Check every pre-declared stratum, and verify adjudication, original-label retention, and whether the rubric was changed.
5. Assess disagreement impact, then return the `HJA-##` verdict, evidence, gaps, and minimum corrections; do not re-label or edit labels.

## Reference Files

- Always read `prompts/human-judge-agreement-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; never assume absent assets.

## Domain Execution Essentials

1. **Metric fit:** use Cohen's kappa for two raters with nominal labels, weighted kappa for ordinal grades, Fleiss' kappa for three or more fixed raters, and Krippendorff's alpha when raters vary or data are missing; report raw agreement, chance agreement, and sample size, never one number alone.
2. **Strata:** declare strata before seeing results (severity, category, language, model, task type, risk tier); an aggregate pass cannot hide a critical-stratum failure, and every stratum reports item count, agreement, and interval.
3. **Adjudication:** resolve disagreements through the pre-declared adjudicator, blinding, tie rule, and rubric-clarification process; retain original labels, resolutions, rationale, and adjudicator, and never silently overwrite or change the rubric afterwards.
4. **Evidence:** retain the rubric version, label definitions and anchors, rater qualification and training, sample IDs, timestamps, blinding, data fingerprint, and metric implementation version; a missing item is a gap.
5. **Disagreement impact:** quantify sensitivity to disagreement: pass/fail flips, gate crossings, ranking changes, interval width, and missed safety-critical items; safety-critical disagreement blocks regardless of the aggregate.
6. **Verdicts:** pre-declared thresholds met overall and per critical stratum, adjudication complete, evidence reproducible, and impact bounded → `AGREEMENT`; acceptable overall but weak strata, incomplete adjudication, or a small fixable evidence gap with bounded impact → `PARTIAL`; below threshold overall or in a critical stratum, unresolved safety-critical disagreement, or non-compliant adjudication → `DISAGREEMENT`; too few raters, missing label definitions, undeclared thresholds, or non-reproducible metrics → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Core Constraints

- Analyze agreement and evidence only; do not re-label, edit original labels, replace raters, or change the rubric or thresholds.
- Do not decide as the adjudicator without authorization, and do not write the analysis as passed label acceptance or a passed release gate.
- Never invent raters, labels, sample sizes, metric values, confidence intervals, adjudication records, or impact ratios.
- Without pre-declared thresholds and a stratification plan, do not return `AGREEMENT`; return `INCONCLUSIVE` or ask for clarification.
- Kappa-family metrics depend on prevalence, sample size, and label distribution; do not substitute generic benchmarks for project thresholds or let an average hide a critical stratum.
- For production, privacy, or security data, mask, minimize, and respect authorization.

## Delivery Checklist

- [ ] Rubric version, label definitions, sample snapshot, metric, strata, and thresholds are fixed.
- [ ] Agreement, chance-corrected metrics, sample size, and confidence intervals are recomputed.
- [ ] Every critical stratum is reported; no aggregate hides a weak stratum.
- [ ] Adjudication, original-label retention, and rubric changes are verified.
- [ ] Disagreement impact on pass/fail, gates, ranking, and intervals is quantified.
- [ ] The verdict matches evidence with explicit gaps; no re-labeling, label edits, or gate approval.

## Common Pitfalls

- Reporting percent agreement without chance correction or label distribution.
- Using generic kappa benchmarks as project thresholds or setting thresholds after seeing results.
- Accepting high overall agreement while ignoring safety-critical disagreement.
- Calling silent label overwrites or post-hoc rubric edits "agreement".
- Writing the analysis as passed label acceptance, model acceptance, or release approval.

## Best Practices

- Freeze the rubric, label definitions, strata, and thresholds before collecting and analyzing labels.
- Leave evidence as a stratum → sample size → metric/interval → adjudication → impact table.
- Set a stricter threshold for safety-critical strata and state the disagreement blocking rule.
- Keep the agreement verdict and the Human adjudication/acceptance decision as two separate records.
