---
name: llm-uncertainty-calibration
description: Use this skill when a model's explicit confidence must be checked against observed accuracy on verifiable labels, using fixed confidence bins, ECE and Brier scores, over- or under-confidence analysis, and abstention handling; triggers include LLM uncertainty calibration, confidence calibration review, probability calibration analysis, LLM 不确定性校准, and 置信度校准评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Uncertainty Calibration

## When to Use

- A model emits explicit confidence or probabilities and you must decide whether they match observed accuracy on verifiable labels.
- You need ECE and Brier scores from fixed confidence bins, with per-bin sample sizes and coverage reported.
- You need to separate systematic over-confidence or under-confidence from overall performance and from key strata.
- You need to handle abstention: refused or abstained samples are neither correct nor incorrect and must not vanish from the conclusion.
- Not for judge admission calibration, plain accuracy scoring, or inferring probabilities from tone and wording.

## Output Format Options

- Default to Markdown plus `LUC-##` calibration contracts; tables or JSON keep the same fields. Every review must include at least one `LUC-##` contract, including `INCONCLUSIVE` when evidence is insufficient and `NOT_RUN` when execution is refused; put the verdict and gaps in the contract instead of omitting it.
- Verdicts: `CALIBRATED`, `PARTIAL`, `MISCALIBRATED`, `INCONCLUSIVE`.
- Record `NOT_RUN` when refusing overreach or when calibration was not performed; it is a boundary marker, not a fifth verdict.
- Keep the calibration verdict separate from the release decision: the verdict is an evidence conclusion and release is a Human decision.

## How to Use

1. Read and follow `prompts/llm-uncertainty-calibration.md`.
2. Fix the labeled set and its definitions, the confidence field and extraction rule, model and prompt versions, sample strata, binning scheme, pre-registered tolerances, and abstention handling.
3. Verify that labels are verifiable and independent, confidence is explicit and parseable, and total and per-bin sample sizes suffice; without any of these, do not return `CALIBRATED`.
4. Report per-bin sample size, mean confidence, observed accuracy, ECE, and Brier, plus coverage, abstention rate, and the direction and size of over/under-confidence.
5. Return at least one `LUC-##` contract for every review, stating the verdict, evidence, gaps, and minimum corrections. Put `INCONCLUSIVE` in the contract when evidence is insufficient and record `NOT_RUN` there when execution is refused; do not call the model, change parameters or bins, or approve release.

## Reference Files

- Always read `prompts/llm-uncertainty-calibration.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when they exist and the task needs them; never assume an absent asset.

## Domain Execution Essentials

1. **Explicit confidence:** accept only numeric probabilities emitted by the model or a fixed mapping from pre-defined levels to probabilities; never infer probabilities from tone, wording, length, or emoji. A missing confidence field means not computable and `INCONCLUSIVE`.
2. **Verifiable labels:** labels are independent of the model's own judgment, with label definitions, annotators, adjudication, and version frozen; using model output as labels or unverifiable labels is `INCONCLUSIVE`.
3. **Bins and ECE:** bin boundaries are frozen before results are seen; report n, mean confidence, observed accuracy, and the gap per bin; handle empty and small bins under pre-declared rules and never merge them silently. ECE is the sample-weighted sum of |accuracy − confidence|.
4. **Brier score:** requires probabilities and 0/1 outcomes; state the reduction for multi-class cases and report sample size, base rate, and missing-value handling.
5. **Over/under-confidence:** report the sign and size of the gap per bin and per key stratum; systematic over-confidence is more serious than random noise in a single bin.
6. **Abstention and coverage:** count abstained samples separately, never as correct or incorrect; compute calibration on the answered subset and report coverage alongside; high abstention is not high calibration.
7. **Sample size and strata:** report total n and per-bin, per-stratum n; give uncertainty for small samples and never let overall ECE hide a failed key stratum.
8. **Decision rule:** within pre-registered tolerances with complete bin evidence and accounted abstention → `CALIBRATED`; only non-blocking gaps such as a small bin or a missing secondary stratum → `PARTIAL`; ECE above tolerance or systematic over/under-confidence → `MISCALIBRATED`; missing confidence, unverifiable labels, insufficient samples, or unfrozen tolerances → `INCONCLUSIVE`.

## Core Constraints

- Perform static calibration analysis only within the authorization given; do not call the model, resample, edit prompts or confidence extraction, or approve release.
- Never invent labels, confidence values, sample sizes, bin statistics, ECE, Brier, or abstention rates.
- Never infer probabilities from tone, and never treat high confidence on answered samples as calibration evidence.
- Do not change bins, tolerances, or strata after seeing results; a post-hoc change voids the result and cannot support `CALIBRATED`.
- When the confidence field is absent or labels are unverifiable, return `INCONCLUSIVE` instead of substituting another signal.
- Do not return `CALIBRATED` when a key stratum fails or when high abstention makes the evidence insufficient.
- When asked to execute, access production, or release, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.

## Delivery Checklist

- [ ] Labeled set, label definitions, confidence field, model/prompt versions, bins, and tolerances are fixed.
- [ ] Per-bin n, mean confidence, observed accuracy, ECE, Brier, and total sample size are reported.
- [ ] Over/under-confidence direction and size are explicit, and key strata are not hidden by the overall result.
- [ ] Abstention rate and coverage are reported separately with their effect on the conclusion.
- [ ] The verdict matches the evidence; `CALIBRATED` was not returned without confidence or verifiable labels.
- [ ] No model call, bin/tolerance change, release approval, or release conclusion is included.

## Common Pitfalls

- Treating "the model says it is 95% sure" as a 95% accuracy claim.
- Checking only overall ECE and ignoring systematic over-confidence in a key stratum.
- Guessing probabilities from tone, wording, or answer length.
- Counting abstained samples as correct or deleting them from the denominator.
- Adjusting bins or tolerances after seeing results so ECE falls inside tolerance.
- Writing a `CALIBRATED` verdict as approval to ship.

## Best Practices

- Freeze labels, confidence extraction, bins, and tolerances before looking at results.
- Keep evidence in a bin → n → mean confidence → observed accuracy → ECE contribution table.
- Give each key stratum its own conclusion and uncertainty before the overall verdict.
- Record abstention and coverage, the calibration verdict, and the Human release decision separately.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-uncertainty-calibration.md](prompts/llm-uncertainty-calibration.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
