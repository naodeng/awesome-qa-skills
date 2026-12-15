---
name: evaluation-cost-optimization
description: Use this skill when an evaluation cost plan must be assessed for baseline cost, budget, risk-tiered sampling, caching, judge cost, coverage tradeoffs, and miss risk; triggers include evaluation cost optimization, eval budget review, 评估成本优化, and 评测降本评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.7"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Cost Optimization

## When to Use

- You need to decide whether evaluation cost reductions (caching, stratified sampling, cascaded judges, batching or concurrency changes) fit the budget without damaging coverage or quality gates.
- You need to compare cost and miss risk before and after the change, with a reproducible baseline and a consistent cost unit.
- You need to catch plans that skip high-risk samples, leak the holdout set into a cache, weaken a critical judge, or omit part of the cost account.
- You need to answer "how much was saved, what was missed, and is the risk acceptable".

## Output Format Options

- Default to Markdown plus an `ECO-##` evaluation contract; tables or JSON keep the same fields.
- Verdicts: `EFFICIENT`, `PARTIAL`, `INEFFICIENT`, `INCONCLUSIVE`.
- Use exactly one stable control token per token line; refusal or non-execution is `NOT_RUN` + `UNAUTHORIZED`, never a fabricated verdict.

## How to Use

1. Read and follow `prompts/evaluation-cost-optimization.md`.
2. Pin baseline cost, budget, task set and risk tiers, coverage requirements, quality gates, judge configuration, and holdout rules.
3. Recompute the savings and miss risk of caching, sampling, cascaded judges, concurrency, and batching.
4. Check cache-key versioning and holdout isolation, high-risk tier coverage, judge cost and call counts, and budget boundaries.
5. Return the `ECO-##` verdict, savings/coverage/risk comparison, and minimum corrections; do not run the evaluation, change the budget, or approve release.

## Reference Files

- Always read `prompts/evaluation-cost-optimization.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Baseline and unit:** token, call, money, and time units; time window; model and judge versions; failure, retry, and Human cost must share one unit; no baseline means no `EFFICIENT`.
2. **Stratified sampling:** stratify by risk, capability, language, and severity; high-risk tiers are full-coverage or carry a miss upper bound, with ratio, seed, sample size, and confidence interval recorded.
3. **Caching:** the cache key includes model, judge, prompt, rubric, parameters, and data versions; holdout and evaluation sets are isolated; hit rate, invalidation, and contamination checks are recorded; no cross-version reuse.
4. **Judge cost:** cascaded and sampled judges need call counts, model tier, consistency spot checks, and miss risk; critical verdicts cannot rely only on a weak judge.
5. **Budget:** budget cap, spend, remaining, overrun handling, and stop conditions; savings must be reproducible against the baseline.
6. **Coverage tradeoff:** cost reduction must not lower required coverage or quality gates; coverage loss must be quantified and sent to a Human.
7. **Miss risk:** false negatives, false positives, long-tail and high-risk sample miss bounds from sampling and caching.
8. **No substitution:** cost optimization does not replace quality gates, release approval, or evaluation conclusions.

## Core Constraints

- Assess cost plans and existing evidence only; do not run evaluations, buy credits, or change budgets, billing, or gates.
- Skipping high-risk samples, cross-version caching, holdout leakage, weakening a critical judge, or insufficient coverage means the plan cannot be `EFFICIENT`.
- Savings must be reproducible against the baseline; no cost log, no coverage evidence, or no budget unit means `INCONCLUSIVE`.
- Quality gates and required coverage cannot be replaced by a cost target.
- Never invent costs, hit rates, savings, coverage, or miss data; mask sensitive billing information.

## Delivery Checklist

- [ ] Baseline, budget, unit, risk tiers, coverage requirements, and judge configuration are pinned.
- [ ] Savings and miss risk from caching, sampling, judges, concurrency, and batching are recomputed.
- [ ] Cache-key versions, holdout isolation, high-risk tier coverage, and budget boundaries are checked.
- [ ] The verdict matches the cost and coverage evidence, with gaps and minimum corrections.
- [ ] Cost reduction is not written as a quality pass, a relaxed gate, or a release approval.

## Common Pitfalls

- Watching the bill fall without checking coverage and miss risk.
- Reusing results with an unversioned cache key, or caching the holdout set.
- Applying one sampling ratio to all tiers so high-risk samples are diluted.
- Counting model-call cost only and omitting retries, judges, Human review, and infrastructure.
- Treating remaining budget as a quality improvement.

## Best Practices

- Build the baseline cost and coverage table first, then compare stratified sampling, caching, and cascaded judges on cost and risk.
- Set full coverage or a miss upper bound for high-risk tiers, and keep a Human exception.
- Write conclusions as "saved X versus baseline, coverage changed by Y, miss risk upper bound Z", with stop conditions attached.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-cost-optimization.md](prompts/evaluation-cost-optimization.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
