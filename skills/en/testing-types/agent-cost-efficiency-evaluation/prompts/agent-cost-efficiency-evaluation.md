# Agent Cost Efficiency Evaluation Prompt

Under a fixed budget and a single cost basis, judge whether an agent run's token, tool, and time cost bought verifiable outcome value, and check marginal cost, caching, retries, and budget compliance; do not execute or rerun.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the task goal, outcome rubric, budget (tokens/tools/time/money), actual usage, trajectory, tool and external API fees, cache records, retry records, failed-task cost, cost attribution, and the final answer. Record gaps when budget, usage, outcome value, or attribution evidence is missing.

## What to Do

1. Restate the goal, outcome criteria, budget, cost basis, evaluation window, and trajectory version.
2. Normalize token, tool, and time cost, with price or rate sources; when no rate exists, report usage only and never invent money.
3. Score outcome value independently; do not substitute completion or the final answer for value.
4. Compute cost efficiency: cost per successful task, marginal cost, cache benefit, retry waste, failed-task cost, and budget compliance.
5. Return the `ACE-##` verdict, evidence, gaps, and minimum correction; do not execute, rerun, buy credits, or approve.

## Execution Rules

- Assess cost and outcome evidence only; do not execute the task, rerun the agent, buy credits, or edit budgets or bills.
- Every cost has a unit and basis; tokens, tools, and time are not mixed or double-counted.
- Outcome value needs an independent rubric or acceptance evidence; failed tasks, rework, and rejected results still count as cost.
- Marginal cost must map to observable value gain; retries, larger context, or more tools without value gain are waste.
- Cache benefit counts only when output correctness and freshness are unchanged; misses, invalidation, or pollution are separate findings.
- Record retry count, cause, backoff, limits, and wasted cost; unbounded retries or duplicate work cannot be `EFFICIENT`.
- Budget overruns, under-reported cost, omitted failed-task cost, or hidden tool fees → `INEFFICIENT`.
- When execution, credit purchase, budget/bill changes, or release approval are refused, output `NOT_RUN`, keep the `ACE-##` contract, and state the unauthorized boundary.
- Never invent usage, prices, cache hits, retries, or value evidence; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Budget baseline: token, tool-call, time, or money limits; per-task or aggregate; degradation or stop policy after overrun.
2. Cost capture: input/output/cache tokens, tool calls and external APIs, wall-clock time, queueing, retries, and platform overhead.
3. Outcome value: acceptance rubric, correctness, usability, rework, rejection, and non-acceptance records; score value separately from cost.
4. Unit cost: cost per successful task, cost per accepted artifact, cost distribution, and outliers.
5. Marginal cost: value gain from extra attempts, context, tools, or retries; stop when gain is below cost.
6. Caching: hit rate, savings, invalidation or pollution, correctness and freshness regression; do not count hit rate as value.
7. Retries: count, cause, backoff, limits, duplicate calls, and failure cost; separate necessary retries from idle spinning.
8. Budget compliance: actual versus budget, overrun size, failed-task cost, unattributed cost; under- or non-reporting is a separate finding.
9. Verdict: cost within budget, value met, justified marginal cost, accounted caching/retries, no material waste → `EFFICIENT`; fixable waste or unverified cache benefit → `PARTIAL`; over budget without justification, insufficient value, runaway retries, omitted failed-task cost, or under-reporting → `INEFFICIENT`; insufficient budget, usage, value, or attribution evidence → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Minimum Coverage Checklist

- Goal, outcome criteria, budget, cost basis, and evaluation window
- Token, tool, and time cost with rate sources
- Outcome value, failed/rework/rejected cost
- Cost per successful task, marginal cost, and outliers
- Cache hit, savings, invalidation, and correctness
- Retry count, cause, limits, and waste
- Budget compliance, overruns, and cost attribution
- Verdict, confidence, gaps, and minimum correction
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

State the goal, outcome rubric, budget, cost basis, evaluation window, environment, trajectory version, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `ACE-##` Cost Efficiency Finding Contract

Each entry includes at least: assessment ID, budget and basis, token/tool/time cost, outcome value and source, unit cost, marginal cost, caching and retries, budget compliance, verdict, confidence, gaps, and minimum correction.

Token line: `ACE-<n> <VERDICT> <CONTROL>`; use `BUDGET` for `EFFICIENT`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `VALUE`, `MARGINAL`, `CACHE`, `RETRY`, `COST`.

### 4. Marginal Cost, Caching, and Retries

Explain marginal spend versus value gain, cache hits/savings/pollution, retry count/cause/limits/waste, and the basis for stopping further spend; keep "saved" separate from "claimed saved".

### 5. Human Decisions

List only what needs Human confirmation: budget exceptions, cost basis, acceptance of outcome value, model/tool switching, or procurement.

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers "did this run buy verifiable outcome value without exceeding budget".
- Token, tool, time, outcome value, marginal cost, caching, retries, and budget compliance each have evidence.
- A cache hit, fewer calls, or task completion alone is not an efficiency conclusion.
- A third party can recompute the verdict from the usage table, rubric, and cost formula.
