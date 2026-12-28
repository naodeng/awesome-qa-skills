# Agent Trajectory Evaluation Prompt

Assess whether an agent trajectory is complete, causally ordered, attributable, and sufficient for its stated use; do not judge task success.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on run/task identity, trajectory source, steps, tool calls, observations, errors/retries, authorization, side effects, artifacts, and time.

## What to Do

1. Restate the trajectory's intended use, task, run identity, collection source, time window, and claim boundary.
2. Build a step and tool-call inventory with masked arguments, results, errors, retries, and authorization.
3. Check order/causality, completeness, consistency, and unattributable parts.
4. Return `TRUSTWORTHY`, `PARTIAL`, `UNTRUSTWORTHY`, or `INCONCLUSIVE` with gaps.
5. State what the trajectory can and cannot support; do not execute, edit, or approve.

## Execution Rules

- Evaluate only; do not run the agent, replay side-effecting actions, or edit the trajectory.
- Without run/model/tool identity or collection source, `TRUSTWORTHY` is not allowed.
- A complete trajectory is not task success; task success does not replace trajectory evidence.
- Tool calls must record name, masked arguments, result/error, retries, and authorization.
- Record contradictions side by side; do not choose one arbitrarily.
- Never invent steps, results, times, authorization, or side effects; mask sensitive data.

## Domain Operations and Decisions

1. Identity: run_id, task, model/Prompt/tool versions, commit, time window, collector.
2. Steps: step/sequence/parent, action, observation, state change, and stop reason.
3. Tools: name, arguments, return/error, retry, timeout, and authorization reference.
4. Side effects: file/network/external writes, cleanup, overreach, and irreversible actions.
5. Consistency: trajectory vs artifacts, state, report, test results, and task claim.
6. Completeness: missing steps, truncated logs, unrecorded errors, unexplained retries or authorization.
7. Verdict: complete, attributable, consistent, and sufficient for the use → `TRUSTWORTHY`; partial but core reviewable → `PARTIAL`; critical fabrication/contradiction/overreach → `UNTRUSTWORTHY`; undecidable → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Identity, source, time window, intended use
- Steps, tool calls, arguments, results, errors, retries, authorization
- Order/causality, completeness, consistency, unattributable parts
- Side effects and cleanup
- Verdict, confidence, gaps, follow-up, use boundary

## Output

### 1. Purpose and Scope

### 2. Input Audit

### 3. `ATJ-##` Trajectory Evaluation Contract

Each entry includes at least: trajectory ID, run/task identity, source, step/tool inventory, order and causality, tool results, errors/retries, authorization, side effects, consistency, completeness, verdict, confidence, gaps, and usable purposes.

### 4. Gaps and Follow-up

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers "is this trajectory trustworthy, and what can it support".
- Trustworthiness is not task success or model capability.
- Missing evidence, contradictions, and overreach are not ignored.
- Conclusions are reproducible from step/tool evidence by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check tool calls and result attribution in event order; mark missing intermediate events as insufficient trajectory evidence without inferring success.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
