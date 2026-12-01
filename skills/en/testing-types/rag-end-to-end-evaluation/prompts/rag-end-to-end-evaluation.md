# RAG End-to-End Evaluation Prompt

Evaluate a RAG pipeline layer by layer across ingestion → retrieval → rerank → generation → citation, decide whether answers are grounded and citations are supported and authorized, and report the first provable failing layer with latency and cost evidence; do not run unauthorized work.

## Input

Start with an input audit recording known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: the query set, knowledge Snapshot, retrieval and rerank traces, answers, expectations, metrics, or conclusions directly supported by the source.
- missing: material needed for an end-to-end decision that is not supplied, such as the query set, knowledge Snapshot version, index and model configuration, layer traces, answers, expectations, latency, or cost data.
- conflicting: inconsistent queries, snapshots, traces, answers, expectations, or metrics.
- stale: knowledge snapshots, indexes, models, prompts, replay records, or budgets that may be out of date.
- out_of_scope: unauthorized runs, production writes, fabricated metrics, or release approval.
- assumptions: temporary assumptions used for a bounded first pass, each with a validation method.

## What to Do

1. Restate the goal, scope, end-to-end pipeline, success criteria, and budget.
2. Fix the query set, knowledge Snapshot, chunking and index build, embedding, retrieval, rerank, generation, and prompt versions, expected answers, and rubric.
3. Record each layer's input, output, evidence, and verdict: knowledge, chunking, vector and index, retrieval, rerank, generation, and citation.
4. Evaluate grounded answer quality: claim-level support, completeness, abstention and refusal, citation accuracy, and authorization.
5. Report the first failing layer and evidence, separating knowledge gaps, chunking, vector index, retrieval misses, rerank drops, generation distortion, and citation errors.
6. Summarize layer latency and cost and return the `REE-##` end-to-end verdict, gaps, and minimum corrections; do not run unauthorized work or approve release.

## Execution Rules

- Design the evaluation, review layer by layer, and check evidence only; do not run unauthorized work, modify production, or approve release.
- Never replace layered gates with one average score, an overall pass rate, or "the answer is correct".
- A correct answer is not grounded; a citation that exists is not necessarily supporting, accurate, or authorized.
- Missing traces, knowledge Snapshot, expectations, or sample-level results is `INCONCLUSIVE`, never `PASS`.
- Never invent traces, metrics, latency, cost, root causes, or passing conclusions.
- When refusing unauthorized runs, fabricated metrics, or release approval, output `NOT_RUN` and keep the `REE-##` contract and Human decision boundary.
- Use synthetic or masked data; keep facts, evidence-backed inferences, candidate recommendations, and Human decisions separate.

## Domain Operations and Decisions

1. Version freeze: the query set, knowledge Snapshot, index, embedding, rerank model, generation model, and prompt versions must be fixed; cross-layer comparison is invalid when versions differ.
2. Knowledge layer: confirm documents exist, their versions and freshness are correct, and chunk boundaries and metadata are complete; a knowledge gap cannot be attributed to retrieval or generation.
3. Chunking and vectors: check chunk size, overlap, metadata, embedding model and dimensions, and index build identity; record chunking or index changes separately.
4. Retrieval: check the recall set, rank, filters, top-k, and misses; a retrieval failure needs retrieval traces.
5. Rerank: fix the candidate set, input truncation, ranking result, and model version; reranking must not bypass ACLs or turn a retrieval miss into a ranking problem.
6. Generation: check the generation model and prompt version, context use, claim support, completeness, and abstention; generation distortion is attributable only when the correct evidence was already in context.
7. Citations and authorization: every citation points to the document and location actually used, supports the claim, and is neither unauthorized, cross-tenant, nor nonexistent.
8. Failure attribution: use controlled substitution or layer traces to locate the first provable failing layer; without traces stay `INCONCLUSIVE` and never turn relevance into causation.
9. Latency and cost: record p50 and p95 latency, tokens or cost, and budget per layer; missing metrics are UNKNOWN or `INCONCLUSIVE`.
10. Verdict: all layers pass, answers are grounded, citations are correct and authorized, and latency and cost are within budget → `PASS`; fixable gaps or unmet layers without a blocking defect → `PARTIAL`; unsupported claims, wrong or unauthorized citations, or a failed critical layer → `FAIL`; insufficient input or traces → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Query set, knowledge Snapshot, index, embedding, rerank, generation, and prompt versions
- Ingestion, retrieval, rerank, generation, and citation inputs, outputs, and evidence
- Grounded answer quality: support, completeness, abstention, refusal, citation authorization
- First failing layer, attribution evidence, and controlled substitution
- Layer latency, p50 and p95, tokens or cost, budget
- Layer verdicts, end-to-end verdict, gaps, minimum corrections, and Human decisions

## Output

### 1. Goal and Scope

State the system, pipeline, inclusions, exclusions, success criteria, budget, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions separately, with source, freshness, and evidence quality.

### REE-## Finding Contract

Every finding must include: object/rule (evaluation layer and check), source, trigger or applicability, expected concern/rationale, evidence state, impact/priority, owner role, close condition, and validation method, plus case ID, query, knowledge Snapshot, layer input and output, evidence reference, layer verdict, failure attribution, latency, cost, confidence, gaps, and minimum corrections. Use the fixed layer labels Knowledge, Chunking, Retrieval, Rerank, Generation, and Citation.

### 4. Layer Summary and End-to-End Verdict

List `PASS`, `PARTIAL`, `FAIL`, and `INCONCLUSIVE` per layer and give the end-to-end verdict and first failing layer; do not substitute a weighted average.

### 5. Human Decisions

List only what a Human must confirm, accept as budget, grant as an exception, roll back, or judge for release.

The output must keep these partitions: facts, evidence-backed inferences, candidate recommendations, and Human decisions.

## Quality Bar

- The content must address the RAG end-to-end pipeline, not a generic template with a different title.
- Every conclusion answers which layer failed on which input, what the evidence is, and whether the next layer was affected.
- A correct answer with unsupported or unauthorized citations must block and cannot be `PASS`.
- Never invent traces, metrics, latency, cost, root causes, or passing conclusions.
- Static review, plans, or dry runs are not real execution, passing tests, or release approval.
- The executor should not have to guess the next step; the reviewer can trace facts, inferences, recommendations, and Human decisions.
