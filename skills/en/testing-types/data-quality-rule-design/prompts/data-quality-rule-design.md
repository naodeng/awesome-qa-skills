# Data Quality Rule Design Prompt

Design executable, measurable, and accountable data quality rules covering completeness, uniqueness, validity, timeliness, and consistency, with explicit thresholds, windows, owners, alerts, and false-positive handling; review design only, never execute rules.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on data objects and table structures, field semantics and business definitions, volume, update frequency, existing rules and baselines, measurement windows, owner roles, false-positive history, alert channels, and allowed actions.

## What to Do

1. Restate the data object, field semantics, business definitions, volume, update frequency, success criteria, and allowed actions.
2. Design rules across completeness, uniqueness, validity, timeliness, and consistency, binding each rule to fields and measures.
3. For each rule, state thresholds, measurement window, owner role, alert level, close condition, and false-positive handling.
4. Check rule executability, explainability, false-positive risk, exceptions and waivers, and the change and rollback path.
5. Return the `DQR-##` verdict, rule list, evidence, gaps, and minimum corrections; do not execute, change thresholds, or approve go-live.

## Execution Rules

- Review rule design only; do not connect to databases, execute rules, change thresholds, write configuration, or approve go-live.
- Every rule must answer: what is the object/rule, source, trigger or applicability, expected concern/rationale, evidence state, impact/priority, owner role, close condition, and validation method.
- A rule without field semantics, a measurement window, or an owner cannot be `SOUND`.
- Thresholds must state their source (baseline, historical percentile, business promise, seasonality, or shadow run); never invent them.
- False-positive handling must include allowlist or waiver approval, sampling review, and a tuning process; missing false-positive assessment is at most `PARTIAL`.
- Never invent field semantics, thresholds, baselines, false-positive rates, alert records, or owner roles.
- Keep facts, inferences, recommendations, and Human decisions separate; output `NOT_RUN` when asked to execute rules, change thresholds, or approve go-live.

## Domain Operations and Decisions

1. Completeness: required-field null rate, foreign-key existence rate, and partition coverage; thresholds bind to window and volume.
2. Uniqueness: primary-key or business-key duplicate counts and rates plus deduplication semantics; cross-table uniqueness states its join scope.
3. Validity: type, range, enum, format, precision, timezone, and business rules; invalid values are locatable to rows.
4. Timeliness: arrival delay, update delay, and batch SLA; thresholds in minutes or hours match the business promise.
5. Consistency: cross-table or cross-system reconciliation, state-machine agreement, and detail-versus-summary agreement; differences have tolerance and explanation.
6. Thresholds and false positives: threshold source, baseline, seasonality, allowlists and waivers, sampling review, false-positive rate, and tuning process.
7. Ownership and governance: owner role, alert level, close condition, review record, change version, and rollback path.
8. Verdict: five-dimension coverage, justified thresholds, clear ownership, controlled false positives, reversible changes → `SOUND`; fixable gaps → `PARTIAL`; missing critical dimensions, invented thresholds, no owner, or no close condition → `UNSOUND`; insufficient information → `INCONCLUSIVE`; overreach → `NOT_RUN`. If missing field semantics, business thresholds/windows, or owners would change rule meaning, do not fill those gaps with assumptions to return PARTIAL or SOUND.
9. Produce a prioritized rule list and mark which rules need a shadow run before they are enabled.

## Minimum Coverage Checklist

- Data object, field semantics, business definitions, volume, update frequency, allowed actions
- Completeness, uniqueness, validity, timeliness, and consistency rules
- Thresholds, measurement windows, owner roles, alert levels, close conditions
- False-positive handling, exceptions and waivers, sampling review, tuning process
- Verdict, evidence, gaps, minimum corrections, Human decisions

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `DQR-##` Data Quality Rule Design Finding Contract

Each entry includes at least: object/rule, source, trigger or applicability, expected concern/rationale, evidence state, impact/priority, owner role, close condition, validation method, verdict, confidence, gaps.

### 4. Rule List, Thresholds, and False Positives

### 5. Human Decisions

Keep visible: facts, evidence-backed inferences, candidate recommendations, Human decisions.

## Quality Bar

- The conclusion answers whether the rules are executable, measurable, accountable, and false-positive controlled.
- Naming dimensions and fields without thresholds and windows is not a completed design.
- Every rule has an owner, a close condition, and a false-positive path.
- `SOUND` is not written as rule execution, threshold change, or go-live approval.
