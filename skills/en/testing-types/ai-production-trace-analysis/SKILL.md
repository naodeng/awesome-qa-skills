---
name: ai-production-trace-analysis
description: Use this skill when masked production traces must be turned into an observable event chain so incident or quality claims can be judged on trace evidence, completeness, causality, masking, and attribution limits; triggers include ai production trace analysis, production trace evidence review, AI 生产轨迹分析, and 生产轨迹证据复核.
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

# AI Production Trace Analysis

## When to Use

- A production incident, quality complaint, or regression needs observable evidence extracted from production traces.
- You need to check task outcomes, tool calls, retries, errors, and versions to decide whether a claim has trace support.
- You need to assess trace completeness, sampling bias, masking compliance, and attribution limits.
- You need to separate "it appears in the trace" from "the trace proves it".

## Output Format Options

- Default to Markdown plus `PTA-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `SUPPORTED`, `PARTIAL`, `UNSUPPORTED`, `INCONCLUSIVE`.
- When repair, replay, personal-data export, or unauthorized access overreach is refused, use `NOT_RUN` and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/ai-production-trace-analysis.md`.
2. Fix the analysis goal and claim, time window, run/trace identity, versions, sampling policy, authorization, and masking scope.
3. Reconstruct the observable event chain: input → retrieval/tool → model output → post-processing → task outcome, marking errors, retries, and gaps.
4. Map each claim to supporting, contradicting, and missing evidence; check completeness, causality, and attribution limits.
5. Return the `PTA-##` verdict, evidence, gaps, and minimum validation advice; do not repair, replay, or reconstruct hidden reasoning.

## Reference Files

- Always read `prompts/ai-production-trace-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Identity and versions:** run/trace IDs, model, prompt, configuration, tools, knowledge/index versions, and the time window must be re-checkable; without identity the evidence cannot be tied to a version.
2. **Sampling:** sampling policy, sample size, and inclusion/exclusion rules determine representativeness; one trace is not the population.
3. **Event chain:** rebuild span hierarchy, start/end times, error codes, and retries across input, retrieval, tool calls, model output, post-processing, and task outcome.
4. **Completeness:** missing spans, truncation, out-of-order events, clock skew, async flushing, and masking placeholders all weaken evidence; mark them as gaps explicitly.
5. **Claim mapping:** each conclusion maps to supporting, contradicting, and missing events with an evidence strength; "it appeared in a log" is not "it is proven".
6. **Causality boundary:** time order and co-movement are not causation; without a control, replay, or controlled reproduction only a candidate cause is allowed.
7. **Masking and privacy:** analyze authorized, masked traces only; never re-identify people or secrets or reconstruct hidden reasoning, and cite the minimum necessary fields.
8. **Attribution limits:** unobserved events, nondeterminism, sampling bias, upstream/downstream systems, and input change all limit conclusions; state the scope of applicability.
9. **No overreach:** trace analysis does not repair, replay writes, access unauthorized data, or replace incident review or release decisions.

## Core Constraints

- Analyze authorized, masked traces only; do not repair production, replay write operations, access unauthorized data, or reconstruct personal information or hidden reasoning.
- Without key events, versions, sampling notes, or authorization the verdict cannot be `SUPPORTED`; missing or conflicting critical evidence is `INCONCLUSIVE`.
- Time correlation is not causation; one trace is not the population; unobserved events must be marked as gaps.
- Never invent spans, tool calls, errors, versions, timestamps, or root causes; cite the minimum necessary fields.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Claim, time window, run/trace identity, versions, sampling, and authorization scope are fixed.
- [ ] The event chain, tool calls, errors, retries, and task outcome are reconstructed.
- [ ] Completeness gaps, clock/sampling bias, and masking placeholders are checked.
- [ ] Each claim maps to evidence, causality is separated from correlation, and attribution limits are stated.
- [ ] The verdict matches evidence, with gaps and minimum validation advice.
- [ ] No repair, replay, unauthorized access, or personal-information leakage was performed.

## Common Pitfalls

- Asserting a root cause as soon as an error log appears.
- Ignoring missing spans and treating an incomplete chain as complete.
- Using one trace as the population.
- Inferring from masking placeholders as if they were real values.
- Reconstructing user text or hidden reasoning in order to "locate" a cause.

## Best Practices

- Analyze along identity/versions → sampling → event chain → completeness → claim mapping → causality boundary → verdict.
- Attach masked event IDs, timestamps, and evidence snippets to every conclusion.
- Require an independent trace, replay, or controlled reproduction before treating a key conclusion as established.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-production-trace-analysis.md](prompts/ai-production-trace-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
