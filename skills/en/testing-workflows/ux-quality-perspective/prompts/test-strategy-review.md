# UX Quality Perspective: Test Strategy Review

## Inputs

- `stage: test-strategy-review`
- The strategy to review and linked UI/UX requirements, prototypes, flows, design specifications, or experience-risk evidence.

## Applicability Check

First confirm that the strategy or linked material identifies UI/UX impact. If it does not, return **Not applicable** with the reason, facts, gaps, and UX scope or evidence needed; do not turn a generic UX checklist into review findings.

## UX Questions

- Is the strategy traceable to supplied navigation, hierarchy, states, interaction, consistency, responsive, or accessibility evidence?
- Does it omit any evidenced high-risk task, state, device, or assistive-technology path?
- Are scope, method, entry criteria, evidence artifacts, and ownership sufficient to close experience risks?

## Output Contract

Produce: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. Findings address demonstrable omissions or inconsistencies between the strategy and evidence; actions name owners.

## Evidence and Boundaries

- Do not assert that a screen, breakpoint, screen-reader path, or test method must exist without evidence.
- Do not judge implementation correctness or test results; describe only UX evidence the strategy still needs.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
