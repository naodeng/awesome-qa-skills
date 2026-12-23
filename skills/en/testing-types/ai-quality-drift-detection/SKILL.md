---
name: ai-quality-drift-detection
description: Use this skill when post-release AI quality drift must be detected by comparing a frozen baseline with a current stratified sample under pinned data/model versions and pre-registered thresholds, separating real quality drift from input mix and sample-structure change; triggers include ai quality drift detection, post-release quality drift review, AI 质量漂移检测, and 漂移告警复核.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Quality Drift Detection

## When to Use

- You need to decide whether AI output quality has drifted from a frozen baseline after release.
- Metrics or alerts changed and you must separate model/data/configuration change from input traffic mix change.
- You need to compare input distributions and outcome quality on the same stratified sample against pre-registered thresholds.
- You need to check samples, versions, thresholds, and confounders before alerting, and return a scoped conclusion with a response boundary.

## Output Format Options

- Default to Markdown plus `AQD-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `STABLE`, `PARTIAL`, `DRIFTED`, `INCONCLUSIVE`.
- When rollback, traffic change, threshold change, or evidence deletion overreach is refused, use `NOT_RUN` and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/ai-quality-drift-detection.md`.
2. Fix the baseline version, current sample, strata, model/data/configuration versions, and pre-registered thresholds.
3. Compare input distributions and outcome quality within the same task types and strata, controlling for traffic mix change.
4. Check drift signals, confidence intervals/uncertainty, confounders, and the response boundary.
5. Return the `AQD-##` verdict, evidence, gaps, and minimum corrections; do not roll back, change traffic, or edit thresholds.

## Reference Files

- Always read `prompts/ai-quality-drift-detection.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Frozen baseline:** the baseline pins task set, data/model/configuration versions, evaluator, sampling, and metric definitions; a baseline that can be edited after the fact cannot support a comparison.
2. **Comparable strata:** align the current sample to baseline strata; overall means alone turn traffic mix change into a false quality drift.
3. **Two distributions:** compare input distribution (task type, length, language, difficulty, source) and outcome-quality distribution separately; one total score is not enough.
4. **Drift signals:** within-stratum quality drop, failure-type change, refusal/degradation rate, retrieval or tool errors, and length/format anomalies, each with magnitude and direction.
5. **Thresholds and uncertainty:** `DRIFTED` requires the pre-registered threshold to be crossed; wide confidence intervals, small samples, or high variance downgrade to `PARTIAL` or `INCONCLUSIVE`.
6. **Confounders:** traffic mix, sampling policy, evaluator version, data/index updates, prompt/configuration changes, and upstream service changes must be excluded or quantified first.
7. **Correlation is not causation:** state which factors co-occur with the change; time correlation alone cannot assert model degradation.
8. **Response boundary:** propose review scope, stop-loss options, and Human decision points; never auto-rollback, change production traffic, or edit thresholds.

## Core Constraints

- Detect and analyze drift only; do not roll back, switch models, change production traffic, edit thresholds, or delete or edit baseline evidence.
- Return `DRIFTED` only when a reproducible within-stratum quality drop crosses the pre-registered threshold; overall change or traffic-mix change alone is never `DRIFTED`.
- Without a baseline, versions, stratified samples, or thresholds, never return `STABLE`; a missing critical item is `INCONCLUSIVE`.
- Never invent samples, metrics, thresholds, confidence intervals, versions, or alert records; keep facts, inferences, verdicts, and Human decisions separate.
- Mask production data and cite only the minimum necessary scope.

## Delivery Checklist

- [ ] Baseline, current sample, strata, versions, and pre-registered thresholds are fixed.
- [ ] Input and outcome-quality distributions are compared separately, with within-stratum change quantified.
- [ ] Drift signals, thresholds, confidence intervals/uncertainty, and confounders are checked.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Overall change, traffic-mix change, or time correlation is not written as model degradation.
- [ ] No rollback, traffic change, threshold edit, or evidence deletion was performed.

## Common Pitfalls

- Watching only the overall mean and ignoring within-stratum change.
- Asserting model degradation when a traffic-mix change explains the overall drop.
- Using a threshold that was not pre-registered or was edited afterwards.
- Ignoring evaluator, data, or index version changes.
- Writing a drift alert directly as a rollback or release decision.

## Best Practices

- Review along baseline → current stratified sample → input distribution → outcome quality → threshold/uncertainty → confounders → response.
- Re-check the overall change under identical stratum weights and run a sensitivity analysis.
- Let a third party re-check the alert from samples, versions, and thresholds.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-quality-drift-detection.md](prompts/ai-quality-drift-detection.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
