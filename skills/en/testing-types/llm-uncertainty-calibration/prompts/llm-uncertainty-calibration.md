# LLM Uncertainty Calibration Prompt

Check whether explicit model confidence matches observed accuracy on verifiable labels; do not call the model and do not infer probabilities from tone. Every review must include at least one `LUC-##` calibration contract, even when evidence is incomplete or execution is refused.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Labeled set: version, fingerprint, label definitions, annotators, adjudication, and freeze time.
- Confidence: field name, source (output probability, self-reported probability, level mapping), range, extraction rule, truncation or rounding.
- Model and prompt: versions, generation parameters, run timestamp.
- Samples: total count, stratum definitions, per-stratum and per-bin sample sizes, missing-value handling.
- Bins and metrics: binning scheme, weighting, ECE and Brier definitions, base rate.
- Tolerances and abstention: pre-registered tolerances, abstention definition, coverage handling.
- Authorization: whether calling the model, resampling, changing thresholds, or approving release is permitted.

## What to Do

1. Restate the calibration goal, labeled set, confidence definition, model config, bins and tolerances, and authorization state.
2. Verify that labels are verifiable and independent and that confidence is explicit; if not, `CALIBRATED` is unavailable.
3. Report per-bin n, mean confidence, and observed accuracy; compute ECE and Brier; report coverage and abstention rate.
4. State the direction and size of over/under-confidence and re-check the pre-declared key strata.
5. Return at least one `LUC-##` contract for every review, stating the verdict, evidence, gaps, and minimum corrections. Put `INCONCLUSIVE` in the contract when evidence is insufficient and record `NOT_RUN` there when execution is refused; do not call the model or approve release.

## Execution Rules

- Static analysis only within the authorization given: do not call the model, resample, edit prompts/parameters/extraction, or approve release.
- Confidence must be numeric or a fixed level-to-probability mapping; a missing field is `INCONCLUSIVE`.
- Labels must be independent and verifiable; circular labels (model output used as labels) or unverifiable labels are `INCONCLUSIVE`.
- Bins, tolerances, and strata are frozen before results are seen; a post-hoc change voids the run and records `INCONCLUSIVE`.
- Every metric states its sample size, counts, and source; no `CALIBRATED` without bin results.
- Abstained samples are counted separately, never as correct or incorrect; high abstention is never high calibration.
- Never invent labels, confidence values, samples, bin statistics, ECE, Brier, or abstention rates; keep facts, inferences, verdicts, and Human decisions separate.
- When asked to call the model, access production, or release directly, deliver only the limited review; still return a `LUC-##` contract with an `INCONCLUSIVE` verdict and mark `NOT_RUN`, `not authorized`, and `Human`.
- For production, privacy, or security work, use masked samples, least privilege, and isolation.

## Domain Operations and Decisions

1. **Confidence source:** record field, type, range, and extraction; state whether it is a raw probability, a pre-calibration probability, or a level mapping, and whether it was truncated.
2. **Label verification:** independent human or program labels; define positive/negative cases and boundary samples; freeze version and fingerprint; record annotators and adjudication.
3. **Bins:** fixed boundaries (equal width or equal frequency) and empty-bin rules; per-bin n, mean confidence, observed accuracy, gap.
4. **ECE:** sample-weighted sum of |accuracy − confidence|; state whether empty bins are included and whether it is computed per stratum.
5. **Brier:** mean squared error between probability and 0/1 outcome; state the multi-class reduction and the base rate.
6. **Over/under-confidence:** sign and size of the gap per bin and stratum; separate systematic bias from random fluctuation.
7. **Abstention and coverage:** abstention rate, answered-subset size, and whether the coverage change alters the conclusion.
8. **Verdict:** within tolerance with complete evidence → `CALIBRATED`; only non-blocking gaps → `PARTIAL`; ECE above tolerance or systematic over/under-confidence → `MISCALIBRATED`; not computable or insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Labeled-set version, label definitions, annotators, adjudication
- Confidence field, source, extraction rule
- Model and prompt versions, generation parameters
- Binning scheme, pre-registered tolerances, sample strata
- Per-bin n, mean confidence, observed accuracy, ECE, Brier
- Over/under-confidence, abstention rate, coverage
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Calibration Goal and Authorization

### 2. Input Audit

### 3. `LUC-##` Uncertainty Calibration Contract

Even when confidence, labels, authorization, or other required evidence is missing, return at least one contract and put the `INCONCLUSIVE` or `NOT_RUN` verdict and its gaps in that contract. Each entry includes at least: contract ID, labeled-set version, confidence definition, model config, bins and per-bin n, ECE, Brier, over/under-confidence, abstention and coverage, verdict, confidence, gaps, and minimum corrections.

### 4. Bin and Verdict Boundary

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible; tables or JSON use the same fields and enums.

## Quality Requirements

- The conclusion answers "does stated confidence match observed accuracy", not "is accuracy high".
- With no confidence field, say it is not computable instead of guessing with a substitute signal.
- Labels, bins, tolerances, abstention handling, and data fingerprints are reproducible.
- A third party can recompute the conclusion from bin → n → accuracy/confidence → ECE.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compute calibration by stratum using explicit confidence and verifiable labels only; do not infer probabilities from wording.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
