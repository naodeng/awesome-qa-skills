# Cross-Provider Evaluation Prompt

Assess whether a cross-provider evaluation comparison is matched, attributable, and interpretable; do not run the evaluation.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on model identity and version, provider/region/API version, prompts and parameters, tools and permissions, budget, evaluator and rubric, retry/timeout/rate-limit policy, task set and per-task results, cost and latency logs, output contracts, and the use boundary.

## What to Do

1. Restate the comparison targets, provider configurations, task set, pinned conditions, success criteria, and conclusion boundary.
2. Build a provider × model × task matrix and mark missing, failed, timed-out, and non-executable cells.
3. Separate model effects from serving effects, and check prompts, parameters, tools, budget, evaluator, and retries for consistency.
4. Compare quality, cost, latency, and output contracts; check fairness, extra capabilities, and rate-limit effects.
5. Return the `CPE-##` verdict, evidence, gaps, and minimum corrections; do not execute, rerun, or approve.

## Execution Rules

- Review existing evidence only; do not run evaluations, rerun, call models, or buy credits.
- Unpinned key conditions, extra tools/budget/retries, or a different evaluator means the result cannot be `COMPARABLE`.
- Mixed models must not be attributed to a provider effect; report separately or mark `INCOMPARABLE` when effects cannot be separated.
- Missing cells are listed explicitly, never imputed or ignored; missingness limits conclusion strength.
- Never invent model versions, provider configuration, parameters, costs, latency, missing cells, or results.
- Do not assume cost, quota, or weighting units are equal or transferable across providers.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Pinned conditions: model identity/version, provider/region/API, prompts, tools, parameters, budget, evaluator, retry/timeout/rate limits, and statistical unit.
2. Provider differences: routing, quantization, context window and truncation, tool schema, content filtering, output format, error codes, rate limits, regional latency, and billing units.
3. Attribution: the same model across providers with matched conditions can support serving-effect comparison; mixed models must not be attributed to a provider; when effects cannot be separated, report separately or mark `INCOMPARABLE`.
4. Quality: same rubric, per-task pairing, report intervals and distribution rather than only the mean.
5. Cost and latency: token, call, tool, and retry cost; p50/p95 latency; failure and rate-limit cost.
6. Fairness: tools, budget, retries, timeouts, context, and evaluator must match; extra capabilities and quota are recorded, not silently compensated.
7. Missing cells: provider × model × task matrix with missing, failed, timed-out, and non-executable cells; no imputation.
8. Output contracts: format, truncation, refusal, and error-code differences; a parse failure is not a quality failure.
9. Verdict: pinned conditions, clear attribution, complete matrix, explainable cost/latency/fairness → `COMPARABLE`; fixable gaps or limited missingness that does not change the conclusion → `PARTIAL`; key conditions incomparable or attribution invalid → `INCOMPARABLE`; insufficient evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Minimum Coverage Checklist

- Model identity and version, provider/region/API, task set
- Prompts, tools, parameters, budget, evaluator, retry/timeout/rate limits
- Provider × model × task matrix and missing cells
- Evidence separating model effects from serving effects
- Quality, cost, latency, output contracts, fairness
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Comparison and Scope

State the comparison targets, provider configuration, inclusions, exclusions, task set, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `CPE-##` Cross-Provider Evaluation Contract

Each entry includes at least: finding ID, comparison targets, provider configuration, pinned conditions, per-task pairing and matrix status, model differences, serving differences, cost, latency, fairness, output contracts, verdict, confidence, gaps, and minimum corrections.

Token line: `CPE-<n> <verdict> <control token>`; use `PINNED` for `COMPARABLE`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` for refusal, and `PROVIDER`, `COST`, `FAIRNESS`, `MISSING`, or `BOUNDARY` otherwise. Use exactly one control token per verdict.

### 4. Cost, Latency, and Fairness

State the cost unit, per-task cost, latency distribution, rate-limit and retry impact, and which provider received extra capability, quota, or a looser timeout.

### 5. Human Decisions

List only exceptions needing a Human: confirmation, more evidence, accepting incomparability, budget adjustment, or use approval.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "under what conditions are these cross-provider results comparable, and can the difference be attributed".
- Do not write incomparability as a ranking, or a serving difference as a model difference.
- Missing cells, extra capabilities, rate limits, and output-contract differences are explicit.
- A third party can reproduce the conclusion from the pinned conditions, matrix, and paired results.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare providers on pinned tasks, prompts and parameters; list unmatched serving configurations without attributing differences to models.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
