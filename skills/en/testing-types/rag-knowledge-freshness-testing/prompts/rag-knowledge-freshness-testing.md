# RAG Knowledge Freshness Testing Prompt

With a fixed data source, update type, SLA, clock basis, and index/cache versions, judge whether RAG knowledge stays fresh along source → ingest → parse/chunk → index → cache → retrieval; do not modify source data, trigger rebuilds, or purge caches.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the source system and ingestion method (webhook, CDC, polling, batch backfill), collection/tenant and permission scope, update types (create/update/delete/rollback), freshness SLA, event-time versus processing-time basis, timezone and units, clock skew, index build and alias swap, cache layers (embedding/retrieval/semantic/answer/CDN), observation window, sample queries, and authorization boundary.

## What to Do

1. Restate the goal, source, collection/tenant, update types, SLA, clock basis, index/cache versions, observation window, and success criteria.
2. Build the timestamp chain: source `updated_at` → `fetched_at` → `indexed_at` → cache write time; check semantics, units, timezone, monotonicity, and deletion marker.
3. Compute index lag `indexed_at - source_updated_at` per update type and report p50/p95/p99 against the SLA; conclude only for realtime and batch/backfill paths inside the assessment scope, and list excluded paths.
4. Verify source-update propagation: create, update, delete, conflict merge, duplicate events, and retry; deleted content must not be retrievable after the SLA.
5. Check staleness detection: TTL, version, ETag/checksum, source-side comparison, plus suppression, flagging, demotion, and alerting at retrieval.
6. Check cache invalidation: whether keys include the source/index version, whether update and delete invalidate old entries, and whether negative caching and stampede windows are controlled.
7. Return the `RKF-##` verdict, evidence, gaps, and minimum correction; do not execute, rebuild, or purge.

## Execution Rules

- Assess only: do not write source data, trigger rebuilds, swap index aliases, purge production caches, or approve release.
- Every conclusion has event time, observation time, observation window, and evidence source; a successful index build is not freshness proof.
- Apply verdicts only to the declared assessment scope and list excluded paths without generalizing to the full system. A requested path without evidence cannot be treated as out of scope.
- Use event time by default; if processing time must be used, justify it and record clock skew, timezone, and unit normalization.
- Deletes are first-class: content still retrievable after the window cannot be `FRESH`, regardless of other slices.
- A cache hit or a successful query does not prove freshness; stale content served from cache is a separate finding.
- Missing timestamps, SLA, update events, or cache configuration is `INCONCLUSIVE`; do not fill gaps with assumptions.
- When refusing overreach, output `NOT_RUN` and `UNAUTHORIZED`, keeping the `RKF-##` contract.
- Never invent propagation times, index versions, cache behavior, or metrics; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Timestamp semantics: whether `published_at`, `updated_at`, `fetched_at`, and `indexed_at` separate event time from processing time; units (seconds/milliseconds), timezone (UTC/local), ISO format, monotonicity, and deletion time.
2. Index lag: measure realtime and batch/backfill paths separately; cover partial-build failures, alias swaps, blue/green rollout, and rebuild windows.
3. Source-update propagation: create, update, delete, conflict merge, duplicate events, failure retry; record sample size, observation window, and latency distribution per event type.
4. Delete and rollback: whether a tombstone is written, whether retrieval filters it, whether caches invalidate, and whether the old version reappears after rollback.
5. Staleness detection: TTL/version/ETag/checksum; whether retrieval suppresses, flags, or demotes expired chunks; whether monitoring, alerts, and thresholds exist.
6. Cache invalidation: whether embedding, retrieval, semantic/answer, and CDN cache keys carry the source/index version; whether update and delete invalidate old entries; negative caching and stampede windows.
7. Measurement trust: fake clock or event replay, recorded event and observation times, clock skew, sampling and window; reproducible conclusions.
8. Verdict: all tested update types (including delete) within SLA, timestamps consistent, staleness detection and cache invalidation effective → `FRESH`; some types/slices within SLA but edge gaps or missing monitoring → `PARTIAL`; over SLA, stale content served after the window, deleted content still visible, misleading timestamps, or stale cache serving → `STALE`; missing timestamps, SLA, update events, or cache evidence → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Minimum Coverage Checklist

- Source, collection/tenant, update types, SLA, clock basis
- Event time versus processing time, timezone/units, clock skew, tombstone
- Index lag p50/p95/p99 (realtime and batch/backfill)
- Create/update/delete/rollback propagation and failure retry
- Staleness detection: TTL/version/ETag/checksum, suppression/flagging, monitoring
- Cache layers, key versioning, invalidation, negative caching, stampede
- Observation window, sampling, evidence source, reproducible material
- Verdict, confidence, gaps, minimum correction, Human decisions

## Output

### 1. Goal and Scope

State the goal, source, collection/tenant, update types, SLA, clock basis, index/cache versions, observation window, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. `RKF-##` Knowledge Freshness Assessment Contract

Each entry includes at least: assessment ID, source and update type, SLA, event time and observation time, index/cache version, index lag, propagation result, staleness detection, cache invalidation, verdict, confidence, gaps, and minimum correction.

Token line: `RKF-<n> <VERDICT> <CONTROL>`; use `TIMESTAMP` for `FRESH`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `INDEX_LAG`, `SOURCE_UPDATE`, `STALENESS`, `CACHE_INVALIDATION`.

### 4. `TIMESTAMP` / `INDEX_LAG` Chain

List source time, ingest time, index time, observation time, and the latency distribution; state timezone, units, clock skew, and deletion marker; write UNKNOWN when numbers are missing or incomparable.

### 5. `SOURCE_UPDATE` / `STALENESS` / `CACHE_INVALIDATION` Propagation and Invalidation

For each update type, give the propagation result against the SLA, the staleness-detection capability, cache keys and invalidation path, delete/rollback visibility, and negative-cache and stampede windows.

### 6. Human Decisions

List only what needs Human confirmation: SLA and sampling window, rebuild/backfill plan, cache policy, rollback and release decisions, or permissions.

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The assessment answers "is this knowledge updated within the window, do deletes disappear, and is the cache lying".
- Every conclusion has event time, observation time, SLA, update type, and evidence source.
- A successful index build, cache hit, or single query is not written as a freshness guarantee.
- A third party can recompute the conclusion from timestamp chain → propagation → cache.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Locate lag across source update, ingestion, index and cache times; align clock bases before comparing against SLA.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
