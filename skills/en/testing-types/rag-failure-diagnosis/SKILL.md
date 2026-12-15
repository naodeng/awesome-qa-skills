---
name: rag-failure-diagnosis
description: Use this skill when a RAG answer fails and the failure must be isolated to ingestion, retrieval, rerank, generation, or citation with evidence and remediation; triggers include RAG failure diagnosis, RAG root cause isolation, RAG 失败诊断, and 检索增强生成故障定位.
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

# RAG Failure Diagnosis

## When to Use

- A RAG answer is wrong, off-topic, or wrongly cited and the failure must be isolated to ingestion, retrieval, rerank, generation, or citation.
- You need to turn "the model is bad" into a provable layer failure with a minimum, verifiable remediation.
- You must separate low relevance from causal failure before changing prompts, models, or indexes.
- You have a failing query, layer traces, and known correct evidence and need a layer-by-layer comparison and attribution.

## Output Format Options

- Default to Markdown plus `RFD-##` contracts; tables or JSON keep the same fields.
- Verdicts: `DIAGNOSED`, `PARTIAL`, `UNDIAGNOSED`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/rag-failure-diagnosis.md`.
2. Fix the failing query, expected answer, corpus and index versions, five layer traces, gold evidence, permission and freshness rules, and model/prompt versions.
3. Run the ingestion admission check first, then isolate the first provable fault with controlled substitutions.
4. Return the `RFD-##` verdict, layer evidence, substitution results, remediation, and residual uncertainty; do not apply fixes.
5. Diagnose only; do not replace fix verification, regression, or release approval.

## Reference Files

- Always read `prompts/rag-failure-diagnosis.md`.
- `evals/` contains maintainer fixtures for validating this Skill. For actual failure diagnosis, use only traces and evidence supplied in the current request; do not read development Evals or claim local Eval files are present or missing. Read matching cases only when explicitly asked to author or review this Skill's Eval suite.

## Domain Execution Essentials

1. **Five-layer isolation:** ingestion (parse/chunk/embed/index/permission/freshness) → retrieval (recall) → rerank (order) → generation (context use/hallucination) → citation (support and attribution); attribute to the first provable fault.
2. **Controlled substitution:** keep the query and other layers fixed, swap one layer at a time (inject the gold chunk, bypass rerank, replace context, remap citations), and check whether the answer recovers; recovery supports attribution, no recovery rules the layer out.
3. **Evidence first:** every conclusion cites chunk IDs, scores or ranks, prompt version, citation spans, or logs; without traces, do not guess a layer.
4. **Correlation is not causation:** correct recall with a wrong answer is not a retrieval fault; a misnumbered citation is not automatically a generation fault.
5. **Verdicts:** a provable failed layer is `DIAGNOSED`; a located layer without key controls or fix verification is `PARTIAL`; all layers normal or contradictory evidence is `UNDIAGNOSED`; missing query, traces, gold evidence, or versions is `INCONCLUSIVE`.
6. **Minimum remediation:** state the affected layer, verification method, rollback, and monitoring signals, then regress after the fix.

## Core Constraints

- Diagnose only; do not modify indexes, corpora, or production configuration, and do not run irreversible reindexing.
- For actual diagnosis, use only traces and evidence supplied in the current request; local maintainer Eval fixtures are not evidence about the user's system.
- Never invent chunks, scores, ranks, citation spans, logs, or substitution results.
- Low relevance is not a causal fault, and one failure is not a system-wide defect.
- Without key traces or known correct evidence, return `INCONCLUSIVE` instead of forcing a layer.
- Read private or over-permissioned data minimally and mask it.

## Delivery Checklist

- [ ] Failing query, expected/actual answers, corpus and index versions, five-layer traces, and gold evidence are fixed.
- [ ] Ingestion, retrieval, rerank, generation, and citation are all checked.
- [ ] Each attribution has controlled-substitution evidence and separates correlation from causation.
- [ ] The verdict matches evidence, the remediation is minimal and verifiable, and residual uncertainty is explicit.
- [ ] Diagnosis is not written as fix execution, regression success, or release approval.

## Common Pitfalls

- Rewriting prompts, swapping models, or rebuilding the index as soon as the answer looks bad.
- Declaring a retrieval fault when recall is empty but the corpus, permissions, or index freshness is the real cause.
- Blaming generation for a citation numbering error caused by the citation layer.
- Treating one failing sample as system-wide quality or treating relevance as causation.

## Best Practices

- Run the "does the corpus contain the correct evidence" admission check before judging retrieval or generation.
- Keep a one-variable substitution table per layer with input changes and output changes.
- Record diagnosis and fix verification separately, then regress on the same query set.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-failure-diagnosis.md](prompts/rag-failure-diagnosis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
