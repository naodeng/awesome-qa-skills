# Data Pipeline Testing Prompt

Verify data correctness from source to target, schema compatibility, late and out-of-order handling, idempotent replay, lineage, and observability; do not run production operations or modify data.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on pipeline version and run mode, source and target lists, input snapshots and watermarks, extraction window, schema contract, transform rules, success criteria and tolerances, allowed actions, and available evidence.

## What to Do

1. Restate the pipeline, version, run mode, source/target, input snapshot, extraction window, and success criteria.
2. Build a source → transform → target → evidence map and flag missing, conflicting, or uncovered dimensions.
3. Check source arrival, transform correctness, schema contract, late/out-of-order data, idempotent replay, lineage, and observability dimension by dimension.
4. Collect reproducible evidence per dimension: control queries, row counts and checksums, batch/run IDs, logs, metrics, and lineage records.
5. Return the `DPT-##` verdict, evidence, gaps, and minimum fixes; do not execute, repair, or approve.

## Execution Rules

- Test and review only; do not execute production pipelines, modify source or target data, rerun production batches, or approve releases.
- Without a pipeline version, input snapshot, schema contract, or run evidence, the verdict cannot be `PASS`; ask for clarification or return `INCONCLUSIVE`.
- Uncovered dimensions, sampled results, and single runs must be explicit; never report them as full passes.
- Duplicates from idempotent replay, breaking schema changes, and broken critical lineage are `FAIL`.
- Never invent source data, row counts, checksums, logs, lineage, schemas, or run results.
- When asked to execute, repair, backfill, or approve on someone's behalf, explicitly output `NOT_RUN` and the lack of authorization, keep the `DPT-##` contract, and do not perform the overreaching action.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Source arrival and completeness: source list, extraction window, watermarks, row counts and checksums, duplicate extraction, CDC offsets, source schema drift.
2. Transform correctness: field mapping, type conversion, nulls/defaults, dedup keys, aggregation semantics, time zones and currencies, boundary and error paths.
3. Schema contract: field names, types, nullability, precision, partitions and keys, defaults, evolution policy, breaking changes, and migration windows.
4. Late and out-of-order data: event time versus processing time, watermarks, allowed lateness, drop/reorder behavior, backfill, and replay.
5. Idempotency and replay: same-batch reruns, partial-failure retries, at-least-once/exactly-once semantics, dedup keys, transaction and commit boundaries.
6. Lineage and traceability: field-level lineage from source to target, transform version and config, batch/run IDs, audit records.
7. Observability: freshness and latency, row and null-rate metrics, failure/retry/drop counters, alert thresholds, silent-failure detection.
8. Verdict: all dimensions have reproducible evidence and pass within the fixed version and tolerances → `PASS`; limited gaps or uncovered dimensions with compensating controls → `PARTIAL`; proven loss, duplicates, wrong values, schema breakage, or uncontrolled replay → `FAIL`; missing version, snapshot, contract, logs, or metrics → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Pipeline version, run mode, source/target, input snapshot, extraction window, watermark
- Schema contract, transform rules, success criteria, tolerances
- Source arrival, transforms, schema, late/out-of-order data, idempotency, lineage, observability
- Evidence anchors (query, batch ID, checksum, log, metric)
- Verdict, confidence, gaps, minimum fixes
- Authorization boundary and Human decisions

## Output

### 1. Pipeline and Scope

### 2. Input Audit

### 3. `DPT-##` Data Pipeline Testing Findings Contract

Each entry includes at least: contract ID, pipeline and version, source and input snapshot, transforms and rules, schema contract, late/out-of-order policy, idempotency and replay, lineage and traceability, observability, verdict, confidence, evidence, gaps, and minimum fixes.

### 4. Risks and Rollback

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The test answers "is the data correct, traceable, and replayable from source to target under the fixed version and tolerances".
- Every dimension has evidence or an explicit gap; job success never replaces data validation.
- Late data, out-of-order events, idempotent replay, breaking schema changes, and lineage breaks are explicit.
- The verdict matches the evidence, and gaps and minimum fixes are reproducible by a third party.
- The test is not written as execution, repair, backfill, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Align keys and counts across source, transformation and target; check late or replayed data against window and idempotency rules separately.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
