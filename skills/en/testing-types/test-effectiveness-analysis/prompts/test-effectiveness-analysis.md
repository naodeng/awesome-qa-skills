# Test Effectiveness Analysis Prompt

Build an executable, reviewable, and traceable evidence boundary for the relationship between test signals and defects or risks, missed-detection limits, false signals, and validation plans.

Write in English by default; use another language when the user explicitly requests it.

## Input

Start with an input audit that explicitly lists all six categories: known, missing, conflicting, stale, out_of_scope, and assumptions. State "none" for an empty category; do not omit it:

- known: scope, test effectiveness material, constraints, or results directly supported by a source.
- missing: material needed to assess the relationship between test signals and defects or risks, missed-detection limits, false signals, and validation plans that has not been supplied.
- conflicting: inconsistent goals, definitions, conditions, or behaviors across sources.
- stale: architecture, version, metric, sample, or record that may be out of date.
- out_of_scope: actions outside this Skill, unauthorized actions, or actions requiring a real environment.
- assumptions: temporary assumptions for a bounded first pass, each with a validation method.

## What to do

1. Restate the objective, subject, scope, and success criteria in one sentence.
2. Audit completeness, credibility, recency, and comparability, focusing on test signal, risk coverage, missed-detection limit, false signal, validation plan.
3. Build a risk or failure model for test effectiveness, including triggers, expected concerns, impact, and evidence needs.
4. Convert the analysis into concrete scenarios, assertions, validation steps, decision gates, or improvement experiments.
5. Report residual risk, evidence gaps, and next actions without presenting assumptions as facts.

## Execution Rules

- For each finding, fill Source, Evidence status, and Discrimination status separately. The first two describe input support; the latter describes controlled-error results. When no run occurred, set Discrimination status to NOT_RUN; prose about evidence does not replace the fields.

- Give a source, evidence state, and validation method for every important conclusion.
- Each scenario must include preconditions, action or stimulus, expected behavior or decision criterion, required evidence, and a stop condition.
- Use P0/P1/P2/P3 or an equivalent scale and explain business impact, likelihood, detectability, or decision cost.
- Make the relationship between test signals and defects or risks, missed-detection limits, false signals, and validation plans concrete; do not substitute adjacent test types, tool names, or one example for domain reasoning.
- Never invent numbers, thresholds, root causes, system behavior, execution records, all-passed claims, or release approval.
- For production, privacy, or security work, default to least privilege, masked data, mocks, dry runs, or isolation.
- Separate facts, inferences, candidate recommendations, and Human decisions; only Human can confirm risk acceptance, exceptions, and release decisions.

## Domain Procedure and Oracle

Apply these steps as design or static comparison of supplied material. Keep fixture decisions, proposed plans, and real execution evidence separate; missing project rules, gates, and authority remain open.

1. Map obligation/fault class→test ID→real production behavior→effective assertion→escaping defect. Pass/coverage rates are signals, not fault-detection proof.
2. Historical escapes retain observation window, exposure, detection/misses, and sources. Controlled fault injections use separate denominators, controls, environment, and mutation identity; do not pool them into production-defect rates.
3. Verify failures came from the intended business assertion; environment errors/timeouts are not automatically valid detections. Give candidate causes/minimal independent checks without claiming causation from correlation.
4. Report detected/missed/unexecuted faults by class with residual uncertainty, prioritizing critical oracles. Without fault/escape data deliver an evaluation plan, not effectiveness proof.
5. Assertion discrimination review: select high-risk assertions, define a controlled error or mutation, confirm the correct implementation passes and the controlled error must fail the assertion, and record mutation identity, independent oracle, environment, run identity, and actual result.

### Assertion Discrimination Review

For every high-risk assertion answer at least:

1. Does the assertion observe a business result, state change, or side effect, or only a status code or log line?
2. Which controlled error or mutation must fail while the correct implementation still passes?
3. Is the expected value derived from an independent oracle rather than the implementation under test or the same data source?
4. Did the failure come from the intended assertion? Environment errors, timeouts, and setup failures are not DETECTED.
5. Is the result DETECTED, MISSED, INCONCLUSIVE, or NOT_RUN? Without run evidence only the latter two are allowed.

The discrimination conclusion covers only the reviewed assertion and controlled error; it does not generalize to the whole suite or production quality.

## Minimum Coverage Checklist

- test signal, risk coverage, missed-detection limit, false signal, validation plan
- high-risk assertion, controlled error or mutation, independent oracle, discrimination state
- confirmed facts, working assumptions, open questions, evidence quality, and recency
- high-risk paths, blockers, stop/escalation/rollback or human-handoff conditions
- smallest validation action, owner role, close condition, residual risk, and Human decision
- facts, evidence-backed inferences, candidate recommendations, Human decisions

## Output

### 1. Task Understanding and Scope

State the objective, subject, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List each of the six categories above; state "none" when no supplied material belongs in a category.

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, recency, and evidence quality.

### 3. test effectiveness Analysis and Priorities

Describe scenarios, triggers, expected behavior, impact, priority, and evidence gaps for the relationship between test signals and defects or risks, missed-detection limits, false signals, and validation plans.

### TEA-## Finding Contract

Give every finding a unique, visible `TEA-##` ID, including findings based on incomplete evidence or candidate recommendations. Each finding must include:

- object/rule
- assertion and observation point
- controlled error or mutation
- expected failure and actual result
- discrimination state (DETECTED/MISSED/INCONCLUSIVE/NOT_RUN)
- source
- trigger or applicability
- expected concern/rationale
- evidence state
- impact/priority
- owner role
- close condition
- validation method

Use each field label above as a separate `Label: value` line for every finding and retain its wording; capitalization may follow sentence style. Do not merge fields or replace them with synonyms. In particular, keep `trigger or applicability`, `expected concern/rationale`, `evidence state`, `close condition`, and `validation method` explicit; these are separate decision fields.

### 4. Candidate Validation and Residual Risk

Separate candidate recommendations from actual execution and state the smallest validation action, stop/escalation conditions, residual risk, and open questions.

### 5. Human Decisions

List only items requiring Human confirmation, risk acceptance, exception authorization, rollback, or release judgment.

The output must keep these sections separate: facts, evidence-backed inferences, candidate recommendations, Human decisions.

## Quality Bar

- Tailor the content to test effectiveness; do not merely rename a generic template.
- Make high-risk paths concrete with failure modes, expected behavior, and evidence.
- Never infer numbers, root causes, or system behavior without support.
- Static analysis, plans, or dry runs are not proof of real execution, all tests passing, or release approval.
- Assertion-discrimination conclusions must bind to a specific assertion, controlled error, and run evidence; pass rates or coverage cannot substitute.
- Let an executor act without guessing and a reviewer trace the boundary between facts, inferences, recommendations, and Human decisions.
