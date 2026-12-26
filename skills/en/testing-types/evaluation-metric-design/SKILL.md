---
name: evaluation-metric-design
description: Use this skill when an evaluation goal must become a defensible metric with explicit numerator, denominator, direction, aggregation, missing-sample handling, and applicability, so that coverage and success are not conflated and invalid metrics are rejected; triggers include evaluation metric design, metric definition review, 评估指标设计, and 指标分子分母.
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

# Evaluation Metric Design

## When to Use

- You have an evaluation goal but the metric has no defensible numerator, denominator, direction, aggregation, or missing handling.
- A reported success rate may be inflated because unexecuted, skipped, timed-out, or errored samples count as successes.
- You need coverage and success rate reported separately, each with its own denominator and filters.
- A dashboard adds or averages metrics with different units, tasks, or populations into one headline number.
- A metric will drive a regression gate, version comparison, release decision, or ranking and must be reviewed before use.
- You need to separate metric design from evaluation execution and release approval.

## Output Format Options

- Default to Markdown plus `EVM-##` metric design findings contracts; tables or JSON keep the same fields.
- Verdicts: `VALID`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`.
- For side-by-side review, use goal/decision → label type → error cost → metric → numerator/denominator → direction/aggregation → applicability → verdict.

## How to Use

1. Read and follow `prompts/evaluation-metric-design.md`.
2. Fix the goal, decision use, label type, error cost, sample unit, execution status, and metric version.
3. For each metric, define numerator, denominator, direction, aggregation, missing/unexecuted handling, and applicability.
4. Report coverage and success separately; unexecuted samples never count as success and are never silently dropped from the denominator.
5. Reject metrics that mix units or populations, hide failures, cannot be recomputed, or do not match the goal; give the minimum correction.
6. Return the `EVM-##` verdict, evidence, and gaps; do not execute the evaluation, invent measurements, or approve release.

## Reference Files

- Always read `prompts/evaluation-metric-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Goal and decision:** every metric names the decision it supports (regression gate, version comparison, alert, ranking); a metric with no decision use is decoration.
2. **Label type:** binary, multiclass, ordinal, set-valued, or continuous decides the matching rule and which formulas are valid; an unknown label type cannot produce a definite formula.
3. **Error cost:** asymmetric false-positive and false-negative costs make plain accuracy misleading; choose precision, recall, F1, weighted cost, or another justified metric.
4. **Numerator/denominator:** explicit counting unit (sample, session, request, chunk), filters, exclusions, and population; a third party must be able to recompute it.
5. **Direction and aggregation:** state higher-is-better or lower-is-better, threshold, guardrail metrics, and micro/macro/weighted or per-slice reporting; never mix units.
6. **Missing handling:** classify unexecuted, skipped, timeout, and error; report them as coverage or missing, never as success or a silent failure.
7. **Applicability:** task, language, population, time window, and version boundary; results do not extrapolate beyond them.
8. **No overreach:** metric design is not evaluation execution, measured evidence, or release approval.

## Core Constraints

- Design metrics only; do not execute the evaluation, modify the system under test, invent measurements, or approve release.
- Unexecuted or unknown samples never count as successes; report coverage separately from success.
- Never add or average metrics with different units, tasks, or populations into one headline number.
- An ambiguous direction, missing denominator, hidden exclusion, or non-recomputable definition is `INVALID`; a fixable gap is `PARTIAL`.
- Without a goal, label type, error cost, or sample definition, do not return `VALID`; return `INCONCLUSIVE` and list the missing inputs.
- Treat production and sensitive evaluation data with least necessary use and masking.

## Delivery Checklist

- [ ] Goal, decision use, label type, error cost, sample definition, and metric version are fixed.
- [ ] Every metric has numerator, denominator, direction, aggregation, missing handling, and applicability.
- [ ] Coverage and success rate are reported separately, with unexecuted samples excluded from success.
- [ ] Mixed units or populations, hidden exclusions, and non-recomputable definitions are rejected.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] No evaluation execution, invented measurements, or release approval.

## Common Pitfalls

- Counting unexecuted or timed-out samples as successes to lift the success rate.
- Reporting one blended score across metrics with different units.
- Defining a denominator that quietly excludes failures without stating the rule.
- Using accuracy when false-positive and false-negative costs differ sharply.
- Presenting a metric design as measured evidence or release justification.

## Best Practices

- Drive the design with goal → decision → label type → error cost → formula → aggregation → applicability.
- Show a worked numerator/denominator example that includes at least one unexecuted sample.
- Report coverage, success, and per-slice results before any headline number.
- Keep metric design, execution evidence, and release decisions separate.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-metric-design.md](prompts/evaluation-metric-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
