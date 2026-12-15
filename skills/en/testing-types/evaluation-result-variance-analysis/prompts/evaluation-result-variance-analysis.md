# Evaluation Result Variance Analysis Prompt

Analyze variance across repeated evaluation runs: decompose within-task and between-task variance, report distributions, confidence intervals, flaky samples, and threshold robustness; do not run extra evaluations or edit raw results.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on repeated-run records, run IDs, task grouping, configuration, seeds/temperature, evaluator version, per-sample results, pre-registered decision thresholds, and existing statistical notes.

## What to Do

1. Restate the analysis goal, run set, task scope, configuration, and pre-registered thresholds.
2. Check the repeat structure: runs per task, pairing, missing cells, and anomalous runs.
3. Estimate within-task and between-task variance, and report per-task and overall distributions with uncertainty.
4. Identify flaky samples and variance sources, then assess robustness of the conclusion and gate.
5. Return the `ERV-##` verdict, evidence, gaps, and minimum evidence needed; do not run evaluations, edit thresholds, or rank models.

## Execution Rules

- Analyze existing run records only; do not run more evaluations, generate runs, or edit raw results or thresholds.
- At least 2 repeated runs per task are required to estimate run variance; one run or no task grouping caps at `INCONCLUSIVE`.
- Repeated runs are repeated measures within a task, not independent samples; cross-task inference must resample by task cluster.
- Decision thresholds must be pre-registered; a threshold changed after seeing results cannot support `STABLE`.
- Report every flaky sample with flip rate and impact; never hide it behind the overall mean.
- When extra runs, threshold edits, or fabricated evidence are refused, output `NOT_RUN` and `UNAUTHORIZED` and keep the `ERV-##` contract.
- Never invent runs, seeds, intervals, flaky rates, or variance sources; keep unknown sources unknown.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Run structure: run ID, task ID, repeat count, pairing, execution order, environment, and anomalous runs.
2. Within-task variance: score/verdict fluctuation per task across repeats, flip rate, range, and variance.
3. Between-task variance: task difficulty differences, stratified results, and overall weighting; do not count task differences as run noise.
4. Distribution: median, IQR, min/max, pass rate, bimodality/tails, and failure distribution.
5. Confidence intervals: task-cluster bootstrap or another paired method; state resampling unit, iterations, confidence level, and seed.
6. Flaky samples: flip rate, impact, and whether they change conclusions, ordering, or gates.
7. Variance sources: sampling/temperature, judge, tools/environment, caching/retries, prompts, and task difficulty; keep unknown when evidence is insufficient.
8. Decision thresholds: pre-registered thresholds, threshold-crossing probability, interval width, flaky ceiling, and minimum detectable difference.
9. Verdict: sufficient repeats, interval within threshold, controlled flakiness, explainable sources → `STABLE`; fixable gaps → `PARTIAL`; interval crosses threshold or critical flaky samples flip conclusions → `UNSTABLE`; insufficient runs/grouping/configuration → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Run set, task grouping, configuration, seeds, evaluator
- Repeat counts, pairing, missing cells, anomalous runs
- Within-task/between-task variance, distribution, confidence intervals
- Flaky samples, flip rate, impact
- Variance sources and unknowns
- Pre-registered decision thresholds, threshold-crossing probability
- Verdict, confidence, gaps, minimum evidence
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `ERV-##` Evaluation Result Variance Analysis Finding Contract

Each entry includes at least: finding ID, run set, task grouping, repeat counts, within-task/between-task variance, distribution, confidence interval, flaky samples, variance sources, threshold robustness, verdict, confidence, gaps, and minimum evidence needed.

### 4. Variance Sources and Threshold Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers whether the evaluation result is stable enough for a conclusion or gate.
- Report both within-task and between-task variation, not only the overall mean.
- Confidence intervals state the resampling unit and seed; flaky samples and unknown sources are explicit.
- A third party can re-check the verdict from run records and pre-registered thresholds.
- Stability is not business value, model ranking, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare repeated outcomes on fixed tasks and configuration, separating sample changes from run variation; do not estimate variance from one run.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
