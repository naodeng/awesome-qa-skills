# UX Quality Perspective: Test-Case Writing

## Inputs

- `stage: test-case-writing`
- UI/UX requirements, prototypes, user flows, state definitions, design specifications, or existing-test context to turn into cases.

## Applicability Check

First confirm traceable UI/UX impact and a sufficiently described user task or state. If only backend scope exists, or there is no verifiable UI/flow/state evidence, return **Not applicable** with the reason, facts, gaps, and needed material; do not invent test steps, screens, controls, or expected results.

## UX Questions

- Which evidence-based cases follow from supplied tasks, navigation, hierarchy, states, feedback, consistency, responsive, or accessibility requirements?
- Which preconditions, devices/input methods, assistive technology, data, and observable outcomes are supported?
- Which gaps make an expected result unverifiable?

## Output Contract

Produce: **Summary, Facts, Evidence, Suggested cases/Findings, Risks, Information gaps, Questions, Actions, Confidence**. Cases contain only evidence-supported preconditions, steps, and expected outcomes; risks and actions have priority and owners.

## Evidence and Boundaries

- Do not invent screens, control names, copy, error states, breakpoints, screen-reader behavior, or results.
- Do not claim cases ran, implementation is correct, or experience is accepted.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
