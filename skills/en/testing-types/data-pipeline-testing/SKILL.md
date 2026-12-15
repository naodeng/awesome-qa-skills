---
name: data-pipeline-testing
description: Use this skill when a data pipeline (ETL/ELT, batch, streaming, or CDC) must be tested end to end for source completeness, transform correctness, schema contracts, late and out-of-order data, idempotent replay, lineage, and observability; triggers include data pipeline testing, ETL/ELT testing, data flow validation, 数据管道测试, and ETL 测试.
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

# Data Pipeline Testing

## When to Use

- A new or changed ETL/ELT job, streaming job, CDC sync, or metric aggregation must prove end-to-end data correctness before release.
- Signals appear: data loss, duplicates, misaligned records, silent schema changes, late-data backlog, or duplicate writes on replay.
- You must separate "the job ran successfully" from "the data is correct, traceable, and replayable".
- You need to assess lineage, observability, and rollback capability from source to target, not only job status and green alerts.

## Output Format Options

- Default to Markdown plus a `DPT-##` findings contract; tables or JSON keep the same fields.
- Verdicts: `PASS`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`.
- When asked to execute a pipeline, access production, modify data, or approve a release, output `NOT_RUN` and the authorization boundary, keep the contract, and still give a verdict for what can be assessed; never fabricate `PASS`.

## How to Use

1. Read and follow `prompts/data-pipeline-testing.md`.
2. Fix the pipeline version and run mode, source and target, input snapshots and watermarks, schema contract, success criteria, tolerances, and allowed actions.
3. Verify source arrival and completeness, transform correctness, schema contracts, late and out-of-order data, idempotent replay, lineage, and observability dimension by dimension.
4. Return the `DPT-##` verdict, evidence anchors, gaps, and minimum fixes; do not run production operations or modify data.
5. Test and review pipelines only; do not replace data repair, release approval, or business acceptance.

## Reference Files

- Always read `prompts/data-pipeline-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Source arrival and completeness:** fix the source list, extraction window, watermark, row counts and checksums, duplicate extraction, and CDC offsets; missing sources, sampling bias, or a misaligned window cannot be `PASS`.
2. **Transform correctness:** check field mapping, type conversion, nulls and defaults, deduplication and aggregation semantics, time zones and currencies, and boundary/error paths; use an independent oracle (control query or expected dataset), not the pipeline's own output.
3. **Schema contract:** check field names, types, nullability, precision, partitions and keys, defaults, and evolution policy; a breaking change is `FAIL` unless a validated migration and compatibility window exist.
4. **Late and out-of-order data:** separate event time from processing time; check watermarks, allowed lateness, drop/reorder behavior, backfill, and replay; a pipeline without a lateness policy cannot be `PASS`.
5. **Idempotency and replay:** verify same-batch reruns, partial-failure retries, at-least-once/exactly-once semantics, dedup keys, and transaction/commit boundaries; duplicates or wrong overwrites on replay are `FAIL`.
6. **Lineage and traceability:** check field-level lineage from source to target, transform version and config, batch/run IDs, and audit records; broken lineage on a critical field cannot be `PASS`.
7. **Observability:** check freshness and latency, row and null-rate metrics, failure/retry/drop counters, alert thresholds, and silent-failure detection; a green job status is not data-correctness evidence.
8. **Verdicts:** all dimensions have reproducible evidence and pass within the fixed version and tolerances → `PASS`; limited gaps or uncovered dimensions with compensating controls → `PARTIAL`; proven loss, duplicates, wrong values, schema breakage, or uncontrolled replay → `FAIL`; missing version, snapshot, contract, logs, or metrics → `INCONCLUSIVE`.

## Core Constraints

- Test and review only; do not execute production pipelines, modify source or target data, rerun production batches, or approve releases.
- Never invent source data, row counts, checksums, logs, lineage, schemas, or run results.
- A sample or a single run does not represent the full population; uncovered dimensions cannot be reported as passing.
- For production, privacy, or sensitive data, use masked samples and least privilege, and keep sensitive details out of the report.
- When asked to execute, repair, backfill, or approve on someone's behalf, explicitly output `NOT_RUN` and the lack of authorization, and keep the `DPT-##` contract.

## Delivery Checklist

- [ ] Pipeline version, run mode, source/target, input snapshot, watermark, schema contract, success criteria, and tolerances are fixed.
- [ ] Source arrival, transforms, schema, late/out-of-order data, idempotent replay, lineage, and observability each have a result or an explicit gap.
- [ ] Every verdict has reproducible evidence: query, batch/run ID, checksum, log, or metric.
- [ ] Lateness windows, replay semantics, breaking schema changes, and lineage breaks are flagged separately.
- [ ] The verdict matches the evidence, with gaps and minimum fixes.
- [ ] No production operation, data modification, or substitute release approval was performed.

## Common Pitfalls

- Treating a successful job with no errors as `PASS` without checking data correctness.
- Checking row counts only, ignoring sums, nulls, duplicates, and key sets.
- Using the pipeline's own output as the oracle and proving itself.
- Ignoring late data, out-of-order events, and replay semantics after one clean run.
- Reporting a sampled pass as a full pass, or a `PARTIAL` as `PASS`.

## Best Practices

- Drive tests with a source → transform → target → evidence matrix per field and per metric.
- Keep the input snapshot, run ID, checksum, and control query for every batch.
- Design dedicated cases for idempotent replay, lateness windows, and breaking schema changes.
- Record test verdicts separately from data repair, backfill, and release approval.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/data-pipeline-testing.md](prompts/data-pipeline-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
