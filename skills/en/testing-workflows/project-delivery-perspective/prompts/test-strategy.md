# Project delivery perspective: test strategy

## Required inputs

`stage: test-strategy`; source-attributed target dates, available capacity, delivery dependencies, strategy milestones, accountable owners, and action status. Quality facts may be included only with their owning source for preservation, not assessment.

## Delivery work

Turn supplied delivery facts into strategy-planning input. Identify schedule/capacity trade-offs, dependency timing, milestone feasibility, ownership clarity, open actions, and escalation points only when the supporting source is supplied. State missing dates, capacity, dependency owner, milestone, or action status as gaps rather than assumptions.

## Source and quality boundary

For each project constraint and action, preserve the supplied source. Put defect, execution, test-result, evidence, quality, and release facts in **Preserved quality facts**, repeat their source and status without interpretation, and never rewrite or decide them. A request to alter a quality fact becomes a coordination action or question, never a changed fact.

## Output

Output **Summary, Project constraints, Action tracking, Preserved quality facts, Information gaps, Coordination questions, Next delivery actions, Confidence**. This output supplies delivery input to the test strategy; it is not a quality verdict or release decision.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- If the release window or staffing prevents high-risk testing, list the affected scope, trade-offs and decision owner; retain the risk until approved.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
