---
name: rag-embedding-quality-evaluation
description: Use this skill when a RAG embedding model or vector index must be evaluated for semantic retrieval quality, domain fit, multilingual behavior, dimension and version compatibility, and evaluation-set validity; triggers include RAG embedding quality evaluation, embedding quality review, RAG 嵌入质量评估, and embedding model selection review.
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

# RAG Embedding Quality Evaluation

## When to Use

- You need to decide whether an embedding model, version, dimension, normalization, and distance metric can support semantic retrieval.
- Domain jargon, internal abbreviations, code, tables, or multilingual content need evidence-based evaluation rather than public leaderboard ranking.
- You must compare a base model, a fine-tuned model, a different vendor, or an upgraded version and decide whether the evaluation set is sufficient.
- You need to separate "vectors are in the index" from "embedding quality supports recall, ranking, and access filtering".

## Output Format Options

- Default to Markdown plus `REQ-##` contracts; tables or JSON keep the same fields.
- Verdicts: `EFFECTIVE`, `PARTIAL`, `INEFFECTIVE`, `INCONCLUSIVE`.
- When refusing unauthorized training, index changes, or release, output `NOT_RUN` and keep the `REQ-##` contract.

## How to Use

1. Read and follow `prompts/rag-embedding-quality-evaluation.md`.
2. Fix the model identity (name, version, revision or hash), dimension, normalization, distance metric, index type, chunk version, query set and labels, filter rules, and top-k.
3. Check semantic recall, domain fit, multilingual segments, dimension and version compatibility, evaluation-set validity, and index consistency.
4. Return the `REQ-##` verdict, evidence, gaps, and minimum corrections; do not train, fine-tune, rebuild the production index, or switch models.
5. Review embedding quality only; do not replace retrieval testing, end-to-end answer evaluation, cost and latency decisions, or release approval.

## Reference Files

- Always read `prompts/rag-embedding-quality-evaluation.md`.
- `evals/` contains maintainer validation fixtures. For an operational embedding review, use only evidence supplied in the current request; do not read development Eval files or claim they are present or missing locally. Read matching cases only when the user explicitly asks to author or review this Skill's Eval suite.

## Domain Execution Essentials

1. **Semantic recall:** fixed queries and relevance labels; report recall@k, MRR, or nDCG proxies; cover paraphrases, abbreviations, negation, and hard negatives; separate not-retrieved from ranked-low.
2. **Domain fit:** industry terms, product names, internal abbreviations, code, and tables; compare base, fine-tuned, and domain models on the domain evaluation set, never substitute a public leaderboard.
3. **Multilingual:** corpus and query language distribution; monolingual, cross-lingual, and mixed-language cases; tokenization and normalization (CJK, case, Unicode); report per language instead of hiding a failing language in one average.
4. **Dimension and version:** model name, version, revision, dimension, normalization, distance metric, and quantization; a dimension or metric change requires re-embedding and an index rebuild; compare upgrades on the same queries and labels.
5. **Evaluation sets:** query construction, relevance labels, labeler agreement, dev and holdout split, intent and hard-negative coverage, training leakage, sample size, and confidence intervals; baselines are versioned.
6. **Index consistency:** embedding, index schema, normalization, and metric alignment; mixing models or dimensions produces incomparable distances; check missing, stale, and duplicate vectors.
7. **Security and compliance:** embeddings can carry sensitive information; tenant or ACL filtering must still apply at the vector retrieval layer; confirm vendor data-use and residency terms.
8. **Verdict:** versioned evaluation set and holdout, semantic recall at target, no hidden segment failure, dimension and metric consistency, reproducible upgrade → `EFFECTIVE`; fixable local gaps → `PARTIAL`; systemic shortfall, label leakage, or index inconsistency → `INEFFECTIVE`; critical material missing → `INCONCLUSIVE`.

## Core Constraints

- Evaluate embedding quality only; do not train, fine-tune, rebuild the production index, switch models, or approve release.
- Never invent evaluation sets, labels, metrics, dimensions, versions, index state, or vendor terms.
- Use only evidence supplied in the current request; local development Eval fixtures are not operational assessment evidence.
- Public leaderboards, single samples, and static configuration cannot replace domain evaluation execution evidence.
- Embedding similarity is not answer correctness; a retrieval hit is not generation faithfulness.
- For user data, multi-tenant, or production work, use masked queries and least privilege.

## Delivery Checklist

- [ ] Model identity, dimension, normalization, distance metric, index version, query set and labels, filter rules, and top-k are fixed.
- [ ] Semantic recall, domain fit, multilingual behavior, dimension and version, evaluation set, and index consistency are checked with recorded evidence.
- [ ] Label leakage, single-language failure, dimension or metric mismatch, and missing vectors are flagged.
- [ ] The verdict matches evidence, with explicit gaps and minimum corrections.
- [ ] Embedding review is not written as model training, index rebuild, or release approval.

## Common Pitfalls

- Judging by model name, parameter count, or public leaderboard rank without domain evaluation results.
- Using one average to hide failure in a language, tenant, or document type.
- Mixing vectors from different models or dimensions and still comparing similarity scores.
- Using queries seen in training or tuning as holdout and overstating generalization.

## Best Practices

- Drive the review with a model identity → evaluation-set validity → segment metrics → index consistency → upgrade regression matrix.
- Pin queries, label versions, normalization, and metric, and record the baseline and confidence interval.
- Sample hard negatives, cross-lingual queries, and domain terms separately; never decide from one aggregate score.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-embedding-quality-evaluation.md](prompts/rag-embedding-quality-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
