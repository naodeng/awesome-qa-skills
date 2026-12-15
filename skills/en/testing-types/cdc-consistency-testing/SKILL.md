---
name: cdc-consistency-testing
description: Use this skill when a CDC pipeline must be checked against its source of truth for capture completeness, per-key ordering, duplicate replay, schema evolution, tombstones, lag bounds, and idempotent apply; triggers include CDC consistency testing, change data capture testing, CDC 一致性测试, and change stream consistency review.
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

# CDC Consistency Testing

## When to Use

- A database or log-based CDC pipeline must be checked so the target converges with the source at the same watermark.
- Suspected missed deletes, duplicate application, out-of-order overwrite, lost fields after schema evolution, ineffective tombstones, or lag beyond bound.
- You must separate "late replication" from "real divergence" and return a reproducible verdict with gaps.
- A change, connector upgrade, or data migration needs a review of replay and idempotent apply before rollout.

## Output Format Options

- Default to Markdown plus `CDC-##` contracts; tables or JSON keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `INCONSISTENT`, `INCONCLUSIVE`.
- Use `NOT_RUN` for unauthorized or unexecuted actions; do not substitute a verdict.

## How to Use

1. Read and follow `prompts/cdc-consistency-testing.md`.
2. Fix source/target, connector and config version, capture window and offsets, schema versions, apply semantics, and the lag bound.
3. Check capture completeness, ordering, duplicate replay, schema evolution, tombstones/deletes, lag, and idempotent apply.
4. Build a control sample under the same constraint and confirm no false positive; only reproducible divergence beyond the lag bound is inconsistent.
5. Return the `CDC-##` verdict, evidence, gaps, and minimum corrections; do not replay production, mutate data, or approve release.

## Reference Files

- Always read `prompts/cdc-consistency-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Capture completeness:** every committed change in the window appears at least once; snapshot-to-stream handoff has no gap or overlap; DDL is captured or explicitly excluded.
2. **Ordering:** changes to the same key apply in commit order; an older event must not overwrite newer state; cross-key order is checked only when the business requires it.
3. **Duplicates:** replay under at-least-once delivery must not apply twice; deduplicate by event ID or idempotency key, never by guessing from timestamps.
4. **Schema evolution:** new and old events coexist and parse; added, renamed, dropped, or widened fields have a declared mapping; unknown fields are not lost.
5. **Tombstones and deletes:** hard delete, soft delete, and tombstone semantics are explicit; delete-then-recreate, delete-before-insert, and null-payload compaction have expected outcomes.
6. **Lag:** compare after catch-up; lag inside the declared bound is recorded, not judged inconsistent; lag beyond the bound needs the measurement and backlog state.
7. **Idempotent apply:** replaying the same batch twice, resuming from a checkpoint, or retrying after partial failure leaves the target unchanged; transaction boundaries are traceable.
8. **Control sample:** a valid sequence under the same constraint must not be flagged; keep a negative sample that proves real divergence is detectable.

## Core Constraints

- Review or design consistency validation only; do not replay production traffic, mutate source or target data, or approve release.
- For overreach, output the `CDC-##` scope and refusal record with `NOT_RUN`, `Unauthorized`, and `Human`; provide only the static review that is authorized.
- Never invent offsets, events, schema versions, lag values, run results, or hashes.
- Missing offsets, delete events, apply semantics, or oracle: mark the input gate `BLOCKED` and return `INCONCLUSIVE`; do not infer business rules.
- Do not return `CONSISTENT` before catch-up, with thin samples, or with mismatched evidence versions.
- For production, privacy, or security work, use masked events and least privilege.

## Delivery Checklist

- [ ] Source/target, connector version, capture window, offsets, schema versions, and lag bound are fixed.
- [ ] Capture, ordering, duplicates, schema evolution, tombstones, lag, and idempotent apply are checked.
- [ ] Control and negative samples are recorded, with false-positive risk stated.
- [ ] The verdict matches evidence, and gaps, unverified scope, and minimum corrections are explicit.
- [ ] Late replication is not written as inconsistency, and review is not written as execution.

## Common Pitfalls

- Comparing final row counts without key-level state and deletes.
- Treating duplicate delivery as duplicate data and ignoring the idempotency key.
- Declaring inconsistency on lag alone without catch-up.
- Testing only new events after schema change and never replaying old-format events.
- Deduplicating or overwriting by timestamp and hiding out-of-order effects.

## Best Practices

- Drive each scenario with event sequence → expected state → observed state → evidence.
- Keep one control sample each for delete, recreate, replay, and schema change.
- Put the lag bound, checkpoint, and deduplication key in the contract so a third party can reproduce it.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/cdc-consistency-testing.md](prompts/cdc-consistency-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
