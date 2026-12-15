# AI Quality Drift Detection Prompt

Detect whether post-release AI quality drifted from a frozen baseline: compare input distributions and outcome-quality distributions, control sample-structure change, and return a verdict and response recommendation against pre-registered thresholds; do not roll back or change traffic.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the frozen baseline, current stratified sample, task types, model/data/configuration versions, evaluator version, sampling policy, metric definitions, and pre-registered thresholds.

## What to Do

1. Restate the detection goal, baseline version, current window, task scope, and decision boundary.
2. Align baseline and current-sample strata; check sample size, sampling bias, and missing items.
3. Compare input and outcome-quality distributions; compute within-stratum change, overall change, and uncertainty.
4. Check drift signals, thresholds, confounders, and alternative explanations.
5. Return the `AQD-##` verdict, evidence, gaps, confidence, and minimum response recommendation; do not execute or approve.

## Execution Rules

- Detect and analyze only; do not roll back, switch models, change traffic, edit thresholds, or delete or edit baseline evidence.
- Return `DRIFTED` only when a reproducible within-stratum quality drop crosses the pre-registered threshold.
- Overall change, traffic-mix change, time correlation, or a single anomalous sample alone is never `DRIFTED`.
- Without a baseline, versions, stratified samples, or thresholds, never return `STABLE`; a missing critical item is `INCONCLUSIVE`.
- Never invent samples, metrics, thresholds, confidence intervals, versions, or alerts; mask production data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Baseline: task set, data/model/configuration/evaluator versions, sampling, metric definitions, freeze time, and approval.
2. Current sample: window, sampling policy, strata and weights, sample size, missing items, and bias.
3. Input distribution: task type, length, language, difficulty, source, multi-turn structure, and tool use.
4. Outcome quality: correctness, faithfulness, citation/tool results, format, refusal, and failure types compared by stratum.
5. Drift signals: magnitude, direction, persistence, cross-stratum consistency, confidence intervals, and effect size.
6. Thresholds: pre-registered value, direction, multiple comparisons, probability of crossing, and signs of post-hoc edits.
7. Confounders: traffic mix, evaluator/data/index/prompt/configuration/upstream changes, and sampling bias.
8. Verdict: within-stratum quality stable and change explained by known confounders → `STABLE`; drift signs with insufficient evidence or thresholds, requiring a narrowed claim → `PARTIAL`; significant within-stratum drop crossing the pre-registered threshold with confounders excluded or quantified → `DRIFTED`; insufficient baseline/versions/samples/thresholds → `INCONCLUSIVE`.
9. Response: review scope, stop-loss options, observations, and Human decision points; never write it as already rolled back or released.

## Minimum Coverage Checklist

- Frozen baseline, current stratified sample, task scope, versions
- Input and outcome-quality distribution comparison
- Drift signals, pre-registered thresholds, uncertainty, and effect size
- Confounders and alternative explanations
- Verdict, confidence, gaps, minimum response recommendation
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `AQD-##` Quality Drift Finding Contract

Each entry includes at least: finding ID, baseline/current-sample versions, strata and sample sizes, input-distribution difference, outcome-quality difference, drift signals, thresholds and uncertainty, confounders, verdict, confidence, gaps, and response recommendation.

### 4. Drift Evidence and Uncertainty

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis states whether quality drifted from the baseline, how large the change is, whether thresholds were crossed, and what else can explain it.
- Overall change, traffic-mix change, or time correlation is not written as model degradation.
- Drift, sample gaps, confounders, and uncertainty are explicit.
- Conclusions are re-checkable by a third party from the baseline, stratified sample, and thresholds.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare quality signals on matched traffic strata and model versions; report composition shifts separately from model attribution.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
