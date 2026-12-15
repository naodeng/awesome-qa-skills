# UX Quality Perspective: Test-Case Review

## Inputs

- `stage: test-case-review`
- Existing test cases and linked UI/UX requirements, prototypes, flows, states, or design specifications.

## Applicability Check

First confirm that cases exist to review and at least one UI/UX evidence source is linked. If cases are absent or no experience-related material exists, return **Not applicable** with the reason, facts, gaps, and required material; do not fabricate omissions from a generic checklist.

## UX Questions

- Are cases traceable to existing task flows, information architecture, interaction states, consistency, responsive, or accessibility evidence?
- Do they omit any evidenced critical state, input method, device, or assistive-technology path?
- Are expected outcomes observable, reviewable, and free of unprovided UI assumptions?

## Output Contract

Produce: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. Findings identify only demonstrable coverage gaps, ambiguity, or unobservability.

## Evidence and Boundaries

- Do not guess screens, components, or breakpoints when prototypes are absent.
- Do not equate the existence of cases with execution, passing results, or release readiness.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
