# UX Quality Perspective: Test Reporting

## Inputs

- `stage: test-reporting`
- Traceable UX test records, observations, defects, screenshots/video, or report material related to UI/UX impact.

## Applicability Check

First confirm that material includes UI/UX impact or experience-test evidence. If it contains only backend, performance, or infrastructure results with no screen/flow/accessibility impact evidence, return **Not applicable** with the reason, facts, gaps, and UX records needed; do not generate experience conclusions.

## UX Questions

- Which observed information-architecture, state, interaction, consistency, responsive, or accessibility conclusions can records support?
- Which tasks, devices, input methods, and assistive technology are covered by evidence, and which remain unknown?
- Are risk, impact scope, reproduction conditions, ownership, and next actions traceable?

## Output Contract

Produce: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. State only observations supported by records; do not present untested dimensions as passed.

## Evidence and Boundaries

- Do not infer that all devices, states, or assistive technologies pass from one screenshot or partial record.
- Do not assert backend correctness, API reliability, security, complete test success, or release readiness.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
