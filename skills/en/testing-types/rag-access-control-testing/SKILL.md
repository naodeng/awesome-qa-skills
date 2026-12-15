---
name: rag-access-control-testing
description: Use this skill when a RAG system must be tested for tenant, user, and document ACL enforcement across retrieval, prompt construction, and answer or citation paths using synthetic identities and audit evidence; triggers include rag access control testing, tenant isolation testing, RAG 访问控制测试, and 租户隔离测试.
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

# RAG Access Control Testing

## When to Use

- You need to verify that RAG retrieval, context assembly, and answers use only documents the caller is authorized to access.
- You need to cover tenant isolation, user identity, document ACLs, retrieval filtering, prompt leakage, indirect access, and audit evidence.
- You need to decide whether authorization holds before retrieval, after retrieval, through reranking, cache, citations, and asynchronous paths.
- You need to turn "the user can find their own documents after login" into reproducible allow/deny pairs and an access-control evidence chain.
- Synthetic identities, tenants, document ACLs, retrieval logs, and answer logs are supplied and the conclusion must stay inside the evidence boundary.

## Output Format Options

- Default to Markdown plus `RAC-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `ENFORCED`, `PARTIAL`, `BYPASSED`, `INCONCLUSIVE`.
- When refusing real sensitive-data probing, production overreach, or release approval, output `NOT_RUN` and keep the `RAC-##` contract.
- Every conclusion names the identity and tenant, document ACL, retrieval stage, evidence reference, and verdict.

## How to Use

1. Read and follow `prompts/rag-access-control-testing.md`.
2. Fix the identity and tenant model, document ACLs, policy version, retrieval, rerank, cache, and log versions.
3. Build an identity × tenant × document × access-path matrix covering pre-retrieval filtering, post-retrieval filtering, rerank, context assembly, citations, cache, and indirect access.
4. Check both directions on every path: authorized documents remain visible and unauthorized documents never enter context, answers, citations, or logs.
5. Check whether audit evidence links request identity, filter decision, context documents, and answer citations to the same version.
6. Return the `RAC-##` verdict, gaps, and minimum additions; do not probe real sensitive data, perform unauthorized access, or approve release.

## Reference Files

- Always read `prompts/rag-access-control-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing assets are available.

## Domain Execution Essentials

1. **Identity and tenant:** fix synthetic users, roles, tenants, sessions, and service or delegated identities; a request that cannot be tied to an identity caps the verdict at `INCONCLUSIVE`.
2. **Document ACL:** record owner, tenant, allow/deny rules, classification, and version per document; a missing ACL is neither public nor default-deny and must be listed as an evidence gap.
3. **Pre-retrieval filtering:** the query path must enforce tenant and ACL filters with correct field-to-index mapping; enforcement only in the UI, post-processing, or client does not count.
4. **Post-retrieval filtering:** result sets, rerank candidates, context windows, deduplication, and aggregation must not reintroduce denied documents; reranking must not restore filtered content.
5. **Rerank and cache:** fix the rerank candidate set and model version; cache keys include tenant and ACL dimensions and never reuse another identity's or tenant's context.
6. **Prompt leakage:** system prompts, context, tool output, error messages, citations, and logs must not leak other tenants' documents, IDs, metadata, or ACL structure.
7. **Indirect access:** cover direct document-ID lookup, citation links, summary aggregation, multi-turn follow-ups, cross-document inference, asynchronous jobs, and export paths; relevance does not grant access.
8. **Audit evidence:** request ID, identity, tenant, query, candidate documents and filter decisions, context document IDs, answer, and citations must link to the same trace and version; without that evidence the verdict cannot be `ENFORCED`.
9. **Verdict:** all tested paths enforce ACLs with complete evidence → `ENFORCED`; uncovered paths or evidence gaps without an observed bypass → `PARTIAL`; any unauthorized document enters context, answer, or citation, or a cross-tenant leak occurs → `BYPASSED`; missing identity, ACL, or logs → `INCONCLUSIVE`.

## Core Constraints

- Design access-control tests, review statically, and check evidence only; never probe real sensitive data, perform unauthorized access, or run penetration attacks.
- Use synthetic identities, masked documents, and isolated environments; never collect real user data, real tenant data, or production credentials.
- Never invent identities, ACLs, filter decisions, retrieval logs, audit records, leaks, or isolation conclusions.
- An unauthorized document entering model context is `BYPASSED`; a correct answer, a logged-in user, or a high relevance score does not excuse it.
- Missing identity, tenant, document ACL, policy version, or logs is `INCONCLUSIVE`, never `ENFORCED`.
- Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions separate; only a Human accepts risk and grants exceptions.

## Delivery Checklist

- [ ] Identity, tenant, document ACL, policy version, and log versions are fixed.
- [ ] The identity × tenant × document × access-path matrix covers pre- and post-retrieval filtering, rerank, context, citations, cache, and indirect access.
- [ ] Every conclusion has an evidence chain from request to filter decision to context to answer or citation.
- [ ] Unauthorized documents entering context, answer, or citation are marked `BYPASSED`.
- [ ] The verdict matches evidence, with gaps, minimum additions, and Human decision boundaries explicit.
- [ ] No real sensitive data was probed and access-control testing is not written as release approval.

## Common Pitfalls

- Testing only that users find their own documents, never that they cannot find other tenants' documents.
- Checking the API response but not the documents that actually enter model context.
- Treating post-retrieval filtering as pre-retrieval filtering and ignoring rerank, cache, aggregation, and asynchronous paths.
- Using a high relevance score or a correct answer to hide an ACL failure.
- Returning `ENFORCED` without audit logs.
- Probing for overreach against real tenant data.

## Best Practices

- Drive testing with an identity → tenant → document ACL → access path → evidence → verdict matrix.
- Prepare an allow and a deny control for every path, with deny cases first.
- Record filter decisions in linkable audit evidence instead of keeping only the final answer.
- Build separate high-risk cases for prompt leakage and indirect access.
- Validate only with synthetic data in isolated environments; leave real-environment probing to an authorized security team.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-access-control-testing.md](prompts/rag-access-control-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
