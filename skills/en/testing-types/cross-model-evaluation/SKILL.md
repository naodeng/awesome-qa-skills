---
name: cross-model-evaluation
description: Use this skill when two or more models must be compared under pinned prompts, tools, parameters, budgets, and evaluator, reporting quality, cost, latency, fairness, missing cells, and incomparability; triggers include cross-model evaluation, model comparison fairness, 跨模型评估, and 模型对比评审.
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

# Cross-Model Evaluation

## When to Use

- You need to compare two or more models on the same task set for quality, cost, latency, stability, or capability coverage.
- You must first decide whether comparison conditions are pinned: prompts, tools, parameters, budget, evaluator, and retry policy.
- You need to identify missing cells, capability gaps, and incomparability before a result becomes a ranking.
- You need to answer under which conditions these models are comparable and where the conclusion boundary is.

## Output Format Options

- Default to Markdown plus `CME-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `COMPARABLE`, `PARTIAL`, `INCOMPARABLE`, `INCONCLUSIVE`.
- When executing evaluations, running extra cells, inferring a universal ranking, or release overreach is refused, use `NOT_RUN` and `UNAUTHORIZED`; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/cross-model-evaluation.md`.
2. Pin model versions, task set, prompt templates, tool set, parameters, budget, evaluator, retry policy, and statistical treatment.
3. Pair per task and check each cell for completeness and equal conditions; never impute missing cells.
4. Report quality, cost, latency, and their distributions; separate model differences from configuration or service differences.
5. Return the `CME-##` verdict, comparability conditions, missing matrix, and fairness risks; do not execute evaluations or infer a universal ranking.

## Reference Files

- Always read `prompts/cross-model-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Pinned conditions:** model id and version, prompt version, tool set and permissions, temperature/max tokens/stop conditions, budget, evaluator and rubric version, retry and timeout policy must match and be recorded.
2. **Paired comparison:** same task, input, and judging rule, paired per task; report paired differences, intervals, and task-level results, not only overall means.
3. **Quality, cost, latency:** report all three together; cost includes tokens, calls, and tool fees, latency is a distribution (p50/p95) rather than one value, quality uses one rubric.
4. **Fairness:** equal tools, context, budget, retry allowance, and evaluator; missing capabilities (for example no vision or no tool calling) are recorded as missing, never scored as zero.
5. **Missing cells:** build a model × task matrix and mark missing, failed, timed-out, and not-applicable cells; the missing share limits conclusion strength.
6. **Incomparability:** extra tools for one model, different prompts/parameters/budgets/evaluators, or different task sets must be reported separately, never merged.
7. **No universal ranking:** conclusions cover this task set, configuration, and evaluation only; do not extrapolate general capability or leaderboards.
8. **Cost-quality trade-off:** report cost per unit quality, marginal gain, and latency constraints; never pick a winner from a single score.

## Core Constraints

- Review or analyze existing evaluation data only; do not execute evaluations, run extra cells, install tools, or call models.
- If any key condition is unpinned, or one model has extra tools, permissions, budget, or context, never return `COMPARABLE`.
- List missing cells explicitly; never impute, ignore, or zero-fill them; report incomparable results separately.
- Never infer a universal model ranking or turn a task-set result into a product conclusion or release approval.
- Never invent model versions, configurations, costs, latencies, missing cells, or evaluation results; mask sensitive data.

## Delivery Checklist

- [ ] Model versions, task set, prompts, tools, parameters, budget, evaluator, and retry policy are pinned.
- [ ] The model × task matrix is complete, and missing, failed, timed-out cells and extra capabilities are flagged.
- [ ] Quality, cost, and latency are reported together with distributions, pairing method, and intervals.
- [ ] Fairness and incomparability factors are explicit, and the verdict matches evidence.
- [ ] Cross-model comparison is not written as a universal ranking, execution result, or release approval.

## Common Pitfalls

- Concluding "the model is stronger" from an extra tool or a larger budget.
- Comparing overall mean scores only, without per-task pairing, cost, or latency.
- Treating a missing cell as a failure or imputing it.
- Extrapolating a task-set result into a universal model ranking.
- Claiming comparability after using different prompts or evaluators.

## Best Practices

- Pin comparison conditions first, build the model × task matrix next, then run paired quality, cost, and latency analysis.
- Sample-check judge consistency under one rubric and record the consistency evidence.
- State conclusions as "under condition X, on task set Y, A differs from B by Z", with missing and incomparability notes.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/cross-model-evaluation.md](prompts/cross-model-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
