# UX Quality Perspective: Test Strategy

## Inputs

- `stage: test-strategy`
- A strategy draft plus traceable UI/UX requirements, prototypes, flows, design specifications, or historical experience risks.

## Applicability Check

First confirm that the strategy scope contains traceable UI/UX impact or experience evidence. If materials are backend-only, infrastructure-only, or contain no UI impact, return **Not applicable** with the reason, known facts, gaps, and UI/flow/state evidence needed to reassess; do not generate UX-coverage findings.

## UX Questions

- Does the strategy cover evidenced task flows, information architecture, key states, consistency, responsive behavior, and accessibility risks?
- Are devices, breakpoints, input methods, assistive technology, and visual states selected from evidence?
- Can entry/exit criteria, observable signals, ownership, and risk priority support an experience decision?

## Output Contract

Produce: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. List only evidence-supported experience risks as findings; list unsupplied coverage dimensions as gaps.

## Evidence and Boundaries

- Do not derive project breakpoints, screens, screen-reader behavior, or pass criteria from generic platform assumptions.
- Do not replace test execution or claim coverage is implemented, tests passed, or release is ready.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
