---
name: evaluation-result-variance-analysis
description: Use this skill when repeated evaluation runs must be analyzed for run-to-run variance, within-task and between-task variance decomposition, distributions, confidence intervals, flaky samples, and decision-threshold robustness; triggers include evaluation result variance analysis, run variance review, 评估结果方差分析, and 重复运行波动分析.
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

# Evaluation Result Variance Analysis

## When to Use

- A model, prompt, tool set, and configuration have multiple repeated evaluation runs, and you must separate noise from real differences.
- You need to decompose within-task (run-to-run) and between-task (difficulty) variance and report distributions and confidence intervals.
- You need to identify flaky samples and variance sources and judge whether a pre-registered decision threshold is robust.
- You need to answer whether results are stable enough to support a conclusion or pass a gate.

## Output Format Options

- Default to Markdown plus `ERV-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `STABLE`, `PARTIAL`, `UNSTABLE`, `INCONCLUSIVE`.
- When extra runs, fabricated repetitions, or threshold edits are refused, use `NOT_RUN` and `UNAUTHORIZED`; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/evaluation-result-variance-analysis.md`.
2. Fix the run set, task grouping, configuration, seeds, evaluator, and pre-registered decision threshold.
3. Check repeat counts, task coverage, pairing structure, and missing cells; downgrade the verdict when data is insufficient.
4. Compute within-task and between-task variance, distributions, confidence intervals, flaky rates, and threshold-crossing probability.
5. Return the `ERV-##` verdict, evidence, gaps, and minimum evidence needed; do not run extra evaluations, edit thresholds, or promise seeds reproduce every model.

## Reference Files

- Always read `prompts/evaluation-result-variance-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Repeated runs:** variance can only be estimated from repeated runs under the same configuration; at least 2 repeats per task, 3-5 for critical tasks, with run IDs and order recorded.
2. **Within/between task:** estimate run-to-run variance per task first, then between-task difficulty; never treat repeats as independent samples or report only the overall mean.
3. **Distribution:** report median, IQR, extremes, pass rate, and failure distribution per task and overall; avoid means that hide bimodality or tails.
4. **Confidence intervals:** cluster resampling by task (for example paired bootstrap), stating resampling unit, iterations, confidence level, and seed; run-level independent resampling is invalid for cross-task inference.
5. **Flaky samples:** record per-sample verdict flip rate across repeats, impact, and whether it changes gates or ordering; concentrated flakiness signals `UNSTABLE`.
6. **Variance sources:** separate model sampling/temperature, judge noise, tool and environment drift, caching/retries, prompt ambiguity, and task difficulty; keep unknown when evidence cannot separate them.
7. **Decision thresholds:** pre-register point estimate, confidence-interval width, threshold-crossing probability, and flaky ceiling; never move thresholds after seeing results.
8. **Seed boundary:** fixed seeds reduce some sampling variance but do not guarantee reproducibility across models or frameworks; never promise seeds reproduce every model.

## Core Constraints

- Analyze existing run records only; do not run more evaluations, generate runs, or edit raw results, thresholds, samples, or configurations.
- With one run or no task grouping, run variance cannot be estimated; the ceiling is `INCONCLUSIVE`.
- Insufficient repeats, wide intervals, or missing critical tasks cap at `PARTIAL`; critical flaky samples that flip conclusions or an interval crossing the threshold is `UNSTABLE`.
- Do not report a mean difference as a significant difference, statistical stability as business value, or seeds as cross-model reproducibility.
- Never invent run counts, seeds, intervals, flaky rates, or variance sources; mask sensitive data.

## Delivery Checklist

- [ ] Run set, task grouping, configuration, seeds, evaluator, and pre-registered thresholds are fixed.
- [ ] Repeat counts, pairing, missing cells, and flaky samples are checked.
- [ ] Within-task/between-task variance, distributions, confidence intervals, and threshold-crossing probability are reported.
- [ ] Variance sources and unknowns are separated, and the verdict matches evidence.
- [ ] Variance analysis is not written as execution, model ranking, or release approval.

## Common Pitfalls

- Using the standard deviation of one run as run variance.
- Treating repeated runs as independent samples and inflating intervals or significance.
- Reporting only the overall mean and hiding bimodality, tails, and flaky tasks.
- Tuning the decision threshold after seeing results and calling it `STABLE`.
- Treating a fixed seed as a cross-model reproducibility guarantee.

## Best Practices

- Review along run set → task grouping → repeat count → distribution/interval → flaky samples → variance sources → threshold.
- Estimate intervals with task-level paired bootstrap and report the resampling unit and seed.
- Pre-register decision thresholds and feed threshold-crossing probability into the gate decision.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-result-variance-analysis.md](prompts/evaluation-result-variance-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
