# LLM Judge Calibration Prompt

Assess a judge's confusion matrix, stratified error, and abstention rate on a frozen human-labeled set and an independent calibration set, and return admission evidence against pre-agreed risk thresholds; do not tune.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Frozen human-labeled set: version, fingerprint, label definitions, annotators, adjudication, change history.
- Judge config: version, prompt, rubric, model/parameters, run timestamp.
- Data splits: provenance, sample IDs, fingerprints, and freeze time for tuning, calibration, and holdout sets.
- Risk strata: severity, category, language, length, and any other pre-declared stratum.
- Risk thresholds and admission criteria: severe-error ceiling, per-stratum floor, abstention ceiling, overall gate, and the time they were agreed.
- Authorization: whether running the judge, tuning, changing thresholds, or approving admission is permitted.

## What to Do

1. Restate the calibration goal, labeled set, judge config, data splits, thresholds, and authorization state.
2. Verify independence: is the calibration set independent of tuning data, and was the holdout contaminated by tuning or threshold changes.
3. Check label freezing, sample size, per-stratum sample size, and handling of missing or abstained samples.
4. Aggregate the overall and stratified confusion matrix, severe-error misses, and abstention rate, and compare each item with the pre-frozen thresholds.
5. Return the `LJC-##` verdict, gaps, and minimum corrections; do not tune, change thresholds, or approve admission.

## Execution Rules

- Static calibration review only within the authorization given: do not run the judge, tune, edit the prompt/rubric/thresholds, relabel data, or approve admission/release.
- Never tune repeatedly on the holdout; if found, void the result, mark `INCONCLUSIVE`, and require a re-run on untouched data.
- Thresholds and strata are frozen before results are seen; any post-hoc change is a violation and cannot support `CALIBRATED`.
- Every metric states its sample size, counts, and source; no `CALIBRATED` without a confusion matrix and stratified results.
- High overall accuracy cannot offset missed severe errors or a failed stratum; a missed severe error is always `UNCALIBRATED`.
- Report the abstention rate overall and per stratum; high abstention is not a pass and can make evidence insufficient or fail admission.
- Never invent labels, samples, counts, confusion matrices, stratified results, thresholds, or judge outputs; keep facts, inferences, verdicts, and Human decisions separate.
- When asked to tune, change thresholds, accept on the holdout, or approve admission directly, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.
- For production, privacy, or security work, use masked samples, least privilege, and isolation.

## Domain Operations and Decisions

1. **Frozen labels:** versioned and immutable; label definitions, annotators, adjudication, disputed samples, and change records are complete.
2. **Independent calibration set:** separate from tuning/dev data; record split fingerprints and sample IDs; the holdout must not inform tuning, prompt edits, or threshold choices.
3. **Confusion matrix:** per-class/grade TP/FP/FN/TN counts, accuracy, recall, and severe-error misses; state class mapping and merge rules for multi-class labels.
4. **Stratified error:** report error, sample size, and severe-error misses by pre-declared strata; flag uncertainty in small strata and never merge them silently.
5. **Risk thresholds:** compare item by item with the pre-frozen severe-error ceiling, per-stratum floor, abstention ceiling, and overall gate; missing thresholds are a gap.
6. **Abstention rate:** overall and per stratum; abstained samples are neither correct nor incorrect and are reported separately with their impact on the gate.
7. **Admission rule:** all mandatory thresholds met with independent, sufficient evidence → `CALIBRATED`; high overall but missed severe errors or a failed gate → `UNCALIBRATED`; only non-blocking gaps → `PARTIAL`; insufficient evidence, unfrozen labels, contaminated data, or post-hoc thresholds → `INCONCLUSIVE`.
8. **No tuning on the holdout:** no tuning, early stopping, prompt edits, or threshold selection may touch the calibration/holdout data; a violation voids the result.

## Minimum Coverage Checklist

- Frozen labeled-set version, label definitions, annotators, adjudication
- Judge config version and run record
- Calibration/tuning/holdout independence and fingerprints
- Overall and per-class confusion matrix
- Stratified error, severe-error misses, sample sizes
- Overall and per-stratum abstention rate
- Pre-agreed risk thresholds and admission criteria
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Calibration Goal and Authorization

### 2. Input Audit

### 3. `LJC-##` Judge Calibration Finding Contract

Each entry includes at least: contract ID, labeled-set version, judge config, data splits and independence, confusion matrix, stratified error, severe-error misses, abstention rate, threshold comparison, verdict, confidence, gaps, and minimum corrections.

### 4. Independence and Threshold Boundary

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible; tables/JSON use the same fields and enums.

## Quality Requirements

- The conclusion answers "does this judge meet the pre-agreed risk thresholds on an independent calibration set", not "is the overall score high".
- Severe-error misses are checked separately and block admission; overall accuracy cannot cover them.
- Calibration-set independence, threshold freezing, and data fingerprints are reproducible; the holdout was not tuned on.
- A third party can recompute the conclusion from stratum → counts → error → threshold.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compute confusion matrices and abstention by risk stratum on the frozen independent set; do not decide admission without preset thresholds.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
