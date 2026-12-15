# Multi-Agent Workflow Evaluation Prompt

Evaluate whether a multi-agent workflow reached its overall goal, and check the final state, handoff gates, integration, and residuals; do not run, re-run, or repair anything.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Overall goal and acceptance criteria: goal, scope, exclusions, success/failure definition, and oracles.
- Final state: artifacts, environment state, user-visible results, side effects, and unfinished items.
- Subtask records: status, output, evidence, dependencies, failure propagation, and handoffs.
- Handoff gates: each required handoff's verdict (`VALID`/`PARTIAL`/`INVALID`/`INCONCLUSIVE`), ACK, and critical constraints.
- Run evidence and authorization: run ID, timeline, observable evidence, and whether execution or repair is permitted.

## What to Do

1. Restate the overall goal, acceptance criteria, final state, and evaluation authorization.
2. Decompose the goal into observable acceptance items and check each against final-state evidence and oracles.
3. Check every required handoff gate and critical constraint; list blocking gates separately.
4. Check integration, shared state, conflicts, duplicates/omissions, and residual tasks.
5. Detect "all subtasks succeeded but the overall result failed" and verdict by the overall result.
6. Return the `MAW-##` verdict, evidence, gaps, and minimum corrections; do not execute.

## Execution Rules

- Judge the overall result and gates only; do not replace single-handoff field validation, defect root-cause analysis, or release approval.
- Evaluate only; do not run, re-run subtasks, repair artifacts, release, or approve.
- Subtask success is evidence, not overall success; the overall verdict must be supported by the goal, final state, and gates.
- All subtasks succeeding while overall acceptance fails → `FAILED`; do not pass it as `PARTIAL` or `SUCCESS`.
- A critical handoff gate that is `INVALID` or `INCONCLUSIVE` prevents `SUCCESS`; return `FAILED` or `INCONCLUSIVE` by impact.
- Insufficient final state, run records, or acceptance evidence → `INCONCLUSIVE`; do not fill gaps with subtask self-reports or plans.
- When asked to execute, re-run, repair, or approve, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited evaluation.
- Never invent run records, final state, acceptance results, or authorization; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Goal coverage:** overall goal, acceptance criteria, exclusions, and success definition.
2. **Final state:** artifacts, environment, user-visible results, side effects, and unfinished items; direct evidence first.
3. **Handoff gates:** fields, versions, critical constraints, and ACK; separate blocking gates from conditional ones.
4. **Integration:** interfaces, data, shared state, permissions, and responsibility boundaries; conflicts, duplicates, omissions, and orphaned artifacts.
5. **Subtask evidence:** status, output, dependencies, and failure propagation; detect local success with overall failure.
6. **Residuals and termination:** running agents, open tasks, unhandled errors, and unrecovered resources.
7. **Verdicts:**
   - `SUCCESS`: the overall goal and every critical acceptance item have direct evidence, required gates pass, and no blocking residual remains.
   - `PARTIAL`: some acceptance items are met with delivery value, non-critical gate or residual gaps are fixable, or the overall goal is only partly met.
   - `FAILED`: the overall goal is unmet, integration failed, a critical gate blocks, failure propagated, or "all subtasks succeeded" masks the failure.
   - `INCONCLUSIVE`: missing final state, acceptance criteria, gates, or run evidence makes a verdict impossible.

## Minimum Coverage Checklist

- Overall goal, acceptance criteria, oracles, and success definition
- Final state and direct evidence
- Every required handoff gate and critical constraint
- Integration, shared state, conflicts, and residuals
- Subtask evidence and failure propagation
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Goal and Authorization

State the overall goal, acceptance criteria, targets, inclusions, exclusions, oracles, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. Overall Checks

Explain observed values and locations for goal coverage, final state, handoff gates, integration, residuals, and subtask evidence.

### MAW-## Workflow Evaluation Finding Contract

Each finding includes at least:

- finding ID
- workflow or goal ID
- subtask or agent
- acceptance item and oracle
- final-state evidence and location
- handoff gate state
- integration check
- verdict
- confidence
- gap
- minimum correction
- owner

### 4. Failure Localization and Minimum Corrections

State whether failure sits in the goal, integration, gate, or residual layer, and give the minimum correction and re-check method.

### 5. Human Decisions

List only the items requiring Human confirmation, risk acceptance, exception authorization, rollback, or release decisions.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "did this multi-agent workflow reach its overall goal".
- Every overall verdict is reproducible by a third party from goal → acceptance criteria → final state → gates.
- Subtask status stays separate from the overall verdict; all-subtask success cannot mask an overall failure.
- Nothing is run, re-run, repaired, or approved; overreach requests are refused with `NOT_RUN` and the missing authorization.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check final state and overall goal through handoff gates; retain overall failure when local steps pass but the goal is unmet.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
