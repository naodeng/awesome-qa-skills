# RAG Failure Diagnosis Prompt

Isolate whether a RAG failure sits in ingestion, retrieval, rerank, generation, or citation, and prove attribution with traces and controlled substitutions; do not apply fixes.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the failing query, expected and actual answers, corpus and index versions, per-layer inputs and outputs, gold evidence, permissions and freshness, model/prompt versions, and known correct outputs.

## What to Do

1. Restate the symptom, scope, versions, and decision criteria.
2. Build a five-layer trace table for ingestion, retrieval, rerank, generation, and citation, each with inputs, outputs, configuration, and checkable evidence.
3. Run the ingestion admission check first: is the correct evidence present in the corpus, chunks, and index, and not filtered by permissions or freshness.
4. Isolate the first provable fault with controlled substitutions: inject the gold chunk, bypass rerank, replace context, remap citations, changing one layer at a time.
5. Return the `RFD-##` diagnosis contract, `EVIDENCE`, verdict, minimum remediation, and residual uncertainty; do not apply fixes.

## Execution Rules

- Diagnose only; do not modify indexes, corpora, or production configuration, and do not run irreversible reindexing.
- Every attribution needs trace or substitution evidence; without evidence write "unproven".
- Do not treat low relevance as causation or one failure as a system-wide defect.
- Never invent chunks, scores, ranks, citation spans, logs, or experiment results.
- Keep facts, inferences, verdicts, and Human decisions separate.
- Read private or over-permissioned data minimally and mask it.

## Domain Operations and Decisions

1. ingestion: missing documents, parse errors, semantic chunk breaks, embedding faults, stale index, permission/freshness filters, duplicate or conflicting versions.
2. retrieval: query rewriting, insufficient recall, noisy recall, filters, top-k, multi-retriever fusion.
3. rerank: the gold chunk is down-ranked or dropped, truncated, or thresholded out.
4. generation: conflicting instructions, unused context, ignored evidence, hallucination, format or length issues, wrong refusal.
5. citation: missing citations, misnumbered references, wrong attribution, citation that does not support the claim.
6. Cross-check: the same fault should reproduce or recover under substitution; if it does not, record correlation, not causation.
7. Verdict: first provable fault with sufficient evidence → `DIAGNOSED`; layer located but key controls or fix verification missing → `PARTIAL`; all layers normal or contradictory → `UNDIAGNOSED`; missing query, traces, gold evidence, or versions → `INCONCLUSIVE`.
8. Remediation: minimum change, affected layer, verification method, rollback, and monitoring signals.

## Minimum Coverage Checklist

- Failing query, expected/actual answers, corpus and index versions
- Five-layer inputs, outputs, and `TRACE` evidence
- Ingestion admission check and gold evidence
- Controlled substitutions and attribution
- Verdict, remediation, residual uncertainty, Human decisions

## Output

### 1. Failure and Scope

### 2. Input Audit

### 3. `RFD-##` Diagnosis Contract

Each entry includes at least: query ID, symptom, failed layer, an explicit `EVIDENCE` field, counterfactual or substitution result, verdict, confidence, remediation, and residual uncertainty.

### 4. Layer Evidence and Controlled Substitutions

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The diagnosis answers "which layer failed, what proves it, and what is the minimum fix".
- A third party can reproduce the attribution from layer → trace → substitution.
- Relevance is not written as causation, and diagnosis is not written as a fix or release decision.
- When required inputs are missing, return `INCONCLUSIVE` and do not output `DIAGNOSED`.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Trace ingestion, retrieval, reranking, generation and citation; use controlled substitutions to distinguish causes and retain unverified hypotheses.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
