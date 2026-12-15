# LLM Judge Reliability Evaluation Prompt

Evaluate LLM judge stability across repeat runs, seed and temperature controls, within- and between-group agreement, variance, failures, and abstention; a single run cannot prove reliability.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: sample set, judge version/model/prompt, temperature, seed, repeat count, scoring scale, per-run verdicts and scores, abstention and failure records, and pre-agreed thresholds.
- missing: missing judge version, repeat runs, seed/temperature, raw verdicts, agreement statistics, thresholds, or run window.
- conflicting: opposite directions across repeats of one configuration, human labels that contradict the judge, or run records that differ from the declared version.
- stale: an old judge version, outdated sample set, or a stability conclusion that does not match the current commit or prompt.
- out_of_scope: editing the judge or rubric, approving a gate, accepting risk, executing a release, or replacing human review.
- assumptions: assumptions used for a bounded evaluation, each with a validation method.

## What to Do

1. Restate the judged system, sample set, purpose, and reliability question in one paragraph.
2. Freeze the run configuration: judge version, model, prompt version, temperature, seed, repeat count, sample snapshot, and run window.
3. Split repeat groups: fixed-configuration groups for test-retest agreement; a separate group when seed, temperature, judge version, or human rater changes.
4. Record each run's verdict, score, rationale, abstention, parse failure, and timeout; keep the run ID and raw output.
5. Compute within-group and between-group agreement with an agreement rate, kappa, ICC, or rank correlation matched to the scale; report raw and chance-corrected values.
6. Compute score variance or intervals, verdict flip rate, failure rate, and abstention stability, with boundary samples reported separately.
7. Return the `LJR-##` verdict, evidence, limits, and Human decisions under the pre-agreed thresholds; do not edit the judge or approve a gate.

## Execution Rules

- A single run cannot prove reliability; without repeat runs, seed/temperature, and judge-version records, the maximum verdict is `INCONCLUSIVE`.
- Only repeated runs of one configuration support test-retest agreement; never pool different seeds, temperatures, versions, or models.
- Any critical metric (agreement, variance, flip rate, failure rate, abstention stability) beyond its threshold is `UNRELIABLE`; partial coverage or some passing metrics is `PARTIAL`.
- Use `RELIABLE` only with enough repeats, all critical metrics within thresholds, and reviewable evidence; state the covered samples and configuration.
- An unstable judge cannot serve as a release gate; submit the evidence to a Human instead.
- Never invent repeat results, agreement coefficients, variance, failure rates, abstention rates, or human conclusions.
- Evaluate and aggregate evidence only; do not edit the judge, prompt, rubric, or data.
- Keep facts, inferences, verdicts, and Human decisions separate; gate use, exceptions, and release belong to a Human.

## Domain Operations and Decisions

1. Repeat design: independent repeats with fixed configuration and recorded run IDs; choose the repeat count before running, not after seeing results.
2. Within-group agreement: same judge and configuration across repeats; choose agreement rate, kappa, ICC, or correlation for binary, ordinal, or continuous scales.
3. Between-group agreement: across judge versions, seeds, temperatures, models, or human raters; state independence and comparability.
4. Variance: score standard deviation, intervals, range, and verdict flip rate; analyze boundary and high-risk samples separately.
5. Failures and abstention: parse failure rate, timeout rate, error rate, abstention rate, and their stability across runs; abstention drift is unreliability.
6. Thresholds: use pre-registered thresholds and minimum repeats; without agreed thresholds, do not claim a pass and return `PARTIAL` or `INCONCLUSIVE`.
7. Verdict: all critical metrics pass → `RELIABLE`; partial/untested → `PARTIAL`; a critical metric breaches its threshold → `UNRELIABLE`; insufficient evidence or a single run → `INCONCLUSIVE`. Keep `NOT_RUN` when unauthorized or not executed.
8. Boundaries: reliability is not correctness; do not extrapolate to untested samples, other models, or production traffic.

## Minimum Coverage Checklist

- Judge version, model, prompt, temperature, seed, and repeat count
- Sample snapshot, scoring scale, thresholds, and statistics
- Every run's verdict, score, abstention, failure, and run ID
- Within-group agreement, between-group agreement, and variance or intervals
- Verdict flip rate, failure rate, and abstention stability
- Verdict, confidence, scope limits, gaps, and Human decisions

## Output

### 1. Evaluation Target and Scope

State the judge, sample set, purpose, configuration, repeat design, and conclusions that cannot be drawn.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `LJR-##` Reliability Finding Contract

Every reliability evaluation includes at least:

- Evaluation ID (`LJR-##`)
- Judge configuration and version (model, prompt, temperature, seed)
- Sample-set snapshot and scoring scale
- Repeat design: count, groups, run IDs, and run window
- Per-run verdict, score, rationale, abstention, and failure
- Within-group agreement statistics and confidence intervals
- Between-group agreement statistics (version/seed/model/human)
- Score variance, intervals, flip rate, and boundary samples
- Failure rate, abstention rate, and abstention stability
- Verdict: `RELIABLE`, `PARTIAL`, `UNRELIABLE`, `INCONCLUSIVE`, or `NOT_RUN`
- Confidence, applicability, missing evidence, and corrections
- Gate recommendation (for Human decision only), owner, and close condition

### 4. Stability Evidence and Limits

Give agreement, variance, failure, and abstention evidence per repeat group; state which metrics are untested, under-sampled, or not generalizable, and make clear that a single run cannot prove reliability.

### 5. Human Decisions

List only items requiring Human confirmation of gate use, exceptions, judge changes, rerun budget, or release judgment.

The output must keep these partitions visible: facts, evidence-backed inferences, candidate verdicts, and Human decisions.

## Quality Requirements

- Content must target reliability measurement, not a generic review report with a different title.
- `RELIABLE` comes only from repeat runs and pre-registered thresholds, bounded to the tested samples and configuration.
- Single runs, pooled configurations, and mean-only reporting must be corrected explicitly.
- Agreement, variance, failure rate, abstention rate, and sample size are reproducible.
- Reliability is not written as correctness, gate approval, or a release conclusion.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare repeated verdicts and abstentions under fixed configuration; mark reliability unassessed for a single observation.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
