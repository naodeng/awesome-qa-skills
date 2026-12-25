---
name: rag-reranking-evaluation
description: Use this skill when a RAG reranking stage must be judged for top-k quality, order effects, latency, cross-encoder fit, and metric correctness against a fixed candidate set and baseline; triggers include RAG reranking evaluation, reranker quality review, RAG 重排评估, and 重排器评估.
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

# RAG Reranking Evaluation

## When to Use

- You need to decide whether a new or replacement reranker (cross-encoder, LTR, or LLM reranker) truly improves final top-k quality over a fixed candidate set.
- You need to compare before/after reranking, old versus new rerankers, different k values, or different slices with a reproducible verdict.
- You need to check order effects, determinism, latency budget, cross-encoder input fit, and metric correctness.
- You need to catch candidate-pool ceilings, metric misuse, slice regressions, or unsupported "improvement" claims before giving `EFFECTIVE`.

## Output Format Options

- Default to Markdown plus `RRE-##` assessment contracts; tables or JSON keep the same fields.
- Verdicts: `EFFECTIVE`, `PARTIAL`, `INEFFECTIVE`, `INCONCLUSIVE`; refusal of overreach is `NOT_RUN`.
- Token line: `RRE-<n> <VERDICT> <CONTROL>`; use `TOPK` for `EFFECTIVE`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `ORDER`, `LATENCY`, `FIT`, `METRIC`.

## How to Use

1. Read and follow `prompts/rag-reranking-evaluation.md`.
2. Fix the candidate depth N, final k, relevance labels and version, index snapshot, baseline, reranker version, latency budget, and evaluation window.
3. Check top-k metrics against the baseline, slice results, order and determinism, latency, cross-encoder fit, and metric definition.
4. Return the `RRE-##` verdict, evidence, gaps, and minimum correction; do not execute reranking, change indexes, or deploy models.
5. Assess the reranking stage only; do not replace end-to-end answer-quality evaluation, release approval, or production A/B decisions.

## Reference Files

- Always read `prompts/rag-reranking-evaluation.md`.
- `evals/` contains maintainer validation fixtures. For an operational reranking review, use only evidence supplied in the current request; do not read development Evals or claim local Eval files are present or missing. Read matching cases only when the user explicitly asks to author or review this Skill's Eval suite.

## Domain Execution Essentials

1. **Candidate-pool ceiling:** check Recall@N first; a reranker can only reorder the candidate set, so the metric ceiling comes from that pool and unrecalled relevant documents cannot be blamed on the reranker.
2. **Top-k quality:** compute nDCG@k, MRR@k, Recall@k, MAP, and peers at the final k, then compare in pairs with the no-rerank baseline and the previous reranker; report deltas, confidence intervals, and effect size, not a single mean.
3. **Order effects:** check candidate input order, ties and equal scores, listwise position bias, batch size, and randomness; swapping the order must yield an explainable stability conclusion.
4. **Latency and cost:** record p50/p95/p99 rerank latency, batching, throughput, per-query cost, and the end-to-end budget; timeout, degradation, and fallback paths must be observable.
5. **Cross-encoder fit:** verify query+passage truncation length, chunk granularity, domain/language distribution, training versus inference mode (pointwise/pairwise/listwise), label type, and calibration.
6. **Metric trust:** the metric implementation, k alignment, graded relevance, deduplication, tie handling, and label agreement must be reproducible; scores from different k, candidate pools, or labels are not directly comparable.
7. **No overreach:** an offline verdict is not online gain; never invent metrics, latency, or user feedback.

## Core Constraints

- Assess and recommend only; do not rerun ranking jobs, modify indexes, deploy or switch models, or approve release.
- Use only evidence supplied in the current request; local development Eval fixtures are not operational reranking evidence.
- When unauthorized or asked for production actions, output `NOT_RUN` and `UNAUTHORIZED` while keeping the `RRE-##` contract.
- Every conclusion needs a baseline, candidate snapshot, label version, metric definition, and evidence source.
- Never invent metrics, latency, slices, model behavior, or production traffic data; keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Candidate pool, final k, label version, index snapshot, baseline, reranker version, and latency budget are fixed.
- [ ] Top-k metrics, slices, order/determinism, latency/cost, cross-encoder fit, and metric definition are checked.
- [ ] Candidate-pool ceilings, slice regressions, incomparable metrics, and missing evidence are flagged.
- [ ] The verdict matches evidence, gaps and minimum corrections are explicit, and the token line follows the contract.
- [ ] Offline evaluation is not written as online gain, deployment approval, or a production conclusion.

## Common Pitfalls

- Reporting a mean gain without confidence intervals, slice regressions, or effect size.
- Blaming the reranker when candidate-pool recall is insufficient.
- Comparing scores computed with different k, labels, or candidate pools.
- Ignoring candidate input order, ties, and batching that break determinism.
- Reporting model scores without latency, throughput, and fallback behavior.

## Best Practices

- Drive the assessment with candidate pool → baseline → rerank → k alignment → paired test → slices.
- Pre-register thresholds and stop conditions for order, latency, and degradation.
- Keep offline metrics, timing data, and production observations separate and reproducible.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-reranking-evaluation.md](prompts/rag-reranking-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
