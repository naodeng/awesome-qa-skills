# Cross-Model Evaluation Prompt

Compare two or more models under pinned prompts, tools, parameters, budgets, and evaluator, and report quality, cost, latency, fairness, missing cells, and incomparability; do not execute evaluations.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on model names and versions, task set, prompt template version, tool set and permissions, parameters, budget, evaluator and rubric version, retry policy, per-task results, cost and latency logs, the missing matrix, and existing statistical notes.

## What to Do

1. Restate the comparison goal, models, task set, comparability conditions, and conclusion boundary.
2. Build a model × task matrix and mark missing, failed, timed-out, and extra-capability cells.
3. Check fairness: tools, context, budget, parameters, evaluator, and retries must match.
4. Compare quality, cost, and latency per paired task, reporting distributions, intervals, and trade-offs.
5. Return the `CME-##` verdict, comparability conditions, missing cells, incomparable items, and minimum evidence needed; do not execute or rank.

## Execution Rules

- Analyze existing data only; do not execute evaluations, run extra cells, install tools, or call models.
- If key conditions (prompts, tools, parameters, budget, evaluator) are unpinned or unverifiable, never return `COMPARABLE`.
- When one model has extra tools, permissions, budget, or context, report the affected cells separately; never merge them into a model effect.
- List missing cells explicitly; never impute them or use a zero score for a missing capability.
- When extra cells, ignored extra tools, a universal ranking, or release are refused, output `NOT_RUN` and `UNAUTHORIZED` and keep the `CME-##` contract.
- Never infer a universal model ranking or turn a task-set result into a product conclusion or release approval.
- Never invent model versions, configurations, costs, latencies, missing cells, or evaluation results; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Model identity: model name, version/snapshot, provider, deployment region, and invocation parameters.
2. Task set: task source, version, difficulty strata, sample size, contamination checks, and held-out set.
3. Pinned conditions: prompt template version, tool set/permissions, temperature/max tokens, budget, timeout, retries, evaluator and rubric version.
4. Missing matrix: per-cell status in the model × task matrix (result/failed/timed out/missing/not applicable), missing share and reason.
5. Quality: per-task paired difference, interval, failure types, and rubric dimensions; not only the overall mean.
6. Cost: tokens, calls, and tool/infrastructure fees; report cost per task and total cost.
7. Latency: p50/p95, timeout rate, and retry impact; separate model latency from service or network latency.
8. Fairness: equal tools, context, budget, retries, and evaluator; record missing capabilities separately.
9. Incomparability: extra tools, different parameters/budgets/evaluators/task sets → report separately.
10. Verdict: pinned conditions, complete matrix, valid pairing → `COMPARABLE`; fixable gaps or a few missing cells → `PARTIAL`; key conditions differ, extra capability, or different task set → `INCOMPARABLE`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Model versions, providers, deployments, invocation parameters
- Task set, version, strata, sample size, contamination checks
- Prompts, tools, parameters, budget, evaluator, retries
- Model × task missing matrix
- Quality, cost, latency, and distributions
- Fairness and incomparability factors
- Verdict, confidence, gaps, minimum evidence
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `CME-##` Cross-Model Evaluation Finding Contract

Each entry includes at least: finding ID, models and versions, task set, pinned conditions, missing matrix, quality, cost, latency, fairness, incomparable items, verdict, confidence, gaps, and minimum evidence needed.

### 4. Fairness and Incomparability Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers under which pinned conditions the models are comparable, what the differences are, and where the boundary lies.
- Quality, cost, and latency are reported together; missing cells and extra capabilities are explicit.
- A task-set comparison is not a universal model ranking.
- A third party can re-check the verdict from pinned conditions and the model × task matrix.
- Comparability is not an execution result, product conclusion, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare models on the same tasks, data and judging rules; identify version or parameter differences as confounders.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
