# Project delivery perspective: test report review

## Required inputs

`stage: test-report-review`; the report-review timing plus source-attributed meeting dates, capacity, dependencies, milestones, owners, action status, and any quality facts already recorded by their owning source.

## Delivery work

Track report-review delivery constraints and follow-up: meeting timing, available capacity, dependency blockers, milestone implications, accountable owners, action due dates, status, and escalation needs. Only record what the supplied sources establish. Treat missing source, owner, due date, dependency status, or capacity as an information gap.

## Source and quality boundary

Separate **Project constraints** and **Action tracking** from **Preserved quality facts**. Repeat quality facts exactly with their source and status for coordination only. Do not close or reprioritize defects, mark execution complete or passed, interpret evidence, issue a quality verdict, or authorize release; requests to do so remain questions/actions for the owning authority.

## Output

Output **Summary, Project constraints, Action tracking, Preserved quality facts, Information gaps, Coordination questions, Next delivery actions, Confidence**. This is delivery follow-up input, not a test-report quality verdict or release decision.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- If the release window or staffing prevents high-risk testing, list the affected scope, trade-offs and decision owner; retain the risk until approved.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
