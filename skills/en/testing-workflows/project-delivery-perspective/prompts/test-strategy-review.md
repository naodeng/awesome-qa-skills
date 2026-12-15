# Project delivery perspective: test strategy review

## Required inputs

`stage: test-strategy-review`; the strategy under review plus source-attributed schedule, capacity, dependencies, review milestones, owners, action status, and relevant quality facts from their owning sources.

## Delivery work

Review delivery readiness of the supplied strategy: whether its stated scope can be planned against known dates and capacity, whether dependencies and milestones have accountable owners, and whether actions have a known status. Report only source-backed constraints, conflicts, and gaps. Do not infer that a strategy is complete, testable, approved, or sufficient for quality.

## Source and quality boundary

Attribute every schedule, owner, dependency, milestone, capacity, and action-status statement. Keep quality facts in **Preserved quality facts** with their source and exact supplied status; do not turn a delivery constraint, sponsor request, or review date into a changed defect, execution, evidence, quality, or release conclusion.

## Output

Output **Summary, Project constraints, Action tracking, Preserved quality facts, Information gaps, Coordination questions, Next delivery actions, Confidence**. The result is delivery coordination input for the strategy review, never a quality verdict.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- If the release window or staffing prevents high-risk testing, list the affected scope, trade-offs and decision owner; retain the risk until approved.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
