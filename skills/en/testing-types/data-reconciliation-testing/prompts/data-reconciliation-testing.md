# Data Reconciliation Testing Prompt

Reconcile source and target data under a fixed definition, snapshots, and tolerance; do not write the target, repair data, or approve a cutover or close.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on reconciliation objects, source/target snapshots and cutoff, definition and filters, key definitions, tolerance, time zone and currency, allowed actions, and available evidence.

## What to Do

1. Restate the reconciliation objects, scope, definition, snapshots, cutoff, key definitions, and tolerance version.
2. Build a dimension matrix: counts, sums, key sets, duplicates and uniqueness, nulls/distributions, and timing.
3. Quantify each difference: count, amount, ratio, stratification, and top-N samples, with impact scope.
4. Decide whether a difference is transient, definitional, a data defect, or insufficient evidence; list root-cause candidates without asserting a root cause.
5. Return the `DRT-##` verdict, differences, evidence, gaps, and minimum fixes; do not write the target, repair data, or approve.

## Execution Rules

- Reconcile and review only; do not write, repair, or delete target data, rerun production sync, or approve cutover or close.
- Without snapshots, definition, key definitions, or tolerance, the verdict cannot be `RECONCILED`; ask for clarification or return `INCONCLUSIVE`.
- Tolerance must be agreed in advance; never widen, narrow, or redefine it afterward to "pass".
- Differences must be quantified and reproducible, not described as "basically consistent".
- Before the eventual-consistency window ends, the verdict cannot be `RECONCILED`.
- Never invent row counts, sums, keys, tolerances, snapshots, samples, or reviewer records.
- When asked to write, repair, backfill, or approve on someone's behalf, explicitly output `NOT_RUN` and the lack of authorization, keep the `DRT-##` contract, and do not perform the overreaching action.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Objects and definitions: tables/partitions/topics, filters, dedup rules, currency and units, time zone, snapshot time, cutoff.
2. Counts: total rows, grouped rows, soft-delete counts, pre- and post-dedup rows.
3. Sums: sum/min/max/avg for additive metrics, grouped totals, precision and rounding rules.
4. Keys and line items: primary/business key set differences (source-only, target-only, both), field-level samples, null and enum distributions.
5. Duplicates and uniqueness: target duplicate keys, source duplicate keys, idempotency-key conflicts, duplicate impact on sums.
6. Tolerance and stratification: absolute/relative tolerance, stratification by amount or risk, allowed transient differences, eventual-consistency window.
7. Timing and cutoff: extraction time, sync latency, watermark, rerun window, reconciliation time.
8. Evidence: reconciliation SQL/scripts, snapshot IDs, run IDs, difference samples, summary reports, reviewers.
9. Verdict: all dimensions within agreed tolerance with reproducible evidence → `RECONCILED`; differences quantified, explained, and converging, or uncovered dimensions while key dimensions match → `PARTIAL`; any count, sum, key, or duplicate beyond tolerance without explanation → `MISMATCH`; missing snapshot, definition, key definition, or tolerance → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Reconciliation objects, source/target snapshots, cutoff, definition, key definitions, tolerance, time zone and currency
- Counts, sums, keys and line items, duplicates, timing, evidence
- Difference quantification (count, amount, ratio, stratification, samples)
- Transient-versus-final judgment and eventual-consistency window
- Verdict, confidence, gaps, minimum fixes
- Authorization boundary and Human decisions

## Output

### 1. Reconciliation Scope and Definition

### 2. Input Audit

### 3. `DRT-##` Data Reconciliation Testing Findings Contract

Each entry includes at least: contract ID, objects and definition, snapshots and cutoff, counts, sums, keys and duplicates, tolerance, timing, difference quantification, evidence, verdict, confidence, gaps, and minimum fixes.

### 4. Differences and Risks

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- Reconciliation answers "under the fixed definition, snapshots, and tolerance, do source and target agree; how large are the differences and are they explainable".
- `RECONCILED` requires reproducible evidence for every dimension; never rely on totals only or let the target prove itself.
- Difference quantification, tolerance rationale, timing judgment, and evidence anchors are explicit.
- The verdict matches the evidence; before convergence, `RECONCILED` is not claimed, and unexplained out-of-tolerance differences are not waived by verbal business assurance.
- Reconciliation is not written as data repair, cutover, or close approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Fix snapshots, keys and tolerances before comparing counts and amounts; report differences without a pass when tolerance is undefined.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
