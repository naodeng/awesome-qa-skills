---
name: rag-chunking-quality-evaluation
description: Use this skill when a RAG chunking pipeline must be evaluated for chunk boundary integrity, context preservation, retrieval recall, overlap control, and metadata completeness; triggers include RAG chunking quality evaluation, chunking quality review, RAG 分块质量评估, and chunk boundary review.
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

# RAG Chunking Quality Evaluation

## When to Use

- You need to decide whether document chunks keep semantic boundaries, recoverable context, controlled overlap, and complete metadata that retrieval and filtering can rely on.
- An index rebuild, chunker or parameter change, document-format change, or embedding context-limit change needs a regression evaluation.
- You must separate "the chunking job finished" from "the chunking quality supports retrieval, citation, and access filtering".
- The input is incomplete but a bounded first pass with explicit limitations is still required.

## Output Format Options

- Default to Markdown plus `RCQ-##` contracts; tables or JSON keep the same fields.
- Verdicts: `EFFECTIVE`, `PARTIAL`, `INEFFECTIVE`, `INCONCLUSIVE`.
- When refusing unauthorized execution or release, output `NOT_RUN` and keep the `RCQ-##` contract.

## How to Use

1. Read and follow `prompts/rag-chunking-quality-evaluation.md`.
2. Fix the document set, chunker and version, parameters, chunk snapshot, queries and labeled supporting passages, target metrics, metadata, and ACL rules.
3. Check boundaries, context preservation, size and limits, overlap, metadata, the recall proxy, and reproducibility.
4. Return the `RCQ-##` verdict, evidence, gaps, and minimum corrections; do not edit chunking configuration, rebuild the index, or run retrieval.
5. Review chunking quality only; do not replace retrieval testing, end-to-end answer evaluation, or release approval.

## Reference Files

- Always read `prompts/rag-chunking-quality-evaluation.md`.
- `evals/` contains maintainer validation fixtures. For an operational chunking review, use only evidence supplied in the current request; do not read development Eval files or claim they are present or missing locally. Read matching cases only when the user explicitly asks to author or review this Skill's Eval suite.

## Domain Execution Essentials

1. **Boundary integrity:** verify chunk starts and ends across headings, paragraphs, lists, table rows, code blocks, and turns; flag mid-sentence splits, lost table headers, split code, and truncated words.
2. **Context preservation:** chunk self-containment; heading path, document title, version, page or section, table header, and cross-references carried with the chunk; state when answering needs adjacent chunks.
3. **Size and limits:** chunk-length distribution, P95, tiny and oversized chunks; alignment with the embedding model input limit and the generation context limit; an over-limit chunk cannot be `EFFECTIVE`.
4. **Overlap control:** ratio, strategy, and origin; duplicate chunks, duplicate citations, or inflated recall caused by overlap; undeclared or uncontrolled overlap cannot be `EFFECTIVE`.
5. **Metadata completeness:** document ID, source, version, section path, page, language, tenant or ACL, effective time; missing filter fields cause access or staleness failures.
6. **Recall proxy:** use fixed queries and labeled supporting passages to compute chunk-level recall@k, where any chunk containing the supporting passage counts as a hit; without labels, report only proxies and limits.
7. **Reproducibility:** chunker version, parameter snapshot, source document version, and index version are traceable; the same input re-chunks identically.
8. **Verdict:** boundaries, context, size, overlap, metadata, and recall all hold → `EFFECTIVE`; fixable local gaps → `PARTIAL`; systemic boundary corruption, over-limit chunks, recall below target, or uncontrolled overlap → `INEFFECTIVE`; critical material missing → `INCONCLUSIVE`.

## Core Constraints

- Evaluate chunking quality only; do not edit the chunker or parameters, rebuild the index, run retrieval, or approve release.
- Never invent chunk content, recall numbers, labels, metadata, ACLs, or versions.
- Keep static chunk snapshots separate from real retrieval execution evidence; without execution evidence, do not write "recall verified".
- Without labels, the recall dimension is `INCONCLUSIVE` and the overall verdict cannot exceed `PARTIAL`.
- For user data, tenant isolation, or production, use masked snapshots and least privilege.

## Delivery Checklist

- [ ] Document set, chunking configuration and version, chunk snapshot, queries and labels, target metrics, metadata, and ACL rules are fixed.
- [ ] Boundaries, context, size, overlap, metadata, and the recall proxy are checked with recorded evidence.
- [ ] Over-limit chunks, mid-sentence splits, missing table headers, missing metadata, and undeclared overlap are flagged.
- [ ] The verdict matches evidence, with explicit gaps and minimum corrections.
- [ ] Chunking review is not written as retrieval execution, answer quality, or release approval.

## Common Pitfalls

- Counting chunks or average length without checking boundary and context integrity.
- Using one average to hide failures in a document type, language, or tenant.
- Treating fixed overlap as a quality guarantee and ignoring duplicate chunks in recall and citations.
- Claiming recall success without labels or real retrieval records.

## Best Practices

- Drive the review with a document type → boundary rule → context retention → metadata → recall evidence matrix.
- Sample tables, code, lists, and multilingual documents separately and record the sampling rule.
- Bind chunker version to index version and compare upgrades under identical queries, labels, and filters.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-chunking-quality-evaluation.md](prompts/rag-chunking-quality-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
