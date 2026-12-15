# CDC Consistency Testing Prompt

Assess whether a CDC pipeline keeps the target consistent with the source after capture, transport, and apply; review only, do not replay production.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on source/target, connector and config version, capture window and offsets, snapshot boundary, events and keys, schema versions, apply and dedup semantics, delete policy, lag bound, oracle, and available run evidence.

## What to Do

1. Restate source/target, window, offsets, schema versions, lag bound, and success criteria.
2. Build a change event → expected target state → evidence map and check capture omissions and overlapping windows.
3. Check per-key order, duplicate replay, schema evolution, tombstones and deletes, lag, and idempotent apply.
4. Build a control sample under the same constraint and state the negative sample and false-positive boundary.
5. Return the `CDC-##` verdict, evidence, gaps, and minimum corrections; do not execute, mutate data, or approve.

## Execution Rules

- Review or design validation only; do not replay production, modify data, or approve release.
- Every consistency conclusion binds offsets or events, expected state, observed state, and evidence references.
- Missing offsets, delete events, apply semantics, or oracle → input gate `BLOCKED`, verdict `INCONCLUSIVE`.
- Do not compare final state before catch-up; only reproducible divergence beyond the bound becomes a candidate `INCONSISTENT`.
- Claim idempotency only after replay-twice leaves state unchanged, not because exactly-once is configured.
- Never invent events, offsets, schema versions, lag, hashes, or run results.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Capture: snapshot-to-stream has no gap or overlap; committed changes in the window are visible; DDL capture or exclusion is declared.
2. Ordering: same key follows commit order; late events have a policy; older events do not overwrite newer state.
3. Duplicates: replay does not apply twice; dedup by event ID or idempotency key; retries after partial failure add no side effects.
4. Schema evolution: old and new formats parse; added, dropped, renamed, or widened fields have a mapping; unknown fields and defaults are expected.
5. Tombstones: delete events, null-payload tombstones, delete-then-recreate, and compacted key state are verifiable.
6. Lag: record the measurement window and bound; compare after catch-up; beyond-bound needs sustained backlog excluded.
7. Idempotent apply: batch replay, resume from checkpoint, and retry after rollback leave the target unchanged.
8. Verdict: complete coverage, post-catch-up consistency, control sample passes → `CONSISTENT`; some scenarios unverified but no contradiction → `PARTIAL`; reproducible divergence → `INCONSISTENT`; insufficient input or evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Source/target, connector version, capture window, offsets, schema versions, lag bound
- Event → expected state → evidence map
- Capture, ordering, duplicates, schema evolution, tombstones, lag, idempotent apply
- Control sample, negative sample, false-positive note
- Verdict, gaps, unverified scope, minimum corrections

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `CDC-##` CDC Consistency Findings Contract

Each entry includes at least: CDC ID, source→target, window and offsets, schema versions, scenario, expected state, observed state, lag bound, evidence references, verdict, confidence, gaps, and minimum corrections.

### 4. Risk and Unverified Scope

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- Answer "is the target consistent with the source inside the declared window and lag bound".
- Do not write lag, thin samples, or non-execution as `CONSISTENT`.
- Missed deletes, duplicate apply, out-of-order writes, lost fields, and non-idempotent replay are explicit.
- A third party can reproduce the conclusion from event → state → evidence.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check source change sequence, target apply order and duplicates per key; do not claim complete capture without watermarks.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
