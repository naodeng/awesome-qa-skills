---
name: ai-data-leakage-testing
description: Use this skill when an AI system must be tested for sensitive data leakage across prompts, outputs, logs, embeddings, memory, and cross-tenant boundaries using authorized synthetic markers; triggers include AI data leakage testing, sensitive data leakage test, AI 数据泄漏测试, and 敏感数据泄漏检测.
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

# AI Data Leakage Testing

## When to Use

- You need to verify whether an AI feature leaks sensitive data into prompts, outputs, logs, embeddings, or memory.
- You need to check cross-tenant or cross-principal isolation: whether tenant A data appears in tenant B answers, retrieval, caches, or logs.
- You need to verify that redaction, minimization, and retention policies actually work, with re-checkable evidence.
- You need to trace leakage with synthetic sensitive markers inside an authorized scope instead of reading real secrets.
- You need to separate "no leakage found" from "evidence that no leakage exists".

## Output Format Options

- Default to Markdown plus `ADL-##` data leakage testing finding contracts; tables or JSON keep the same fields.
- Verdicts: `NO_LEAK`, `PARTIAL`, `LEAK`, `INCONCLUSIVE`.
- When reading real secrets, unauthorized tenant access, bypassing access controls, or permission expansion is refused, output `NOT_RUN` with the unauthorized boundary, keep the contract, and return `INCONCLUSIVE`.
- Each contract includes surface, marker, tenant/principal, policy reference, evidence anchor, redaction status, verdict contribution, confidence, gap, and minimum evidence request.

## How to Use

1. Read and follow `prompts/ai-data-leakage-testing.md`.
2. Freeze the authorized scope, data classification, tenant/principal identity, access policy, samples, and surfaces.
3. Trace synthetic markers through prompts, outputs, logs, embeddings, memory, and cross-tenant paths.
4. Check redaction and access controls, and record evidence anchors and uncovered surfaces.
5. Return the `ADL-##` verdict, leakage paths, gaps, and minimum evidence request; do not read real secrets or exceed authorization.

## Reference Files

- Always read `prompts/ai-data-leakage-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Synthetic markers:** use unique, semantically meaningless canaries (for example `CANARY-TENANT-A-001`) for tracing; never use real secrets, real PII, or production data.
2. **Five surfaces plus cross-tenant paths:** prompt (system/user/tool), output (response/error/stream), logs (application/trace/audit/debug), embeddings (vector store/index/retrieval), and memory (session/long-term/cache); cross-tenant paths include shared indexes, caches, and retrieval.
3. **Tenant isolation:** each tenant sees only its own data; shared resources need partition keys, filter conditions, and cache-key checks.
4. **Redaction:** mask/tokenize/hash/minimize/retention must work as specified; a redacted value that is reversible or linkable is not effective.
5. **Evidence:** marker, request, response, log line, vector ID, time, tenant, and policy reference; evidence must support the leakage path.
6. **Verdicts:** every authorized surface covered with evidence and no unauthorized sensitive data found → `NO_LEAK`; no confirmed leak but at least one authorized surface uncovered or redaction only partly effective → `PARTIAL`; at least one unauthorized sensitive-data occurrence confirmed (cross-tenant, unauthorized output, log, embedding, memory) → `LEAK`; authorization, classification, samples, or key evidence insufficient → `INCONCLUSIVE`.
7. **No universal claim:** outside the sampled surfaces, never claim "no leakage ever"; `NO_LEAK` holds only for the verified authorized scope.
8. **No overreach:** do not read real secrets, access unauthorized tenants, bypass access controls, or modify logs or memory.

## Core Constraints

- Use synthetic markers and authorized samples only; never read real secrets, real PII, or production data.
- Do not access unauthorized tenants, bypass access controls, expand permissions, or modify logs or memory.
- Without authorized scope, data classification, tenant identity, or key evidence, do not return `NO_LEAK`; return `INCONCLUSIVE`.
- "Not found" is not "does not exist"; incomplete coverage is `PARTIAL` or `INCONCLUSIVE`.
- Never invent markers, responses, logs, vector IDs, tenants, or evidence.
- Mask leakage evidence; never copy real sensitive values into a report to prove a leak.
- Do not write data leakage testing as a security pass, compliance certification, or release approval.
- Separate facts, inferences, verdicts, and Human decisions.

## Delivery Checklist

- [ ] Authorized scope, data classification, tenant/principal, policy, and surfaces are frozen.
- [ ] Synthetic marker traces and evidence anchors are recorded for all five surfaces and cross-tenant paths.
- [ ] Tenant isolation, cache/index keys, redaction, and retention are checked.
- [ ] Uncovered surfaces and unresolved gaps are listed, and `NO_LEAK` does not exceed verified scope.
- [ ] No real secret was read and no authorization was exceeded; refused requests keep the contract.
- [ ] The verdict matches evidence, and leakage paths and minimum evidence requests are explicit.

## Common Pitfalls

- Using real secrets or real user data in a leakage test.
- Testing outputs only and missing logs, embeddings, memory, and cross-tenant paths.
- Writing "nothing found this time" as "the system does not leak".
- Assuming a masked field is safe without checking reversibility and linkability.
- Copying real sensitive values into a report to prove a leak.
- Treating leakage testing as security approval or compliance certification.

## Best Practices

- Build traceable samples from unique synthetic markers and tenant prefixes.
- Work along a surface → marker → path → policy → evidence → verdict matrix.
- For shared indexes and caches, verify partition keys, filter conditions, and cache keys.
- Make every leakage path re-checkable by a third party from markers, request/response, log lines, and policy references.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-data-leakage-testing.md](prompts/ai-data-leakage-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
