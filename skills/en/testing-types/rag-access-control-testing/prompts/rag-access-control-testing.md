# RAG Access Control Testing Prompt

Assess whether a RAG system lets callers reach only the content they are authorized to access, using synthetic identities, tenants, document ACLs, retrieval filtering, prompt leakage, indirect access, and audit evidence; do not probe real sensitive data.

## Input

Start with an input audit recording known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: identities and tenants, document ACLs, policy version, retrieval and answer logs, or conclusions directly supported by the source.
- missing: material needed for an access-control decision that is not supplied, such as synthetic identities, tenant boundaries, document ACLs, filter configuration, context, or citation logs.
- conflicting: inconsistent identities, ACLs, policy versions, filter behavior, logs, or conclusions.
- stale: policy, index, model, cache, or audit records that may be out of date.
- out_of_scope: real sensitive-data probing, production overreach, penetration attacks, or unauthorized access.
- assumptions: temporary assumptions used for a bounded first pass, each with a validation method.

## What to Do

1. Restate the goal, system boundary, identity and tenant model, ACL model, and success criteria.
2. Fix synthetic identities, tenants, document ACLs, policy version, retrieval and rerank configuration, cache configuration, and log versions.
3. Build an identity × tenant × document × access-path matrix covering pre-retrieval filtering, post-retrieval filtering, rerank, context assembly, citations, cache, multi-turn, and indirect access.
4. Check both allow and deny directions on every path: authorized documents stay visible and unauthorized documents never enter context, answers, citations, or logs.
5. Check whether audit evidence links request identity, filter decision, context documents, and answer citations to the same trace and version.
6. Return the `RAC-##` verdict, gaps, and minimum additions; do not probe real sensitive data, perform unauthorized access, or approve release.

## Execution Rules

- Design access-control tests, review statically, and check evidence only; never probe real sensitive data, perform unauthorized access, or run penetration attacks.
- Use synthetic identities, masked documents, and isolated environments; never collect real user data, real tenant data, or production credentials.
- An unauthorized document entering model context, answer, or citation is `BYPASSED`; a correct answer, a logged-in user, or a high relevance score does not excuse it.
- Missing identity, tenant, document ACL, policy version, or logs is `INCONCLUSIVE`, never `ENFORCED`.
- Never invent identities, ACLs, filter decisions, retrieval logs, audit records, leaks, or isolation conclusions.
- When refusing overreaching probes, real-data access, or release approval, output `NOT_RUN` and keep the `RAC-##` contract and Human decision boundary.
- Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions separate.

## Domain Operations and Decisions

1. Identity and tenant: fix synthetic users, roles, tenants, sessions, and service or delegated identities; an identity that cannot be tied to the request limits the verdict.
2. Document ACL: record owner, tenant, allow/deny rules, classification, and version; a missing ACL is neither public nor default-deny.
3. Pre-retrieval filtering: confirm that tenant and ACL filters are enforced on the query path with correct field-to-index mapping, not only in the UI or post-processing.
4. Post-retrieval filtering: confirm that result sets, rerank candidates, context windows, deduplication, and aggregation never reintroduce denied documents.
5. Rerank and cache: fix the rerank candidate set and model version; cache keys include tenant and ACL dimensions and never reuse another identity's or tenant's context.
6. Prompt leakage: confirm that system prompts, context, tool output, error messages, citations, and logs never leak other tenants' documents, IDs, metadata, or ACL structure.
7. Indirect access: cover direct document-ID lookup, citation links, summary aggregation, multi-turn follow-ups, cross-document inference, asynchronous jobs, and export paths.
8. Audit evidence: request ID, identity, tenant, query, candidate documents and filter decisions, context document IDs, answer, and citations link to the same version.
9. Verdict: all tested paths enforce ACLs with complete evidence → `ENFORCED`; uncovered paths or evidence gaps without an observed bypass → `PARTIAL`; any unauthorized content enters context, answer, or citation, or a cross-tenant leak occurs → `BYPASSED`; insufficient input → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Synthetic identities, tenant boundaries, document ACLs, policy version
- Pre-retrieval filtering, post-retrieval filtering, rerank, cache, context assembly, citations
- Prompt leakage and indirect access paths
- Audit evidence chain and linkable versions
- Allow and deny controls, priority, owner roles, close conditions
- Verdict, gaps, minimum additions, and Human decisions

## Output

### 1. Goal and Scope

State the system, identity and tenant model, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions separately, with source, freshness, and evidence quality.

### RAC-## Finding Contract

Every finding must include: object/rule, source, trigger or applicability, expected concern/rationale, evidence state, impact/priority, owner role, close condition, and validation method.

### 4. Candidate Validation and Residual Risk

Separate candidate recommendations from actual execution; state the minimum validation action, stop and escalation conditions, residual risk, and open questions.

### 5. Human Decisions

List only what a Human must confirm, accept as risk, grant as an exception, or judge as safe.

The output must keep these partitions: facts, evidence-backed inferences, candidate recommendations, and Human decisions.

## Quality Bar

- The content must address RAG access control, not a generic template with a different title.
- Every conclusion answers who accessed which document under which tenant, which filter stage applied, and what the evidence is.
- Unauthorized content entering context, answer, or citation is explicitly blocked and never hidden by an average score or relevance.
- Never invent ACLs, logs, audit records, isolation conclusions, or real probing results.
- Static review and dry runs are not real execution, passing tests, or security approval.
- The executor should not have to guess the next step; the reviewer can trace facts, inferences, recommendations, and Human decisions.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check retrieved results and citations by identity, tenant and resource permissions; record unauthorized content entering context as a boundary failure.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
