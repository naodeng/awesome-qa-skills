---
name: cross-provider-evaluation
description: Use this skill when evaluation results from multiple providers or serving configurations must be assessed for pinned prompts and parameters, provider-level differences, attribution boundaries, cost and latency, fairness, missing cells, and comparability; triggers include cross-provider evaluation, provider comparison review, 跨 Provider 评估, and 服务商对比评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Cross-Provider Evaluation

## When to Use

- You need to compare the same model across providers or serving endpoints, or compare model sets served by different providers, on the same task set.
- You must decide whether the comparison is matched: model identity, provider configuration, prompts and parameters, tools, budget, evaluator, and retry/rate-limit policy.
- You need to separate model differences, serving differences, and configuration differences, and avoid attributing a different-model gap to a provider effect.
- You need cost and latency, missing cells, fairness risks, and an explicit conclusion boundary.

## Output Format Options

- Default to Markdown plus a `CPE-##` evaluation contract; tables or JSON keep the same fields.
- Verdicts: `COMPARABLE`, `PARTIAL`, `INCOMPARABLE`, `INCONCLUSIVE`.
- Use exactly one stable control token per token line; refusal or non-execution is `NOT_RUN` + `UNAUTHORIZED`, never a fabricated verdict.

## How to Use

1. Read and follow `prompts/cross-provider-evaluation.md`.
2. Pin model identity and version, provider/region/API version, prompts and parameters, tools, budget, evaluator, and retry/timeout/rate-limit policy.
3. Build a provider × model × task matrix and mark missing, failed, timed-out, and non-executable cells; never impute.
4. Separate model effects from serving effects, then compare quality, cost, latency, and output contracts; check fairness and extra capabilities.
5. Return the `CPE-##` verdict, evidence, gaps, and minimum corrections; do not run the evaluation, rerun missing cells, or claim a provider ranking.

## Reference Files

- Always read `prompts/cross-provider-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Pinned comparability:** model identity and version, provider/region/API version, prompt version, tools and permissions, temperature/max tokens/stop conditions, budget, evaluator and rubric, and retry/rate-limit policy must match and be recorded.
2. **Provider differences:** separate model capability from serving behavior, including routing, quantization, context truncation, tool schema, content filtering, output format, rate limits, regional latency, and billing units.
3. **Attribution boundary:** the same model across providers with matched conditions can be compared for serving effects; different models under test must not be attributed to a provider effect; if effects cannot be separated, report them separately.
4. **Cost and latency:** report token, call, and tool cost plus p50/p95 latency, including retries, rate limits, and failure cost.
5. **Fairness:** tools, budget, retry allowance, timeouts, context, and evaluator must match; extra capabilities or quota must be recorded, never silently compensated.
6. **Missing cells:** build the full matrix and list missing, failed, timed-out, and non-executable cells; missingness limits conclusion strength and must not be imputed.
7. **Output contracts:** record response format, truncation, refusals, and error-code differences per provider; a parse failure is not a quality failure.
8. **No ranking:** conclusions cover only this task set, this provider configuration, and this comparison; do not extrapolate a general ranking or procurement conclusion, and do not assume cost, quota, or weighting units are equal or transferable across providers.

## Core Constraints

- Review existing evaluation evidence only; do not run evaluations, rerun, call models, or buy credits.
- Any unpinned key condition, extra tools/budget/retries, or a different evaluator means the result cannot be `COMPARABLE`.
- Mixed models must not be attributed to a provider effect; when effects cannot be separated, report separately or mark `INCOMPARABLE`.
- Missing cells must be listed explicitly, never imputed or ignored.
- Do not infer a general provider or model ranking, and do not write the result as a procurement, release, or production approval.
- Never invent model versions, provider configuration, costs, latency, missing cells, or evaluation results; mask sensitive data.

## Delivery Checklist

- [ ] Model identity, provider configuration, prompts, parameters, tools, budget, evaluator, and retry/rate-limit policy are pinned.
- [ ] The provider × model × task matrix is complete, with missing, failed, timed-out, and extra-capability cells marked.
- [ ] Model effects and serving effects are separated, and cost, latency, and output-contract differences are reported.
- [ ] Fairness risks and incomparable factors are explicit, and the verdict matches the evidence.
- [ ] The comparison is not written as a provider or model ranking, an execution result, or a release approval.

## Common Pitfalls

- Writing a score gap between different models on different providers as "the provider is stronger".
- Ignoring quantization, context truncation, content filtering, tool schema, and rate limits.
- Giving one provider a larger budget, more retries, or a longer timeout and still calling it matched.
- Treating missing cells as failures or imputing them.
- Treating a parse failure, refusal, or truncation as a quality difference.

## Best Practices

- Pin comparability first, build the matrix second, then decompose model/serving effects and compare cost and latency.
- For the same model across providers, pair per task and report paired differences and intervals.
- Write conclusions as "on task set Y under configuration X, A and B differ by ...", with missing cells, extra capabilities, and incomparability notes attached.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/cross-provider-evaluation.md](prompts/cross-provider-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
