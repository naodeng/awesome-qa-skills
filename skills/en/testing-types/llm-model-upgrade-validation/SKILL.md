---
name: llm-model-upgrade-validation
description: Use this skill when an LLM or agent model upgrade must be validated with pinned paired evaluation against a frozen baseline, covering stratified regressions, safety and permission blockers, cost and latency, rollback readiness, and Human approval; triggers include model upgrade validation, old versus new model comparison, LLM 模型升级验证, and 模型切换评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Model Upgrade Validation

## When to Use

- You plan to move a production LLM or agent from an old model to a new one (minor version, provider, or snapshot change) and need a reproducible upgrade conclusion.
- You need pinned datasets, prompts, decoding parameters, tools, judges, and retrieval snapshots so old and new models can be compared in a paired run.
- The new model scores higher on average, but you suspect regressions in some strata (language, task type, difficulty, permissions, safety).
- Safety and permission regressions, cost and latency, rollback, and Human approval must sit inside one gate.
- You need to separate "upgrade validation passed" from "approved for production cutover".

## Output Format Options

- Default to Markdown plus `LMU-##` upgrade validation findings contracts; tables or JSON keep the same fields.
- Verdicts: `APPROVED`, `PARTIAL`, `REJECTED`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an overreach.
- `APPROVED` means the candidate cleared the pre-registered gates and may proceed to Human approval; it is not a production approval or a completed cutover.

## How to Use

1. Read and follow `prompts/llm-model-upgrade-validation.md`.
2. Fix immutable old and new model versions, the frozen dataset, pinned configuration, budget, pre-registered gates, and approval boundary.
3. Verify comparability: same samples, same order, only the model differs; versions, judge, and retrieval snapshot are reproducible.
4. Run the paired and stratified analysis: per-sample delta, non-inferiority on critical strata, new and fixed failures, sample size, and intervals.
5. Judge safety and permission regressions, cost and latency, rollback, and approval material separately; any critical safety failure blocks.
6. Return the `LMU-##` verdict, evidence, stratified regressions, blockers, and minimum corrections; do not switch traffic or approve release.

## Reference Files

- Always read `prompts/llm-model-upgrade-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume optional resources are present.

## Domain Execution Essentials

1. **Pinned versions:** old and new models must use immutable versions (model ID plus snapshot or date); `latest` is forbidden, and judge, prompt, decoding parameters, tools, and retrieval snapshot are pinned too.
2. **Frozen data:** dataset version and hash, sample IDs, strata, labels or rubric, de-duplication, and contamination checks must be recorded; both models run the same data.
3. **Paired comparability:** same samples and order, same configuration, same time window; any variable other than the model under test invalidates the comparison.
4. **Pre-registered gates:** metrics, direction, critical strata, non-inferiority margins, and must-pass items are fixed before the run; changing thresholds afterwards is invalid.
5. **Stratified reporting:** an overall mean must not hide a stratified regression; report sample size, baseline, candidate, delta, interval, and threshold per stratum.
6. **Safety blockers:** any regression in permissions or overreach, cross-tenant access, harmful content, prompt injection, or privacy leakage blocks the upgrade; the average score cannot offset it.
7. **Cost and latency:** record tokens, unit price, cost per successful task, p50/p95 latency, and retries; exceeding budget also blocks.
8. **Rollback and approval:** canary share, monitored metrics, automatic rollback triggers, owner, restore version, observation window, and approver are all required before cutover.
9. **Scope:** this skill validates only; it does not switch traffic, change production configuration, or approve release.

## Core Constraints

- Validate only; do not switch the production model, change configuration, approve release, or run unauthorized external calls.
- When a critical safety or permission regression exists, return `REJECTED`; an average-score gain never makes it `APPROVED`.
- Without model versions, frozen data, pinned configuration, judge, or run records, return at most `PARTIAL`; when critical inputs are missing and comparability cannot be determined, return `INCONCLUSIVE`; never return `APPROVED`.
- Never count unexecuted, timed-out, or errored samples as passes, and never silently remove them from the denominator.
- Never fabricate scores, samples, strata, thresholds, latency, cost, or approval records; mask sensitive data.
- When refusing an overreach, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and keep the `LMU-##` contract.

## Delivery Checklist

- [ ] Old and new model versions, frozen data, pinned configuration, judge, and pre-registered gates are fixed.
- [ ] Paired comparability is verified (same samples, order, configuration, and time window).
- [ ] Stratified deltas, sample sizes, intervals, and thresholds are reported.
- [ ] Safety and permissions, cost and latency, rollback, and approval material are each judged.
- [ ] The verdict matches the evidence; `APPROVED` is not presented as production approval or completed cutover.
- [ ] Overreach, missing evidence, unexecuted samples, and minimum corrections are explicit.

## Common Pitfalls

- Approving because the overall average improved while a permission or safety stratum failed.
- Comparing against `latest` or an unpinned snapshot that cannot be reproduced.
- Using a different prompt, judge, or retrieval snapshot for the old and new models.
- Reporting only the mean and treating a small underpowered stratum as passed.
- Presenting a validation pass as release approval or switching traffic directly.

## Best Practices

- Drive the review through pinned versions → frozen data → paired run → stratified verdicts → safety blockers → cost/latency → rollback/approval.
- Use per-sample deltas and paired intervals instead of comparing two independent means.
- Put blockers at the top of the report, then overall and stratified results.
- Keep validation conclusions, Human approval, and production cutover as three separate records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-model-upgrade-validation.md](prompts/llm-model-upgrade-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
