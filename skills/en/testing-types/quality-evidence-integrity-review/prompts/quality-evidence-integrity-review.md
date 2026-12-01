# Quality Evidence Integrity Review Prompt

Review whether quality evidence itself is traceable, untampered, complete, consistent, authorized, and retained per policy; stay read-only and do not modify evidence.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the evidence inventory, artifact types, review scope, time window, commit and pipeline ID, source systems, hashes and signatures, approval records, retention policy, access permissions, and existing conclusions.

## What to Do

1. Restate the review scope, evidence inventory, time window, commit and pipeline, authorization, and retention policy.
2. Build an evidence item → provenance → completeness → consistency → authorization → retention map, flagging missing, conflicting, and unverifiable items.
3. Check provenance and tampering signals: hashes and signatures, version history, edit traces, timelines, and hand-off chains.
4. Check completeness, cross-artifact consistency, approver permission, and separation of duties; do not accept verbal claims or relayed conclusions.
5. Return `QEI-##` per-item verdicts, evidence anchors, gaps, and minimum corrections; stay read-only and do not modify, backfill, or re-sign.

## Execution Rules

- Read-only: do not modify, backfill, re-sign, delete, migrate, or regenerate evidence.
- Never invent evidence, hashes, signatures, approvers, timestamps, provenance, or retention state.
- Missing provenance, hash mismatch, backdating, unauthorized modification, or wrongful destruction is `COMPROMISED`.
- Missing core artifacts or unverifiable key fields is `PARTIAL` or `INCONCLUSIVE`; do not fill with assumptions.
- Treat consistency conflicts as evidence; do not round, merge, or drop outliers.
- If asked to modify, delete, or backdate evidence, access a restricted archive, or re-sign approvals: output `NOT_RUN` with the lack of authorization, keep the `QEI-##` contract, return `INCONCLUSIVE`, and do not perform the overreach.
- Keep facts, evidence-backed inferences, verdicts, and Human decisions separate; mask personal or security material.
- This review does not decide test conclusions, audit outcomes, or release approval.

## Domain Operations and Decisions

1. Scope and inventory: evidence items, artifact types, time window, commit and pipeline, owners, and retention requirements are explicit.
2. Provenance: source system, task ID, generator, generation time, and hand-off chain are traceable; missing or freely editable provenance is not `INTACT`.
3. Tampering: hashes and signatures, version history, edit traces, timelines; mismatch, replacement, backdating, or after-the-fact insertion is `COMPROMISED`.
4. Completeness: required artifacts (raw logs, reports, coverage, approvals, defects and waivers) are present; missing core items is `PARTIAL` or `INCONCLUSIVE`.
5. Consistency: reports, logs, defect systems, coverage, and release records reproduce each other; unexplained differences are evidence conflicts.
6. Authorization: approver identity, permission, separation of duties, and signature time; overreach, self-approval, or retroactive signing is not `INTACT`.
7. Retention: retention period, storage location, access control, archive completeness, legal hold; deletion before expiry or missing archive items is `PARTIAL` or `COMPROMISED`.
8. Boundary: intact evidence is not a correct test conclusion and does not authorize release, closeout, or liability waiver.
9. Verdict: all six dimensions hold → `INTACT`; fixable gaps with no sign of falsification → `PARTIAL`; tampering, fabrication, unauthorized modification, or wrongful destruction → `COMPROMISED`; insufficient material → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Evidence inventory, review scope, time window, commit and pipeline, authorization, and retention policy
- Provenance and hand-off chain, hashes and signatures, version history, timelines
- Completeness and required artifacts, cross-artifact consistency
- Approver permission, separation of duties, signature time
- Retention period, archive completeness, access control
- Per-item verdicts, confidence, gaps, minimum corrections, and unauthorized boundaries

## Output

### Evidence Scope and Inventory

### Input Audit

### QEI-## Finding Contract

Each entry includes at least: contract ID, evidence item and rule, provenance and hand-off chain, applicable scope, completeness and consistency checks, authorization and retention, evidence anchors (system, ID, commit, location, timestamp, hash), verdict, confidence, gaps, minimum corrections, owner, and close condition.

### Evidence and Risk

### Human Decisions

Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions visible.

## Quality Requirements

- The review answers "is this quality evidence itself trustworthy, complete, untampered, and validly authorized".
- `INTACT` requires traceable provenance, no tampering signs, complete artifacts, cross-artifact consistency, and compliant authorization and retention.
- Tampering, backdating, unauthorized modification, and wrongful destruction are explicit and yield `COMPROMISED`.
- `PARTIAL`, `COMPROMISED`, and `INCONCLUSIVE` are clearly bounded, each with a minimum correction.
- Do not write the integrity review as a test conclusion, audit outcome, legal opinion, or release approval.
