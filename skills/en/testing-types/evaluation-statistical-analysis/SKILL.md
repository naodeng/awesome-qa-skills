---
name: evaluation-statistical-analysis
description: Use this skill when evaluation results must be analyzed statistically before a quality claim or release decision, covering confidence intervals, significance tests, multiple comparisons, effect size, assumption checks, and pre-specified decision thresholds; triggers include evaluation statistical analysis, eval significance review, 评估统计分析, and 评测结果统计.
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

# Evaluation Statistical Analysis

## When to Use

- Evaluation results must support a quality claim, model comparison, or release decision, not just a score or a claim of "significant improvement".
- You need to compute or review confidence intervals, significance tests, multiple-comparison corrections, effect sizes, and statistical assumptions.
- You must decide whether an existing analysis supports "the new version is better", "regression is negligible", or "the release threshold is met".
- You need to fix metrics, comparison families, alpha, decision thresholds, and the minimum detectable effect (MDE) before seeing results.
- You need to separate statistical significance, practical significance, and insufficient evidence.

## Output Format Options

- Default to Markdown plus `EST-##` analysis contracts; tables or JSON keep the same fields.
- Verdicts: `VALID`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`.
- Missing authorization, no execution, or no data access is recorded as `NOT_RUN`; never fabricate analysis results.

## How to Use

1. Read and follow `prompts/evaluation-statistical-analysis.md`.
2. Fix the decision question, metrics, comparison groups, sample unit, sample size, alpha, comparison family, correction method, decision threshold, and MDE.
3. Review raw data, independence, missingness, and outliers; compute point estimates, confidence intervals, effect sizes, and corrected significance.
4. Check normality, independence, variance homogeneity, and paired structure; on violation, use robust or non-parametric methods and state the limit.
5. Return the `EST-##` verdict, estimates, intervals, effect sizes, limits, and recommendations; do not approve a release gate.
6. Analyze and review statistics only; do not replace business acceptance, quality-gate approval, or release decisions.

## Reference Files

- Always read `prompts/evaluation-statistical-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- The main prompt is authoritative for method selection and report fields; this file does not duplicate the formula list.

## Domain Execution Essentials

1. **Fix the decision before computing:** metrics, comparison groups, thresholds, and MDE are fixed before results; changing a threshold afterwards is exploratory only.
2. **Sample and independence:** identify whether the sample unit is a case, user, session, or repeated run; paired, repeated-measure, and clustered structures must not be treated as independent samples.
3. **Estimation first:** report the point estimate and confidence interval; a p-value or "significant" alone cannot support a decision.
4. **Significance is not importance:** large samples can make trivial differences significant; judge with effect size and the business threshold.
5. **Multiple comparisons:** define the family first, then choose Holm, Bonferroni, or BH/FDR; an uncorrected confirmatory conclusion does not hold.
6. **Effect size:** use a risk difference or relative lift for rates, a standardized mean difference for means, and give an interval; do not report p only.
7. **Assumption checks:** normality, independence, variance homogeneity, pairing; on violation, use robust/non-parametric methods or state the limitation.
8. **Verdicts:** design, data, method, intervals, and thresholds all hold → `VALID`; the main conclusion holds with an explicit limit → `PARTIAL`; a method or data misuse invalidates the conclusion → `INVALID`; insufficient evidence → `INCONCLUSIVE`.

## Core Constraints

- Never base a quality claim on `p<0.05`, a single score, or "significant improvement"; always give estimates, intervals, and effect sizes.
- Without raw results, sample size, variance, or an analysis plan, do not return `VALID`; return `INCONCLUSIVE`.
- Define the comparison family and correct for multiple comparisons; uncorrected results are exploratory only.
- Do not fabricate data, delete unfavorable samples, peek repeatedly and stop, or selectively report metrics.
- Do not relax thresholds, change metrics, or change exclusion rules after seeing results to make a claim pass.
- Do not approve a release gate; record `NOT_RUN` and hand unauthorized data or execution requests to a Human.

## Delivery Checklist

- [ ] Decision question, metrics, comparison groups, sample unit, alpha, comparison family, thresholds, and MDE are fixed.
- [ ] Sample sizes, raw data, missingness, and independence are verified.
- [ ] Point estimates, confidence intervals, effect sizes, and corrected significance are reported.
- [ ] Assumptions are checked, with robust/non-parametric alternatives and limits stated on violation.
- [ ] The verdict matches evidence and does not turn statistical significance into business pass or release approval.
- [ ] No fabrication, sample deletion, post-hoc threshold change, or unauthorized data access.

## Common Pitfalls

- Watching only the p-value and ignoring effect size and confidence intervals.
- Making confirmatory claims across many metrics or comparisons without correction.
- Treating repeated runs of the same case or multiple samples from one user as independent.
- Changing thresholds, deleting outliers, or adding comparisons after seeing results to manufacture significance.
- Treating statistical significance as practical significance or release readiness.
- Drawing conclusions from a point estimate when sample size and variance are missing.

## Best Practices

- Write the analysis plan first: metrics, comparison family, alpha, correction, thresholds, MDE, and stopping rules.
- Report the five-part set: estimate + interval + effect size + corrected significance + assumption check.
- Keep the data snapshot, analysis script, random seed, and run identity so a third party can recompute.
- Label confirmatory and exploratory results separately; never package exploration as release evidence.
- For `PARTIAL` and `INVALID`, give the minimum correction path instead of only a negative verdict.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-statistical-analysis.md](prompts/evaluation-statistical-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
