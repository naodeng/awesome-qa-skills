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

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Freeze data, model, configuration and result hashes; retain candidate status without approval and never overwrite an approved baseline.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
