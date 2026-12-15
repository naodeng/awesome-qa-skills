---
name: llm-judge-reliability-evaluation
description: Use this skill when an LLM judge's reliability must be evaluated from repeat runs, seed and temperature controls, intra- and inter-rater agreement, score variance, failure rate, and abstention stability; triggers include llm judge reliability evaluation, judge repeatability review, LLM Judge 可靠性评估, and Judge 稳定性评估.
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

# LLM Judge Reliability Evaluation

## When to Use

- You need to decide whether one LLM judge produces stable verdicts or scores when the same samples and configuration are run repeatedly.
- You need to separate "one result looks reasonable" from "repeatable and usable for a gate".
- You need to report same-judge repeat agreement, agreement across judge versions, seeds, models, or human raters, score variance, failure rate, and abstention stability.
- You need to decide whether a judge may enter a release gate instead of relying on a single PASS.

## Output Format Options

- Default to Markdown plus the `LJR-##` reliability finding contract; tables or JSON keep the same fields.
- Verdicts: `RELIABLE`, `PARTIAL`, `UNRELIABLE`, `INCONCLUSIVE`.
- Keep `NOT_RUN` when repeats were not authorized or not executed and the gate was not approved; never fabricate stability.

## How to Use

1. Read and follow `prompts/llm-judge-reliability-evaluation.md`.
2. Fix the sample set, judge version, prompt, model, temperature, seed, repeat count, scoring scale, agreement statistics, and pre-agreed thresholds.
3. Design repeat groups: fixed-configuration repeats for test-retest agreement; a separate group with its own label when seed, temperature, or judge version changes.
4. Record every run's verdict, score, rationale, abstention, parse failure, and timeout; keep raw outputs.
5. Compute within-group and between-group agreement, score variance or intervals, verdict flip rate, failure rate, and abstention stability.
6. Return the `LJR-##` verdict, evidence, variance, limits, and Human decisions; do not edit the judge or approve a release gate.

## Reference Files

- Always read `prompts/llm-judge-reliability-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; never assume absent assets.

## Domain Execution Essentials

1. **Repeat design:** at least three fixed-configuration repeats or a pre-agreed count, run independently with recorded run IDs; different seeds or temperatures are separate groups and never pooled into one agreement statistic.
2. **Test-retest agreement:** same judge and configuration across repeats; choose agreement rate, kappa, ICC, or rank correlation for the scale, and report raw agreement plus chance-corrected values.
3. **Between-group agreement:** agreement across judge versions, seeds, models, or human raters; state the compared objects and their independence.
4. **Variance and flips:** score distribution, standard deviation or intervals, verdict flip rate, and boundary samples; never let a mean hide instability.
5. **Failures and abstention:** parse failures, timeouts, error rate, abstention rate, and abstention stability; abstention drift across runs is also unreliability evidence.
6. **Verdict rules:** enough repeats and all agreement, variance, failure, and abstention metrics within pre-registered thresholds → `RELIABLE`; some metrics passed or coverage is partial → `PARTIAL`; any critical metric breaches the threshold → `UNRELIABLE`; a single run, missing configuration, or conflicting results → `INCONCLUSIVE`.
7. **No overreach:** reliability is not correctness; `RELIABLE` does not extrapolate to untested samples and does not replace calibration, human review, or release approval.

## Core Constraints

- A single run cannot prove reliability; without repeat runs, seed/temperature, and judge-version records, never return `RELIABLE`.
- An unstable judge cannot serve as a release gate; submit the evidence for a Human decision instead.
- Never invent repeat results, agreement coefficients, variance, failure rates, abstention rates, or human conclusions.
- Evaluate and aggregate evidence only; do not edit the judge, prompt, rubric, or data, and do not approve release.
- Mask, isolate, and authorize production, private, or security data before use.

## Delivery Checklist

- [ ] Sample set, judge version, temperature, seed, repeat count, scale, statistics, and thresholds are fixed.
- [ ] Every repeat group has raw verdicts/scores, and changed variables form separate groups.
- [ ] Within/between-group agreement, variance or intervals, flip rate, failure rate, and abstention stability are reported.
- [ ] The verdict matches the evidence, and `RELIABLE` is limited to the tested samples and configuration.
- [ ] A single run is handled as `INCONCLUSIVE`, not written as stable.
- [ ] Reliability is not written as correctness, gate approval, or a release conclusion.

## Common Pitfalls

- Proving judge stability from one run or one PASS.
- Pooling runs with different temperature, seed, or version into one agreement statistic.
- Reporting only the mean score and omitting variance, flip rate, failures, and abstention drift.
- Treating reliability as correctness, or using an unstable judge as a release gate.

## Best Practices

- Pre-register repeat count, seed, temperature, statistics, thresholds, and stop conditions before running.
- Keep each run's raw output and run ID, and analyze boundary samples separately.
- Report effect sizes, intervals, and sample size together so a third party can recompute the agreement verdict.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-judge-reliability-evaluation.md](prompts/llm-judge-reliability-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
