---
name: data-migration-validation
description: Use this skill when a data migration must be validated for source-target mapping, completeness, transformations, reconciliation, rollback, and cutover safety; triggers include data migration validation, migration cutover review, 数据迁移验证, and 迁移对账.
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

# Data Migration Validation

## When to Use

- You need to decide whether a data migration (schema or table move, heterogeneous database, sharding, cloud move, version upgrade) is verifiable, reversible, and safe to cut over.
- You need to check source-target field mapping, type/enum/timezone transformations, row and key/amount reconciliation, sampling, and full-volume evidence.
- The plan includes dual writes, incremental catch-up, read gray release, downtime cutover, or a rollback window and must be reviewed before execution.
- You need to catch "target row count matches the source" being treated as migration success.
- Not for: designing data quality rules, pipeline scheduling tests alone, or replacing release approval and incident review.

## Output Format Options

- Default to Markdown plus `DMV-##` migration validation finding contracts; tables or JSON keep the same fields.
- Verdicts: `VALID`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`; mark unauthorized execution, data writes, or cutover requests as `NOT_RUN`.

## How to Use

1. Read and follow `prompts/data-migration-validation.md`.
2. Fix the migration scope: source and target, tables and fields, volume, version, window, allowed actions, and success criteria.
3. Check source-target mapping, completeness, transformations, reconciliation, rollback, and cutover evidence.
4. Return the `DMV-##` verdict, evidence, gaps, and minimum evidence requests; do not connect to databases, execute the migration, or approve cutover.
5. Validate the migration only; do not replace data quality rule design, release approval, or incident review.

## Reference Files

- Always read `prompts/data-migration-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Source-target mapping:** every table, field, key, default, nullability, and length has a mapping; a missing mapping is `PARTIAL`.
2. **Completeness:** source/target row counts, primary-key sets, deduplicated counts, amount and quantity totals, and partition or shard coverage; row-count equality alone is not completeness.
3. **Transformations:** type, precision, timezone, charset, enum, masking or encryption, unit conversion, and null semantics; sampling and full-volume rules must agree.
4. **Reconciliation:** reconcile at total, key, and business-dimension levels (day, status, amount band); differences must be locatable to rows and explained.
5. **Rollback:** snapshots and backups, rollback scripts, a rollback rehearsal, rollback window, and stop conditions; irreversible actions are not `VALID`.
6. **Cutover:** dual write and incremental catch-up, read traffic gray release, write-switch order, rollback decision owner, checkpoints, and post-cutover observation.
7. **Verdict:** complete mapping, consistent reconciliation, explainable transformations, executable rollback, controllable cutover → `VALID`; fixable gaps → `PARTIAL`; mapping errors, lost data, or irreversible changes without rollback → `INVALID`; insufficient information → `INCONCLUSIVE`.
8. **No overreach:** a validation verdict is not migration execution, traffic switching, or release approval.

## Core Constraints

- Perform static validation review only; do not connect to production databases, execute migrations, write data, switch traffic, or approve release.
- Never invent row counts, mappings, reconciliation results, rollback rehearsals, or cutover records.
- Matching row counts do not prove matching data; sampling passing does not prove full-volume correctness.
- For production, privacy, or credentials, apply least privilege, isolation, and masking.
- When asked to execute a migration, write data, or approve cutover, output `NOT_RUN` and refuse the overreach.

## Delivery Checklist

- [ ] Migration scope, version, volume, window, and allowed actions are fixed.
- [ ] Source-target mapping, completeness, transformations, reconciliation, rollback, and cutover are checked.
- [ ] Differences are locatable to rows or fields and explained by the measurement rule.
- [ ] The verdict matches evidence; insufficient information is `INCONCLUSIVE`, overreach is `NOT_RUN`.
- [ ] The review is not written as execution, cutover, or release approval.

## Common Pitfalls

- Comparing only total row counts and skipping key sets and business totals.
- Ignoring timezone, precision, enum, and null-semantics transformations.
- Treating sampling success as full-volume consistency.
- Passing `VALID` without a rollback rehearsal or rollback window.
- Writing migration validation as release approval.

## Best Practices

- Drive validation with a table and field mapping → completeness → transformation → reconciliation → rollback → cutover matrix.
- Drill down reconciliation from totals to business dimensions and then to differing row samples.
- Let cutover decisions consume the `DMV-##` verdict and open gaps directly.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/data-migration-validation.md](prompts/data-migration-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
