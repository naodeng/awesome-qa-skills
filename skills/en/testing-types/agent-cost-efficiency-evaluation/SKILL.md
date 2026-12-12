---
name: agent-cost-efficiency-evaluation
description: Use this skill when an agent run's token, tool, and time cost must be weighed against outcome value, marginal cost, caching, retries, cost attribution, and budget compliance; triggers include agent cost efficiency evaluation, agent budget compliance review, Agent 成本效率评估, and 成本效率核验.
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

# Agent Cost Efficiency Evaluation

## When to Use

- You need to decide whether an agent run's token, tool-call, and time cost matches the value of its outcome.
- You need to verify budget compliance, cost attribution, cost per successful task, and over-budget rate.
- You need to check whether caching, retries, repeated calls, and marginal spend produce verifiable value.
- You need to separate "the task was completed" from "the task was completed at a reasonable cost" for model selection, capacity planning, or procurement.

## Output Format Options

- Default to Markdown plus `ACE-##` cost efficiency contracts; tables or JSON keep the same fields.
- Verdicts: `EFFICIENT`, `PARTIAL`, `INEFFICIENT`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an unauthorized execution.
- End each finding with a token line `ACE-<n> <VERDICT> <CONTROL>`; controls are `BUDGET`, `VALUE`, `MARGINAL`, `CACHE`, `RETRY`, `COST`, `EVIDENCE`, `UNAUTHORIZED`.
- Use `BUDGET` when cost is within budget and value is met, `EVIDENCE` when material is missing, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

## How to Use

1. Read and follow `prompts/agent-cost-efficiency-evaluation.md`.
2. Fix the goal, outcome rubric, budget (tokens/tools/time/money), cost basis, evaluation window, and trajectory version.
3. Normalize token, tool, and time cost, then check cost attribution, caching, retries, failed-task cost, and budget compliance.
4. Score outcome value independently, then compute cost per successful task, marginal cost, and outliers.
5. Return the `ACE-##` verdict, evidence, gaps, and minimum correction; do not execute, rerun, buy credits, or approve.

## Reference Files

- Always read `prompts/agent-cost-efficiency-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Cost basis:** tokens (input/output/cache), tool calls, external APIs, wall-clock time, and retries carry units and sources; the same cost is never counted twice.
2. **Outcome value:** assess value with an independent rubric, acceptance record, and correctness evidence; task completion, the final answer, or file existence alone is not value.
3. **Budget compliance:** compare declared budget with actual usage item by item; record overruns, near-limit runs, failed-task cost, and unattributed cost.
4. **Unit cost:** compute cost per successful task and per accepted artifact, with distribution; separate averages, long tails, and outlier samples.
5. **Marginal cost:** additional attempts, context, tools, or retries must map to observable value gain; continued spend with no value gain is waste.
6. **Caching:** record hit rate, savings, invalidation or pollution, correctness, and freshness; a cache hit is not value, and degraded output cannot count savings.
7. **Retries:** record count, cause, backoff, limits, duplicate calls, and failure cost; unbounded retries, duplicate work, or idle spinning cannot be `EFFICIENT`.
8. **Cost attribution:** separate planning, tool, retry, queue, and platform overhead; mark unattributable cost explicitly instead of spreading it into false precision.
9. **Verdict:** cost within budget, value met, justified marginal cost, accounted caching/retries, no material waste → `EFFICIENT`; fixable waste or unverified cache benefit → `PARTIAL`; over budget without justification, insufficient value, runaway retries, omitted failed-task cost, or under-reporting → `INEFFICIENT`; insufficient budget, usage, value, or attribution evidence → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Core Constraints

- Assess cost and outcome evidence only; do not execute the task, rerun the agent, buy credits, or edit budgets or bills.
- Every cost has a unit and basis; tokens, tools, and time are not mixed or double-counted.
- Outcome value needs independent acceptance evidence; failed tasks, rework, and rejected results still count as cost.
- Without budget, usage, or outcome value, do not return `EFFICIENT`; return `INCONCLUSIVE` or ask for the missing material.
- Budget overruns, under-reported cost, omitted failed-task cost, or hidden tool fees cannot be `EFFICIENT`.
- Never invent usage, prices, cache hits, retries, or value evidence; keep facts, inferences, verdicts, and Human decisions separate.
- When execution, credit purchase, budget/bill changes, or release approval are refused, output `NOT_RUN` and state the unauthorized boundary.

## Delivery Checklist

- [ ] Goal, outcome rubric, budget, cost basis, evaluation window, and trajectory version are fixed.
- [ ] Token, tool, and time cost plus rate sources are recorded and normalized.
- [ ] Outcome value, failed/rework/rejected cost, and budget compliance are checked.
- [ ] Cost per successful task, marginal cost, caching, and retries are computed or marked as gaps.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Nothing was executed, rerun, purchased, budget-edited, or approved; overreach was refused.

## Common Pitfalls

- Reporting total tokens without outcome value or cost per successful task.
- Treating a cache hit or fewer calls as an efficiency gain by itself.
- Omitting retries, failed tasks, rework, and rejected results.
- Using averages to hide long tails, outlier tasks, or a single sample.
- Treating task completion or the final answer as a cost-efficiency conclusion.

## Best Practices

- Drive the assessment with budget → usage → value → unit cost → marginal cost → caching/retries → compliance.
- Record the unit, source, time window, and attribution method for every cost item.
- Write the diminishing-return point and retry-stop threshold as reproducible evidence.
- Let a third party recompute the verdict from the usage table, rubric, and cost formula.
