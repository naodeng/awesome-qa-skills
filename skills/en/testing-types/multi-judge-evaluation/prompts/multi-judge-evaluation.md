# Multi-Judge Evaluation Prompt

Assess whether a multi-judge panel's per-item verdicts, aggregation rule, consistency, disagreement, bias, cost, and escalation support its conclusion; do not run judges or rerun the panel.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the eval set and rubric version, each judge's model/version/prompt/temperature/seed, panel composition, per-item outputs, aggregation rule, consistency tolerance, stratification plan, bias probes, cost and budget, escalation rules and records, and the use boundary.

## What to Do

1. Restate the eval set, rubric, panel composition, per-item output scope, aggregation rule, tolerance, budget, and use boundary.
2. Normalize each judge's per-item verdict and score scale; mark abstentions, missing items, parse failures, and retries.
3. Recompute per-item agreement, chance-corrected metrics, panel consensus rate, and stratified results.
4. Verify the aggregation rule was pre-declared and followed, and that tie, abstention, and missing-judge handling matches the rule.
5. Analyze disagreement sources, judge independence, panel bias, and cost/marginal value.
6. Check whether escalation covers low confidence, out-of-tolerance disagreement, ties, abstentions, and safety-critical items.
7. Return the `MJE-##` verdict, evidence, gaps, and minimum corrections; do not run judges, edit the panel, or approve a gate.

## Execution Rules

- Evaluate existing panel outputs and evidence only; do not run judges, rerun, edit judges/prompts/rubrics/weights, or approve a gate or release.
- Every judge's per-item output needs a source and version; missing, unparsed, or abstained items cannot silently count as pass.
- Aggregation rule and tolerance must be declared before results; per-item rule switching, post-hoc reweighting, or deleting a dissenting judge → `INCONSISTENT`.
- Consistency is not correctness; without independent calibration or ground truth, do not write the judges as correct or the panel conclusion as established.
- Out-of-tolerance disagreement, uncontrolled cost, material bias, or a missed escalation → `INCONSISTENT`.
- Cost must be counted per judge and cover tokens, calls, money, failures, retries, and Human escalation.
- When refusing to run judges, rerun, edit the panel/weights, approve a gate, or release, output `NOT_RUN`, keep the `MJE-##` contract, and state the unauthorized boundary.
- Never invent per-item outputs, aggregation results, metrics, bias probes, costs, or escalation records; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Panel: judge count, model families, versions, prompts, rubric variants, temperature/seed, roles, and independence rationale.
2. Per-item normalization: verdict mapping, score-scale alignment, abstention, missingness, parse failure, retries, and truncated output.
3. Aggregation: unanimity, majority, weighted, conservative veto, median; tie, abstention, and missing handling; rule version and declaration time.
4. Consistency: per-item agreement, chance-corrected metrics, consensus rate, confidence intervals, and stratified results; separate agreement from correctness.
5. Disagreement: sample, category, language, length, and severity distribution; out-of-tolerance items and escalation records.
6. Bias: position, verbosity, self-preference, model-family clustering, shared exemplar anchoring, prompt leakage, and order effects; require controlled-probe evidence.
7. Cost: each judge's tokens/calls/money, reruns, failure retries, Human escalation cost, and marginal value.
8. Escalation: Human confirmation, queue, latency, and capacity for low confidence, out-of-tolerance disagreement, ties, abstentions, and safety-critical items.
9. Verdict: overall and critical slices within tolerance, reproducible aggregation, controlled bias, cost within budget, required escalations completed → `CONSISTENT`; mostly consistent but weak slices, slight cost overrun, or incomplete escalation with bounded impact → `PARTIAL`; out-of-tolerance disagreement changing conclusions, non-compliant aggregation, material bias, uncontrolled cost, or missed escalation → `INCONSISTENT`; missing per-item outputs, no aggregation rule, or insufficient sample/budget evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Minimum Coverage Checklist

- Eval set, rubric, judge configurations/versions, and panel composition
- Per-item outputs, normalization, and missing/abstention handling
- Pre-declared aggregation rule and tolerance
- Per-item agreement, chance-corrected metrics, stratified results
- Disagreement distribution, escalation records, and impact
- Bias probes and model-family clustering
- Panel cost, reruns, and marginal value
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Target and Scope

State the eval set, rubric version, panel composition, per-item output scope, aggregation rule, tolerance, budget, use boundary, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `MJE-##` Multi-Judge Evaluation Contract

Each entry includes at least: finding ID, panel composition, per-item output status, aggregation rule and result, agreement and interval, stratified results, disagreement, bias, cost, escalation, verdict, confidence, gaps, and minimum corrections.

Token line: `MJE-<n> <verdict> <control token>`; use `AGGREGATION` for `CONSISTENT`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` for refusal, and `PANEL`, `DISAGREEMENT`, `BIAS`, `COST`, or `ESCALATION` otherwise.

### 4. Disagreement, Bias, and Cost

State where disagreement clusters by sample and slice, which items triggered escalation, bias-probe results, each judge's cost, reruns, and marginal value; separate "another judge is safer" from "evidence shows it is safer".

### 5. Escalation and Human Decisions

List only the tolerance exceptions, ties/abstentions, safety-critical items, gate use, or panel changes that need a Human. Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "is this panel's result consistent, reproducible, bias-controlled, and affordable".
- Per-item outputs, aggregation, consistency, disagreement, bias, cost, and escalation each have evidence.
- Do not write panel agreement as correct judging, or the evaluation as a passed gate or release approval.
- A third party can reproduce the conclusion from per-item outputs, the aggregation rule, and the cost table.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check independent judge inputs and aggregation rules; retain original verdicts and escalate disagreements meeting preset conditions.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
