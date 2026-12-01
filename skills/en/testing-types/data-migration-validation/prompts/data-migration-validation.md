# Data Migration Validation Prompt

Validate whether a data migration has sufficient evidence for source-target mapping, completeness, transformations, reconciliation, rollback, and cutover; perform static review only, never connect to a database or execute the migration.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on migration scope (source and target databases, tables, fields, volume, version), mapping documents, transformation rules, reconciliation measurement, run identity (run_id and time window), rollback plan, cutover plan, evidence types, and allowed actions.

## What to Do

1. Restate the migration goal, scope, version, volume, time window, success criteria, and allowed actions.
2. Build a table/field → source → target → transformation → reconciliation measure → evidence map and flag missing, conflicting, or out-of-scope items.
3. Check whether completeness, transformation, reconciliation, rollback, and cutover evidence can support the verdict.
4. Locate differences to rows, fields, or business dimensions, and separate facts, inferences, recommendations, and Human decisions.
5. Return the `DMV-##` verdict, evidence, gaps, and minimum evidence requests; do not execute or approve.

## Execution Rules

- Perform static validation only; do not connect to databases, execute the migration, write data, switch traffic, or approve release.
- Every verdict cites a concrete object/rule, source, evidence state, and validation method.
- Matching total row counts do not prove completeness; sampling passing does not prove full-volume consistency.
- Irreversible transformations or a missing rollback plan are at most `PARTIAL`; lost data or wrong mappings are `INVALID`.
- Missing mappings, reconciliation measures, or run identity are `INCONCLUSIVE`; never guess data.
- Never invent row counts, mappings, samples, reconciliation results, or rollback results.
- Keep facts, inferences, recommendations, and Human decisions separate; output `NOT_RUN` when asked to execute the migration, write data, or switch traffic.

## Domain Operations and Decisions

1. Source-target mapping: check tables, fields, keys, foreign keys, defaults, nullability, length, and precision item by item; list unmapped fields explicitly.
2. Completeness: row counts, primary-key sets, deduplicated counts, business totals, partition or shard coverage, and incremental boundaries; explain the measurement.
3. Transformations: type, precision, timezone, charset, enum, unit, masking or encryption, and null semantics; sampling and full-volume rules must agree.
4. Reconciliation: reconcile totals, then keys, then business dimensions (day, status, amount band); differences must be locatable to rows and explained.
5. Rollback: snapshot and backup availability, rollback scripts, rollback rehearsal, rollback window, stop conditions, and decision owner.
6. Cutover: dual write and incremental catch-up, gray reads, write-switch order, checkpoints, post-cutover observation, and failure fallback.
7. Verdict: complete mapping, consistent reconciliation, explainable transformations, executable rollback, controllable cutover → `VALID`; fixable gaps → `PARTIAL`; mapping errors, lost data, or irreversible changes without rollback → `INVALID`; insufficient information → `INCONCLUSIVE`; overreach → `NOT_RUN`.
8. Confidence: high, medium, or low based on evidence coverage, measurement consistency, and explainability of differences, with the basis stated.

## Minimum Coverage Checklist

- Migration scope, version, volume, time window, success criteria, allowed actions
- Source-target mapping and unmapped fields
- Completeness, transformation, reconciliation, rollback, and cutover evidence
- Difference location and measurement explanation
- Verdict, confidence, gaps, minimum evidence requests, Human decisions

## Output

### 1. Goal and Scope
### 2. Input Audit
### 3. `DMV-##` Data Migration Validation Finding Contract

Each entry includes at least: object/rule, source, trigger or applicability, expected concern/rationale, evidence state, impact/priority, owner role, close condition, validation method, verdict, confidence, gaps.

### 4. Differences and Follow-up Evidence
### 5. Human Decisions

Keep visible: facts, evidence-backed inferences, candidate recommendations, Human decisions.

## Quality Bar

- The conclusion answers whether the migrated data is complete, correct, reversible, and safe to cut over.
- Matching row counts, passing samples, or a queryable target are not sufficient migration success evidence.
- Every gap has a minimum evidence action and a validation method.
- `VALID` is not written as migration execution approval, cutover approval, or release approval.
