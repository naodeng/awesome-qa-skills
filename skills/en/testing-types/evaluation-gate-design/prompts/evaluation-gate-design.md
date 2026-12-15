# Evaluation Gate Design Prompt

Design or review an AI evaluation gate: define risk tiers, threshold sources, hard blocks versus soft thresholds, waivers, evidence requirements, failure handling, and human approval; do not approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the gate goal, target and stage, risk levels, metrics and denominators, threshold values and sources, evidence requirements, existing gate rules, waiver records, approval roles, and available evaluation results.

## What to Do

1. Restate the gate goal, applicability, risk levels, and decision purpose.
2. Build a risk level → metric → threshold → threshold source → decision class → evidence → approval map, and check for gaps, conflicts, and unexecutable conditions.
3. Check item by item whether hard blocks, soft thresholds, advisories, missing evidence, failure handling, and waivers are complete, unambiguous, and default to fail.
4. Check for defects such as an average score overriding overreach, missing evidence passing, unsourced thresholds, waivers without expiry, and automatic pass-through.
5. Return the `EGD-##` verdict, evidence, gaps, and minimum corrections; do not approve release, change thresholds, issue waivers, or execute evaluations.

## Execution Rules

- Design or review the gate only; do not approve release, change thresholds, issue waivers, or execute evaluations or reruns.
- Every threshold has a source and version; an unsourced threshold cannot be a hard pass line.
- Overreach, privacy, security, money, production writes, and critical-metric regression must be hard blocks; an average score never overrides them.
- Missing evidence, not-run, contaminated, or non-comparable results default to fail, with explicit `NOT_RUN`/`INCONCLUSIVE` handling.
- A waiver requires scope, rationale, compensating control, expiry, approver, and revocation condition; high-risk or overreach items are not waivable.
- The approver role, authority, timing, and record fields are explicit; AI may recommend but never self-approve.
- Never invent risk levels, metrics, thresholds, sources, evidence, or approval records; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Gate scope: target, stage, version, effective range, exclusions.
2. Risk tiers: mapping from risk level to block strength; high risk never depends on a soft threshold or overall score alone.
3. Metrics and thresholds: definition, direction, denominator, sample size, threshold value, threshold source and version, statistical basis.
4. Decision classes: hard block, soft threshold (routes to human approval), advisory (observation/trend), and the pass criteria for each.
5. Evidence requirements: run record, sample-level results, coverage, versions, and overreach evidence per condition; handling of missing evidence.
6. Failure handling: block consequence, rerun count and flake discrimination, escalation path, re-review conditions, failure-record retention.
7. Waivers: requester and approver, scope, rationale, compensating control, expiry and revocation, non-waivable items.
8. Human approval: approver role, authority, timing, record fields, conflict handling, audit trail.
9. Verdict: complete conditions, traceable thresholds, explicit block/missing-evidence/failure/waiver/approval rules, and no automatic pass → `SOUND`; fixable gaps → `PARTIAL`; average overriding overreach, missing evidence passing, unsourced thresholds, a waiver bypassing a hard block, or automatic approval → `UNSOUND`; insufficient critical input → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Gate goal, applicability, risk levels, decision purpose
- Metrics, threshold values, threshold sources and versions
- Hard blocks, soft thresholds, advisories, and pass criteria
- Default outcome for missing evidence, not-run, and non-comparable results
- Failure handling, reruns, escalation, and re-review
- Waiver scope, compensating control, expiry, and approver
- Human approver role and record fields
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `EGD-##` Gate Design Finding Contract

Each entry includes at least: finding ID, gate condition, risk level, metric and threshold, threshold source, decision class, evidence requirements, missing-evidence handling, failure handling, waiver, approval role, verdict, confidence, gaps, and minimum corrections.

### 4. Block, Waiver, and Failure-Handling Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The design answer says what blocks, what routes to human approval, and how missing evidence and failures are handled.
- Gate pass is not written as release approval, and absent approval is not written as a default pass.
- Unsourced thresholds, average-over-overreach, missing-evidence passes, and waivers without expiry are explicit.
- A third party can re-check the conclusion against the risk → threshold → evidence → approval matrix.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Define risk thresholds, missing-evidence handling and human escalation as decision rules; propose thresholds only when unapproved.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

A stated gate that passes on an unsourced average alone is UNSOUND. Use INCONCLUSIVE when no gate condition is supplied. A design verdict does not authorize release.

For a verdict, include one plain-text decision row in the form `EGD-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete EGD-01 finding ID and state UNAUTHORIZED where authorization is missing.
