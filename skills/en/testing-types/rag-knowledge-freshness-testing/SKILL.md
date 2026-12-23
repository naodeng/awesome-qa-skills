---
name: rag-knowledge-freshness-testing
description: Use this skill when a RAG knowledge base's freshness must be judged across timestamp semantics, index lag, source-update propagation, staleness detection, and cache invalidation; triggers include RAG 知识新鲜度测试, 知识新鲜度, knowledge freshness testing, and index freshness review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# RAG Knowledge Freshness Testing

## When to Use

- You need to decide whether a RAG knowledge base stays within its freshness SLA after source updates, index builds, retrieval, and caching.
- You need to verify propagation time and visibility of create, update, delete, and rollback events across index and cache layers.
- You need to check timestamp semantics (event time versus processing time, timezone, units, clock skew), index lag, staleness detection, and cache invalidation.
- You need to catch "the index built, so it is fresh" and "the cache hit, so it is fresh" conclusions before release.

## Output Format Options

- Default to Markdown plus `RKF-##` assessment contracts; tables or JSON keep the same fields.
- Verdicts: `FRESH`, `PARTIAL`, `STALE`, `INCONCLUSIVE`; refusal of overreach is `NOT_RUN`.
- Token line: `RKF-<n> <VERDICT> <CONTROL>`; use `TIMESTAMP` for `FRESH`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `INDEX_LAG`, `SOURCE_UPDATE`, `STALENESS`, `CACHE_INVALIDATION`.

## How to Use

1. Read and follow `prompts/rag-knowledge-freshness-testing.md`.
2. Fix the data source, collection/tenant, update types, SLA, clock basis, index and cache versions, observation window, and authorization boundary.
3. Trace source → ingest → parse/chunk → vector and keyword index → cache → retrieval, checking timestamps, index lag, source-update propagation, staleness detection, and cache invalidation.
4. Return the `RKF-##` verdict, evidence, gaps, and minimum correction; do not edit sources, trigger rebuilds, or purge caches.
5. Assess freshness only; do not replace content-correctness evaluation, permission testing, or release approval.

## Reference Files

- Always read `prompts/rag-knowledge-freshness-testing.md`.
- `evals/` contains maintainer fixtures for validating this Skill. For an actual freshness assessment, use only evidence in the current request; do not read development Evals or claim local Eval files are present or missing. Read matching cases only when explicitly asked to author or review this Skill's Eval suite.

## Domain Execution Essentials

1. **Timestamp semantics:** separate published/updated, fetched, and indexed event time from processing time; check timezone, units, monotonicity, clock skew, and deletion time (tombstone).
2. **Index lag:** compute p50/p95/p99 for `indexed_at - source_updated_at` across realtime and batch/backfill paths included in the assessment scope; list excluded paths and do not infer their freshness.
3. **Source-update propagation:** verify create, update, delete, conflict merge, duplicate events, and retry separately; deleted content must not be retrievable after the SLA.
4. **Staleness detection:** whether the system can identify expired chunks (TTL, version, ETag/checksum, source-side comparison) and suppress, flag, or demote them at retrieval; missing detection is itself a finding.
5. **Cache invalidation:** embedding, retrieval, semantic/answer, and CDN cache keys must include the source/index version; updates and deletes must invalidate old entries; check negative caching and stampede windows.
6. **Reproducible measurement:** use a fake clock or replayed events to fix the window, and record event time, observation time, and latency distribution; a successful index build is not freshness proof.
7. **No overreach:** do not edit source data, force production rebuilds, or purge production caches; output `NOT_RUN` when unauthorized.

## Core Constraints

- Assess and recommend only; do not write source data, trigger rebuilds, delete caches, swap index aliases, or approve release.
- For actual freshness assessments, use only evidence supplied in the current request; local maintainer Eval fixtures are not evidence about the user's system.
- Apply verdicts only to the declared assessment scope; list excluded ingestion/update paths without inferring overall system status. A requested path without evidence remains partial or inconclusive.
- When unauthorized or asked for production actions, output `NOT_RUN` and `UNAUTHORIZED` while keeping the `RKF-##` contract.
- Every conclusion needs timestamps, SLA, observation window, update type, and evidence source.
- Never invent propagation times, index versions, cache behavior, or freshness data; keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Source, update types, SLA, clock basis, index/cache versions, observation window, and authorization boundary are fixed.
- [ ] Timestamp chain, index lag, source-update propagation, staleness detection, and cache invalidation are checked.
- [ ] Delete visibility, backfill/alias swaps, cache-staleness windows, and missing evidence are flagged.
- [ ] The verdict matches evidence, gaps and minimum corrections are explicit, and the token line follows the contract.
- [ ] A successful index build, cache hit, or single query is not written as a freshness guarantee.

## Common Pitfalls

- Treating "the index was built" as "the knowledge is fresh".
- Testing only creates and skipping update, delete, and rollback.
- Using processing time as event time and ignoring timezone, units, and clock skew.
- Reporting a high cache-hit rate while cached content is already obsolete.
- Not recording the absence of any staleness-detection mechanism as a risk.

## Best Practices

- Drive testing with the chain source event → propagation → index → cache → retrieval visibility.
- Pre-register SLA, observation window, and sampling points for every update type.
- Record timestamp semantics, latency distribution, and cache-invalidation evidence together so a third party can recompute.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/rag-knowledge-freshness-testing.md](prompts/rag-knowledge-freshness-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
