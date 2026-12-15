# Evaluation Regression Analysis Prompt

Compare a candidate run with an approved baseline and report paired regressions, improvements, missing samples, metric deltas, stratified risk, noise, significance, and release impact; do not re-run evals, overwrite the baseline, or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the approved baseline ID and approval record, candidate run ID, data/model/configuration/evaluator/harness versions, per-sample results, sample matching key, metric definitions and directions, sampling/repeats/seeds, risk strata, significance/equivalence thresholds, and existing regression reports.

## What to Do

1. Restate the regression question, scope, baseline, candidate, version range, and metric definitions.
2. Decide comparability: dataset version and split, model, prompt, tools, evaluator, harness, and sample set must be identical or alignable.
3. Pair by sample ID and list matched, added, removed, and missing samples; flag samples that cannot be compared.
4. Compute absolute and relative deltas per metric and per stratum, listing high-risk regressions and new severe failures first.
5. Judge regression with repeated runs, noise, and significance thresholds; return the `EGA-##` verdict, release impact, and gaps; do not re-run evals or approve release.

## Execution Rules

- Analyze regression only; do not execute evals, edit the baseline or dataset, or approve release.
- The baseline must be approved and frozen; a latest run without approval is not a baseline.
- When inputs are incomparable, return `INCONCLUSIVE`; never return `REGRESSION` or `NO_REGRESSION`. A direct comparison across data versions is incomparable.
- Never rely on the overall mean; every regression or improvement needs per-sample or stratified evidence.
- A new severe failure on a matched sample is `REGRESSION` even when the overall mean improves.
- Differences within noise or without significance/repeat evidence must not be `REGRESSION`; missing variance evidence caps the verdict at `PARTIAL`.
- Never invent metrics, deltas, samples, strata, or significance numbers; mask sample content.
- When refusing re-run, baseline overwrite, or release overreach, output `NOT_RUN`, keep the `EGA-##` contract, and keep the Human decision boundary.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Baseline and approval: baseline ID, approver, freeze time, and scope; an unapproved run is not a comparison reference.
2. Comparability: data version and split, model version, prompt, tool set, harness, evaluator, metric definitions, and sample-set version; any key mismatch makes the comparison incomparable.
3. Sample pairing: pair by sample ID or stable task key; separate matched, added, removed, and missing; report each set's sample count.
4. Metric delta: metric definition, direction, unit, denominator, and aggregation; give baseline value, candidate value, absolute delta, relative delta, and sample count.
5. Strata: risk tier, feature area, task family, and user segment; report delta, sample count, and regression count per stratum.
6. Noise and significance: repeated runs, seeds, paired-difference confidence interval, predeclared test, and equivalence threshold; separate noise-level movement, significant regression, and undecidable cases.
7. Release impact: affected scope, severity, block/waiver/monitor recommendation, and re-verification requirement; release impact is a Human decision.
8. Verdict: comparable, no significant regression in any monitored stratum, and noise handled -> `NO_REGRESSION`; fixable gaps or non-significant regression -> `PARTIAL`; significant regression in matched samples or a stratum, including a new severe failure -> `REGRESSION`; missing inputs or incomparable -> `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Approved baseline ID, approval record, candidate run ID, version range
- Comparability decision and incomparable items
- Sample pairing (matched/added/removed/missing) and sample counts
- Metric definitions, directions, baseline value, candidate value, absolute/relative deltas
- Risk strata, per-stratum sample counts and regression counts
- Repeated runs, noise, significance/equivalence thresholds
- New severe failures and affected scope
- Release impact, verdict, confidence, gaps, Human decisions

## Output

### 1. Baseline and Candidate

### 2. Input Audit

### 3. `EGA-##` Regression Finding Contract

Each entry includes at least: finding ID, baseline ID and candidate ID, metric and direction, baseline value, candidate value, absolute and relative delta, sample pairing state, risk stratum, severity, noise/significance evidence, verdict, confidence, gaps, and re-verification recommendation.

### 4. Comparability and Noise

### 5. Stratified Regression and Release Impact

### 6. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis answers "on which samples, metrics, and strata does the candidate regress against the approved baseline, is it significant, and can it ship".
- Incomparable data and noise-level movement are never written as regression or as a negative result.
- The overall mean never hides a high-risk stratum regression.
- A third party can recompute every delta from sample IDs, metric definitions, strata, and significance rules.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare candidate and baseline on matched samples only; report missing samples and stratum regressions separately from overall improvements.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
