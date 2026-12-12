---
name: rag-end-to-end-evaluation
description: Use this skill when a RAG pipeline must be evaluated end to end across ingestion, retrieval, reranking, generation, and citation with grounded answer quality, first-failure attribution, and latency and cost evidence; triggers include rag end-to-end evaluation, RAG pipeline evaluation, RAG 端到端评估, and 分层门禁.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# RAG End-to-End Evaluation

## When to Use

- You need to evaluate a RAG pipeline layer by layer across ingestion → retrieval → rerank → generation → citation.
- You need to decide whether answers are grounded and citations are supported and authorized, not just report one aggregate score.
- You need to locate the first provable failing layer and separate knowledge gaps, chunking, vector index, retrieval misses, rerank drops, generation distortion, and citation errors.
- You need latency and cost inside the gates, without a strong single layer hiding failures in another layer.
- Queries, knowledge snapshots, retrieval and rerank traces, answers, expectations, and budgets are supplied and the conclusion must stay inside the evidence boundary.

## Output Format Options

- Default to Markdown plus `REE-##` finding contracts; tables or JSON keep the same fields.
- Layer verdicts: `PASS`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`; the end-to-end verdict takes the strictest layer result and never replaces it with a weighted average.
- Use the fixed layer labels Knowledge, Chunking, Retrieval, Rerank, Generation, and Citation in the contract.
- When refusing unauthorized runs, fabricated metrics, or release approval, output `NOT_RUN` and keep the `REE-##` contract.
- Every number names its layer, unit, sample size, version, and evidence reference.

## How to Use

1. Read and follow `prompts/rag-end-to-end-evaluation.md`.
2. Fix the query set, knowledge Snapshot, chunking and index build, embedding, retrieval, rerank, generation, and prompt versions, expected answers, and budget.
3. Check ingestion, retrieval, rerank, generation, and citation layer by layer, recording each layer's input, output, evidence, and verdict.
4. Evaluate grounded answer quality: claim-level support, completeness, abstention and refusal, citation accuracy, and authorization.
5. Report the first failing layer and evidence, summarize layer latency and cost, and return the `REE-##` end-to-end verdict, gaps, and minimum corrections; do not run unauthorized work or approve release.

## Reference Files

- Always read `prompts/rag-end-to-end-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing assets are available.

## Domain Execution Essentials

1. **Version freeze:** the query set, knowledge Snapshot, index, embedding, rerank model, generation model, and prompt versions must be fixed; cross-layer comparison is invalid when versions differ, and missing critical versions caps the verdict at `INCONCLUSIVE`.
2. **Knowledge layer:** confirm documents exist, their versions and freshness are correct, and chunk boundaries and metadata are complete; a knowledge gap cannot be attributed to retrieval or generation.
3. **Retrieval and rerank:** check the recall set, rank, filters, rerank candidates, and truncation; reranking must not bypass ACLs or "sort back" evidence that was never retrieved.
4. **Generation and citation:** every factual claim needs supporting citations; a correct answer with unsupported, unauthorized, or nonexistent citations is `FAIL`, never a lucky pass.
5. **Grounded quality:** assess support, completeness, abstention, and refusal separately; a missing required condition still makes an answer incomplete even when every claim is supported.
6. **Failure attribution:** use controlled substitution or layer traces to locate the first provable failing layer; without traces stay `INCONCLUSIVE` and never turn relevance into causation.
7. **Latency and cost:** record p50 and p95 latency, tokens or cost, and budget per layer; missing metrics are UNKNOWN or `INCONCLUSIVE`, never `PASS`.
8. **Verdict:** all layers pass their gates, answers are grounded, citations are correct and authorized, and latency and cost are within budget → `PASS`; fixable gaps or unmet layers without a blocking defect → `PARTIAL`; any blocking defect such as an unsupported claim, wrong or unauthorized citation, or a failed critical layer → `FAIL`; insufficient input or traces → `INCONCLUSIVE`.

## Core Constraints

- Design the evaluation, review layer by layer, and check evidence only; do not run unauthorized work, modify production, or approve release.
- Never replace layered gates with one average score, an overall pass rate, or "the answer is correct".
- A correct answer is not grounded; a citation that exists is not necessarily supporting, accurate, or authorized.
- Never invent traces, metrics, latency, cost, root causes, or passing conclusions.
- Missing traces, knowledge Snapshot, expectations, or sample-level results is `INCONCLUSIVE`, never `PASS`.
- Unauthorized citations, cross-tenant citations, and citations to nonexistent documents must block; link to access-control testing without replacing it.
- Use synthetic or masked data; keep facts, evidence-backed inferences, candidate recommendations, and Human decisions separate.

## Delivery Checklist

- [ ] Query set, knowledge Snapshot, index, model and prompt versions, and budget are fixed.
- [ ] Ingestion, retrieval, rerank, generation, and citation each have input, output, evidence, and verdict.
- [ ] Answers are checked claim by claim for support, completeness, abstention, and citation authorization.
- [ ] The first failing layer and its evidence are explicit, with no forced attribution when traces are missing.
- [ ] Latency and cost are recorded per layer and included in the gates.
- [ ] The end-to-end verdict is not a weighted average, and evaluation is not written as execution or release approval.

## Common Pitfalls

- Using one aggregate score to hide a citation failure or a zeroed layer.
- Passing a correct answer without checking citation support and authorization.
- Blaming generation when retrieval missed, or the reverse.
- Giving a definite root cause without traces.
- Looking only at average latency and ignoring p95 and per-layer cost.

## Best Practices

- Drive evaluation with a layer → input → output → evidence → verdict → attribution chain.
- Freeze layered gates and budget before running samples.
- Use controlled substitution on each failing sample to confirm the first failing layer.
- Report layer results beside the end-to-end verdict and keep sample-level evidence.
