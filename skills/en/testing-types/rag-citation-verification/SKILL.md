---
name: rag-citation-verification
description: Use this skill when a RAG answer's citations must be verified claim by claim against retrieved source spans, covering citation accuracy, unsupported or fabricated citations, stale sources, missing citations, and source permissions; triggers include RAG citation verification, citation accuracy review, claim-source traceability, RAG 引用核验, and 引用准确性检查.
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

# RAG Citation Verification

## When to Use

- A RAG or retrieval-augmented answer needs each citation verified against the claim-to-source-span mapping.
- You need to know whether a citation actually supports its claim, not merely whether a link opens or a document exists.
- You need to find factual or numeric claims with no citation, irrelevant citations, wrong documents, mismatched spans, overreach, and contradictory sources.
- You need to judge whether a source is stale, superseded, or outside the retrieval snapshot used for the answer.
- You need to separate "the citation is accessible" from "the citation supports the claim".

## Output Format Options

- Default to Markdown plus `CIT-##` citation verification findings contracts; tables or JSON keep the same fields.
- Verdicts: `VERIFIED`, `PARTIAL`, `UNSUPPORTED`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an overreach.
- Citation verification judges whether the claim is supported by a source span; it does not establish that the source itself is true in the world.

## How to Use

1. Read and follow `prompts/rag-citation-verification.md`.
2. Fix the answer version, claim segmentation, citation mapping, source versions, retrieval snapshot, and access permissions.
3. For each claim, check that the citation resolves, the source is accessible, the version is current enough, the span is locatable, the support relation holds, and the span was in the retrieval context.
4. Report citation accuracy, unsupported citations, stale sources, and missing citations with denominators and sample-level evidence.
5. Return the `CIT-##` verdict, gaps, and minimum corrections; do not fetch unauthorized sources, publish content, or treat link existence as verification.

## Reference Files

- Always read `prompts/rag-citation-verification.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume optional resources are present.

## Domain Execution Essentials

1. **Claim segmentation:** every fact, number, policy, or conclusion becomes a verifiable claim ID; opinions and common knowledge may be marked exempt, but specific numbers and policy conclusions may not.
2. **Citation mapping:** every citation attaches to a specific claim; one-to-many and many-to-one links are explicit, and dangling citations are listed separately.
3. **Source identity:** document ID, version, effective date, hash, and permission domain must be retrievable; an unknown version cannot be `VERIFIED`.
4. **Exact span:** a citation must land on the source span (quote plus offset, page, or paragraph); a document title or link is not support.
5. **Support relation:** separate supported, partially supported, contradicted, and not addressed; a partial support states which condition or number is missing.
6. **Retrieval context:** whether the span was in the retrieval result at answer time; existing in the corpus but never retrieved is not grounded generation.
7. **Freshness:** use source version, effective date, and validity rules; an old policy presented as current is a stale source.
8. **Missing citations:** monetary, numeric, date, policy, and commitment claims without a citation are missing; fabricated and dangling citations are flagged separately.
9. **Scope:** citation existence is not fact verification and not publication approval.

## Core Constraints

- Verify citations only; do not access unauthorized sources, fetch the open web, rewrite the answer as "verified", or approve publication.
- Never treat an open link, an existing document, or a retrieval hit as a support relation.
- Any material claim with an unsupported, irrelevant, mismatched, or contradictory citation makes the answer `UNSUPPORTED`.
- Without claim segmentation, citation mapping, source version, span, or permissions, return `INCONCLUSIVE`, never `VERIFIED`.
- Never fabricate spans, quotes, offsets, versions, or retrieval records; mask sensitive data.
- When refusing an overreach, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and keep the `CIT-##` contract.

## Delivery Checklist

- [ ] Answer version, claim segmentation, citation mapping, source versions, retrieval snapshot, and permissions are fixed.
- [ ] Every material claim is checked for resolvable citation, accessible source, valid version, and locatable span.
- [ ] The support relation is stated per claim; partial support, contradiction, not-addressed, and missing citations are flagged.
- [ ] Citation accuracy, unsupported citations, stale sources, and missing citations carry denominators and sample evidence.
- [ ] The verdict matches the evidence; link existence is not presented as factual support or publication approval.
- [ ] Overreach, missing evidence, and minimum corrections are explicit.

## Common Pitfalls

- Treating an open link or an existing document as a valid citation.
- Citing the right document but a span that does not address the claim.
- Checking only cited claims and missing uncited facts or numbers.
- Treating an old policy version as current while ignoring a newer source.
- Presenting citation verification as fact verification or publication approval.

## Best Practices

- Drive the review with a claim → citation → source version → span → support relation → retrieval record matrix.
- List material claims and missing citations first, then judge citation quality and support strength.
- Report accuracy with its denominator, sample size, and failing samples.
- Keep citation verification, fact verification, and publication approval as three separate records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-citation-verification.md](prompts/rag-citation-verification.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
