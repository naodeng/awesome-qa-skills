# RAG Citation Verification Prompt

Verify claim by claim whether a RAG answer's claims are supported by retrieved source spans, and report citation accuracy, unsupported citations, stale sources, and missing citations; do not fetch unauthorized sources or approve publication.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the answer version, claim segmentation, citation identifiers and mapping, source text and version, effective date, span offsets, retrieval snapshot and hit records, access permissions, freshness rules, and existing verification evidence.

## What to Do

1. Restate the answer version, claim scope, citation mapping, source versions, and permission boundary.
2. Segment the answer into verifiable claims, mark material versus non-material, and list uncited claims and dangling citations.
3. For each claim, check that the citation resolves, the source is accessible, the version is valid, the span is locatable, it was in the retrieval context, and the support relation holds.
4. Classify supported, partially supported, contradicted, or not addressed; distinguish irrelevant citations, wrong documents, overreach, and fabricated citations.
5. Return the `CIT-##` verdict, per-claim evidence, metric denominators, gaps, and minimum corrections; do not access unauthorized sources or publish.

## Execution Rules

- Verify citations only; do not fetch the open web, access unauthorized sources, rewrite the answer as verified, or approve publication.
- Never treat an open link, an existing document, or a retrieval hit as a support relation; the evidence must land on the source span.
- Any material claim whose citation is irrelevant, points to the wrong document, contradicts the source, or mismatches the span makes the answer `UNSUPPORTED`.
- A material claim with no citation, a fabricated citation, or a dangling citation is `UNSUPPORTED`; a non-material missing citation may be `PARTIAL`.
- Without claim segmentation, citation mapping, source version, span text, retrieval record, or permission, return `INCONCLUSIVE`, never `VERIFIED`.
- Stale source: the version is superseded, outside its validity window, or inconsistent with the answer-time snapshot; report it as stale and state the impact.
- When asked to fetch unauthorized sources, replace verification with link existence, fabricate spans, or approve publication, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and refuse the overreach.
- Keep facts, inferences, verdicts, and Human decisions separate; mask sensitive data.

## Domain Operations and Decisions

1. Claim segmentation: claim ID, text, type (fact/number/policy/conclusion), materiality, and verifiability.
2. Citation mapping: citation ID, owning claim, one-to-many and many-to-one links, dangling citations, fabricated citations.
3. Source identity: document ID, version, hash, effective date, permission domain, and accessibility.
4. Span location: quote, offset, page, or paragraph; whether the span covers the claim's conditions and numbers.
5. Support relation: supported, partially supported, contradicted, not addressed; distinguish wrong document, wrong span, and overreach.
6. Retrieval context: whether the span appears in the answer-time retrieval result and index snapshot; a source that was never retrieved is not grounded generation.
7. Freshness: source version and validity rules, supersession, and whether an old policy is presented as current.
8. Missing citations: material claims without a citation, citations that omit a key number, and citations that only reach a landing page or title.
9. Verdict: every material claim supported by an accessible, valid, retrieved, exact span → `VERIFIED`; core conclusion holds while material claims are only partially supported, or non-material gaps or slight staleness remain → `PARTIAL`; any material claim unsupported, contradicted, mismatched, or uncited → `UNSUPPORTED`; missing segmentation, mapping, source text, version, or permission → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Answer version, claim segmentation, and material/non-material marking
- Citation mapping, dangling and fabricated citations
- Source version, effective date, permission, and accessibility
- Span text, offsets, and retrieval context
- Support relation, partial support, contradiction, and not addressed
- Denominators for citation accuracy, unsupported citations, stale sources, and missing citations
- Verdict, confidence, gaps, minimum corrections, `NOT_RUN`, and Human boundary

## Output

### Goal and Scope

### Input Audit

### CIT-## Citation Verification Findings Contract

Each entry includes at least: finding ID, claim ID and text, citation ID, source document and version, span text and offset, retrieval record, accessibility, freshness, support relation, verdict, confidence, evidence reference, gaps, and minimum correction.

### Citation Metrics and Failing Samples

Report citation accuracy (material claims with exact-span support / verified material claims), unsupported citation rate (unsupported citations / citations), stale source rate (stale citations / citations), and missing citation rate (uncited material claims / material claims), with denominators, sample size, and representative failing samples.

### Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers whether each material claim is precisely supported by an accessible, valid, retrieved source span.
- Link existence, document existence, or a retrieval hit is never written as a support relation.
- A third party can reproduce each verdict through claim → citation → source version → span.
- Unsupported, stale, missing, and unverifiable items are explicit and never silently passed.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map each citation to its claim and source span; flag citation mismatch when an existing source does not support the claim.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
