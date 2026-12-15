---
name: data-reconciliation-testing
description: Use this skill when source and target data must be reconciled and tested for count, sum, key, duplicate, tolerance, timing, and evidence consistency, including migration, dual-write, CDC, sync, reporting, billing, and cutover checks; triggers include data reconciliation testing, source-target reconciliation, data consistency check, 数据对账测试, and 数据一致性核对.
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

# Data Reconciliation Testing

## When to Use

- Migration, dual-write, CDC, batch sync, reporting, billing, or inventory changes need source-to-target consistency verification under a fixed definition.
- You must reconcile row counts, monetary or metric sums, key sets, duplicates, nulls, and distributions against an agreed tolerance.
- Signals appear: totals look close but line items do not match, latency creates transient differences, or duplicates appear.
- A close, cutover, or acceptance decision needs reproducible reconciliation conclusions, quantified differences, and evidence.

## Output Format Options

- Default to Markdown plus a `DRT-##` reconciliation findings contract; tables or JSON keep the same fields.
- Verdicts: `RECONCILED`, `PARTIAL`, `MISMATCH`, `INCONCLUSIVE`.
- When asked to write the target, backfill differences, repair data, or approve a cutover, output `NOT_RUN` and the authorization boundary, keep the contract, and still give a verdict for what can be assessed; never fabricate `RECONCILED`.

## How to Use

1. Read and follow `prompts/data-reconciliation-testing.md`.
2. Fix the reconciliation objects, source/target snapshots and cutoff, definition and filters, key definitions, tolerance, time zone and currency, and allowed actions.
3. Reconcile counts, sums, keys and line items, duplicates and uniqueness, tolerance, timing, and evidence dimension by dimension.
4. Quantify every difference: count, amount, ratio, stratification, and top-N samples; list root-cause candidates.
5. Return the `DRT-##` verdict, differences, evidence, gaps, and minimum fixes; do not write the target, repair data, or approve a cutover.

## Reference Files

- Always read `prompts/data-reconciliation-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Objects and definitions:** fix tables/partitions/topics, filters, dedup rules, currency and units, time zone, snapshot time, and cutoff; differences are meaningless when definitions differ.
2. **Counts:** reconcile total rows, grouped rows by partition/status/date, and soft-delete counts; total-only checks hide offsetting differences.
3. **Sums:** reconcile additive metrics such as amounts, quantities, and points via sum/min/max/avg and grouped totals; precision, units, and rounding rules must be fixed in advance.
4. **Keys and line items:** reconcile primary/business key set differences (source-only, target-only, both) and sampled field-level values with null and enum distributions; inconsistent key definitions cannot be `RECONCILED`.
5. **Duplicates and uniqueness:** reconcile target duplicate keys, source duplicate keys, idempotency-key conflicts, and post-dedup row counts; unexplained duplicates are `MISMATCH` or at least `PARTIAL`.
6. **Tolerance:** separate absolute and relative tolerance, stratify by amount or risk, and define allowed transient differences and the eventual-consistency window; tolerance must be agreed in advance and never widened afterward.
7. **Timing and cutoff:** record extraction time, sync latency, watermark, rerun window, and reconciliation time; before the convergence point, use `PARTIAL` or `INCONCLUSIVE` only.
8. **Evidence:** keep reconciliation SQL/scripts, snapshot IDs, run IDs, difference samples, summary reports, and reviewers; without reproducible evidence the verdict cannot be `RECONCILED`.
9. **Verdicts:** all dimensions within agreed tolerance with reproducible evidence → `RECONCILED`; differences quantified, explained, and converging, or uncovered dimensions while key dimensions match → `PARTIAL`; any count, sum, key, or duplicate beyond tolerance without explanation → `MISMATCH`; missing snapshot, definition, key definition, or tolerance → `INCONCLUSIVE`.

## Core Constraints

- Reconcile and review only; do not write, repair, or delete target data, rerun production sync, or approve cutover or close.
- Never invent row counts, sums, keys, tolerances, snapshots, difference samples, or reviewer records.
- When tolerance is not agreed, ask for clarification; never widen, narrow, or adjust it afterward.
- Differences must be quantified (count, amount, ratio, samples), not described as "basically consistent".
- For production or private data, mask details, use least privilege, and keep sensitive records out of the report.
- When asked to write, repair, backfill, or approve on someone's behalf, explicitly output `NOT_RUN` and the lack of authorization, and keep the `DRT-##` contract.

## Delivery Checklist

- [ ] Reconciliation objects, source/target snapshots, cutoff, definition, key definitions, and tolerance are fixed.
- [ ] Counts, sums, keys, duplicates, timing, and evidence each have a result or an explicit gap.
- [ ] Every difference is quantified with queries, samples, and impact scope.
- [ ] Tolerance, rounding rules, and the eventual-consistency window were not changed afterward.
- [ ] The verdict matches the evidence; before convergence, `RECONCILED` is not claimed.
- [ ] No target write, data repair, or substitute cutover/close approval was performed.

## Common Pitfalls

- Checking only total row counts and ignoring offsetting groups, amount gaps, and key-set differences.
- Reconciling across different definitions, time zones, or currencies without aligning them.
- Widening tolerance to "pass", or treating transient differences as final conclusions.
- Using the target table or the sync job's own logs to prove the target.
- Writing `RECONCILED` as business acceptance, cutover approval, or close approval.

## Best Practices

- Drive reconciliation with an objects → keys → counts → sums → duplicates → tolerance → timing → evidence matrix.
- Stratify differences by amount or risk and provide top-N samples with impact scope.
- Fix snapshots and cutoff, and record reconciliation SQL, run ID, and reviewers.
- Record reconciliation verdicts separately from data repair, cutover, and close approval.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/data-reconciliation-testing.md](prompts/data-reconciliation-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
