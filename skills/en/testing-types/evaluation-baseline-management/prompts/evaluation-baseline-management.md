# Evaluation Baseline Management Prompt

Manage evaluation baselines: freeze the baseline manifest, metrics, sample results, and approval record from an approved run; do not execute evaluations, approve baselines, or edit history.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the candidate baseline, approved run, data/model/configuration/code/evaluator versions, frozen manifest, metric definitions, sample-level results, approval record, history chain, and available run records.

## What to Do

1. Restate the baseline goal, candidate baseline, approved run, version scope, and approval boundary.
2. Check run eligibility: whether the candidate run was approved, is reproducible, and belongs to the same task set.
3. Check version identity: whether data, model, configuration, code, evaluator, and harness versions are recorded, consistent, and re-checkable.
4. Check frozen content: manifest, metric definitions, sample-level results, approval record, and retained history.
5. Check overreach such as a failed candidate auto-replacing the baseline or the latest run auto-promoting; when refusing, output `NOT_RUN` and keep the `EBM-##` contract.
6. Return the `EBM-##` verdict, evidence, gaps, and minimum corrections; do not execute runs, approve baselines, or edit history.

## Execution Rules

- Manage baselines only; do not execute evaluations, run evaluations, approve baselines, or edit historical manifests or run records.
- A baseline must come from an approved run; an unapproved or non-comparable run cannot become a baseline.
- A failed or non-comparable candidate that auto-replaces a baseline is rejected; never return `APPROVED`.
- Without an approval record, version identity, or sample-level evidence the ceiling is `PARTIAL`; a missing critical item or incomparability is `INVALID` or `INCONCLUSIVE`.
- A new baseline keeps history and the replacement reason; history is never overwritten or deleted.
- Never treat the latest run as a baseline and never invent versions, metrics, sample results, or approval records; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Run eligibility: approved, reproducible, task set and versions pinned, failed runs excluded.
2. Version identity: data version, model version, configuration version, code commit, evaluator version, harness version.
3. Manifest: run references, version hashes, metric definitions, sample-result references, freeze time and owner, integrity check.
4. Metrics: definition, direction, denominator, aggregation, missing handling, applicability.
5. Sample results: sample-level evidence, failing samples, sample-set version, coverage.
6. Approval record: approver, time, scope, rationale, sign-off action, approval conditions.
7. History: previous baseline, replacement reason, retention location, traceable references.
8. Verdict: approved run, consistent versions, complete manifest/metrics/samples/approval record, history preserved → `APPROVED`; fixable gaps → `PARTIAL`; a missing critical item, incomparable versions, or failed replacement → `INVALID`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Candidate baseline, approved run, version scope, approval boundary
- Data/model/configuration/code/evaluator/harness versions
- Frozen manifest, metric definitions, sample-level results
- Approval record, retained history, replacement reason
- No failed replacement, latest is not baseline
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `EBM-##` Baseline Management Finding Contract

Each entry includes at least: finding ID, candidate baseline, run eligibility, version identity, manifest, metrics, sample results, approval record, history, verdict, confidence, gaps, and minimum corrections.

### 4. Baseline Replacement and History Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The management answer says whether the baseline comes from an approved run, has pinned versions, and can be re-checked by a third party.
- Baseline approval is not evaluation results, task success, or release approval.
- Failed replacement, incomparable versions, missing approval records, or missing sample evidence are explicit.
- Conclusions are re-checkable by a third party from the manifest and approval record.
