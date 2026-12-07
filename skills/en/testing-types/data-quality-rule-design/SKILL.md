---
name: data-quality-rule-design
description: Use this skill when data quality rules must be designed for completeness, uniqueness, validity, timeliness, consistency, thresholds, ownership, and false-positive handling; triggers include data quality rule design, data quality thresholds, 数据质量规则设计, and 质量规则评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Data Quality Rule Design

## When to Use

- You need executable data quality rules for tables, fields, metrics, or data products instead of a vague "ensure quality" statement.
- You need coverage of completeness, uniqueness, validity, timeliness, and consistency with thresholds, measurement windows, owner roles, and alert levels.
- You need to assess false-positive risk, explainability, and the exception or waiver process.
- You need a governance path for rule review, change, retirement, and rollback.
- Not for: executing rules, connecting to production databases, migration validation, or release approval.

## Output Format Options

- Default to Markdown plus `DQR-##` data quality rule design finding contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`; mark unauthorized execution, threshold changes, or go-live requests as `NOT_RUN`.

## How to Use

1. Read and follow `prompts/data-quality-rule-design.md`.
2. Fix the data object, field semantics, business definitions, volume, update frequency, and allowed actions.
3. Design the five rule dimensions with thresholds, windows, owners, alerts, exceptions, and false-positive handling.
4. Return the `DQR-##` verdict, rule list, evidence, gaps, and minimum corrections; do not execute rules, change thresholds, or approve go-live.
5. Review rule design only; do not replace migration validation, pipeline testing, or release approval.

## Reference Files

- Always read `prompts/data-quality-rule-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Completeness:** required-field null rate, foreign-key existence rate, and partition coverage; thresholds bind to a measurement window and volume.
2. **Uniqueness:** primary-key or business-key duplicate counts and rates plus deduplication semantics; cross-table uniqueness states its join scope.
3. **Validity:** type, range, enum, format, precision, timezone, and business rules; invalid values must be locatable to rows.
4. **Timeliness:** arrival delay, update delay, and batch SLA; thresholds in minutes or hours match the business promise.
5. **Consistency:** cross-table or cross-system reconciliation, state-machine agreement, and detail-versus-summary agreement; differences need tolerance and explanation.
6. **Thresholds and false positives:** threshold source, baseline, seasonality, allowlists and waivers, sampling review, false-positive rate, and tuning process.
7. **Ownership and governance:** every rule has an owner role, alert level, close condition, review path, change path, and rollback.
8. **No overreach:** designed rules are not execution, threshold changes, or go-live approval.

## Core Constraints

- Review rule design only; do not connect to production databases, execute rules, change thresholds, write configuration, or approve go-live.
- Never invent field semantics, thresholds, baselines, false-positive rates, or owner roles.
- If missing schema/field semantics, business thresholds or measurement windows, or owner roles would change rule meaning, return INCONCLUSIVE. You may list questions, but do not fill the gaps with assumptions to raise the verdict.
- A rule without field semantics, a measurement window, or an owner cannot be `SOUND`.
- For production, privacy, or credentials, apply least privilege, isolation, and masking.
- When asked to execute rules, change thresholds, or approve go-live, output `NOT_RUN` and refuse the overreach.

## Delivery Checklist

- [ ] Data object, field semantics, business definitions, volume, and update frequency are fixed.
- [ ] Five rule dimensions, thresholds, windows, owners, alerts, exceptions, and false-positive handling are covered.
- [ ] Every rule is executable in principle, locatable, and closable.
- [ ] The verdict matches evidence; insufficient information is `INCONCLUSIVE`, overreach is `NOT_RUN`.
- [ ] Rule design is not written as execution, threshold change, or go-live approval.

## Common Pitfalls

- Writing only "not null, unique, valid" without thresholds, windows, and measurement semantics.
- Inventing thresholds without a baseline, seasonality, or false-positive cost.
- Leaving rules without an owner, alert level, or close condition.
- Ignoring exceptions and waivers, so noisy rules are silently disabled.
- Writing rule design as go-live approval.

## Best Practices

- Drive design with a dimension → field → rule → threshold → window → owner → false-positive handling matrix.
- Give each rule a reproducible expression outline without executing it and a way to locate differing rows.
- Version, review, gray-observe, and roll back every rule change.
