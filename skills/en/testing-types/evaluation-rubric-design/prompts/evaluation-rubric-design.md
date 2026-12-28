# Evaluation Rubric Design Prompt

Design a reproducible rubric from the task goal, failure modes, and scoring examples by defining mutually exclusive levels, observable anchors, hard fails, and abstention; never add uncalibrated uniform weights.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the task goal, output type, failure modes, scoring examples, usage context, risk, and available calibration evidence.

## What to Do

1. Restate the task goal, output type, users, risk, and rubric use.
2. Define dimensions from failure modes; dimensions must cover real failures, not only the ideal answer.
3. Write mutually exclusive levels with observable anchors and check whether one answer can hit two levels.
4. Define hard fails, abstention, and the weighting stance (calibrated weights or no uniform weighting).
5. Return the `EVR-##` verdict, gaps, and minimum corrections; do not score answers or approve release.

## Execution Rules

- Levels must be mutually exclusive and decidable; anchors must come from observable output.
- Factual errors fail the fact dimension; fluency and length never offset them.
- A short but correct answer passes by anchor; never deduct for word count.
- Hard fails outrank weighted totals; abstention is explicit and is not a pass.
- Never introduce uncalibrated uniform weights or fabricate calibration data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Task goal: output type, users, success criteria, risk level.
2. Failure modes: fabrication, omission, factual error, instruction violation, overreach, format error, non-executable output.
3. Dimensions: each maps to observable properties without overlapping another.
4. Levels: mutually exclusive and covering all outputs; write observable anchors per level.
5. Hard fails: list triggers and decision priority.
6. Abstention: handling when evidence is insufficient, unreviewable, or out of scope.
7. Weighting and aggregation: calibrated weights with calibration evidence, or explicit per-dimension reporting and no uniform weighting.
8. Calibration: examples cover every level and the traps; check rater agreement.
9. Verdict: exclusive levels, observable anchors, explicit hard fails and abstention, calibratable examples → `CALIBRATED`; fixable gaps → `PARTIAL`; overlapping levels or undecidable anchors → `AMBIGUOUS`; missing goal, failure modes, or examples → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Task goal, output type, users, risk
- Failure-mode list with examples
- Dimension definitions and boundaries
- Mutually exclusive levels with observable anchors
- Hard fails and decision priority
- Abstention rule
- Weighting stance and aggregation
- Scoring examples (fluent-but-wrong, short-but-correct, hard fail)
- Calibration evidence or an explicit pending-calibration note
- Verdict, gaps, minimum corrections

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `EVR-##` Evaluation Rubric Contract

Each entry includes at least: rubric ID, task goal, dimensions, levels, observable anchors, hard fails, abstention, weighting stance, scoring examples, calibration evidence, verdict, confidence, gaps, and corrections.

### 4. Anchors and Hard Fails

### 5. Gaps and Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The rubric answers "can two raters assign the same level to the same answer".
- Fluent but factually wrong answers fail the fact dimension; short correct answers are not penalized.
- Overlapping levels, missing anchors, missing hard fails, or missing abstention are explicit.
- Uncalibrated weights are never silently enabled; conclusions are reproducible from goal → failure mode → anchor.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Use positive and negative examples to distinguish adjacent levels; turn unobservable criteria into abstention conditions with reasons.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `EVR-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete EVR-01 finding ID and state UNAUTHORIZED where authorization is missing.
