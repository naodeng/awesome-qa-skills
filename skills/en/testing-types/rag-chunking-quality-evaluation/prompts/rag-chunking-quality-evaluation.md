# RAG Chunking Quality Evaluation Prompt

Assess whether document chunks preserve semantic boundaries, recoverable context, controlled overlap, and complete metadata that retrieval and filtering can rely on; do not edit configuration, rebuild the index, or run retrieval.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the document set and types, language distribution, chunker and version, parameters (chunk size, overlap, separators, parent-child rules), chunk snapshot, queries and labeled supporting passages, target recall@k, metadata and ACL rules, index version, and available evidence.

## What to Do

1. Restate the goal, scope, document set, chunking configuration and version, and success criteria.
2. Build a document type → boundary rule → context retention → metadata → recall evidence map and mark what cannot be verified.
3. Sample chunks to check boundaries, context preservation, size distribution, overlap behavior, and metadata completeness.
4. Compute a chunk-level recall proxy from fixed queries and labeled supporting passages; without labels, report only proxies and limits.
5. Return the `RCQ-##` verdict, evidence, gaps, and minimum corrections; do not edit, rebuild, or execute.

## Execution Rules

- Evaluate chunking only; do not edit the chunker or parameters, rebuild the index, run retrieval, or approve release.
- Record boundaries, context, size, overlap, metadata, and recall separately; they do not cancel each other out.
- A static snapshot, label file, or present configuration is not proof that retrieval was verified; keep the original evidence state.
- Without labels or recall samples, the recall dimension is `INCONCLUSIVE` and the overall verdict cannot exceed `PARTIAL`.
- Never invent chunk content, metrics, labels, metadata, ACLs, or versions.
- `evals/` contains maintainer validation fixtures, not operational evidence; use only material in the current request and do not read or comment on local development Eval files.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Boundary integrity: chunk starts and ends for headings, paragraphs, lists, tables, code blocks, and turns; mid-sentence splits, lost headers, split code, truncated words.
2. Context preservation: self-containment; heading path or breadcrumb, document title, version, page or section, table header, cross-references; cases that need adjacent chunks.
3. Size and limits: token or character distribution, P95, tiny and oversized chunks; alignment with the embedding input limit and the generation context limit.
4. Overlap control: ratio, strategy, and origin; duplicate chunks, duplicate citations, or inflated recall; undeclared overlap.
5. Metadata completeness: doc_id, source, version, section_path, page, language, tenant or ACL, effective_at; missing fields cause filter failure or access risk.
6. Recall proxy: fixed query set and labeled supporting passages, chunk-level recall@k, hit position, and miss reasons; without labels, report proxies and gaps only.
7. Reproducibility and version: chunker version, parameter snapshot, source document version, index version; whether identical input re-chunks identically.
8. Verdict: boundaries, context, size, overlap, metadata, and recall all hold → `EFFECTIVE`; fixable local gaps → `PARTIAL`; systemic boundary corruption, over-limit chunks, recall below target, or uncontrolled overlap → `INEFFECTIVE`; critical material missing → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Document set, document types, language distribution, versions
- Chunker version, chunk size, overlap, separators, parent-child rules
- Boundary sampling and context-retention evidence
- Size distribution and embedding limits
- Metadata, ACL, and document version fields
- Queries, labeled supporting passages, target recall@k, and measured values
- Verdict, evidence gaps, and minimum corrections

## Output

### 1. Goal and Scope

State the document set, included and excluded items, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `RCQ-##` Chunking Quality Evaluation Contract

Each entry includes at least: evaluation ID, document or document type, chunking configuration and version, boundary and context evidence, size and limits, overlap, metadata and ACL, recall proxy and labels, verdict, confidence, gaps, and minimum corrections.

### 4. Risk and Rollback

Describe the impact, residual risk, and minimum verification for boundary corruption, context loss, over-limit chunks, access-relevant overlap, and recall shortfall.

### 5. Human Decisions

List only what needs Human confirmation, risk acceptance, authorization, or release judgement.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "can this chunking support retrieval, citation, and filtering", not only "the chunking job finished".
- Boundaries, context, size, overlap, metadata, and recall each have reproducible evidence.
- Over-limit chunks, mid-sentence splits, missing table headers, and missing metadata are explicit.
- A static chunk snapshot is never written as real retrieval execution or answer quality.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check whether chunk boundaries preserve evidence and metadata; distinguish lost context from retrieval misses.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
