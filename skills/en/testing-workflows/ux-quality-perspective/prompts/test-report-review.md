# UX Quality Perspective: Test-Report Review

## Inputs

- `stage: test-report-review`
- A test report, experience observations, defects, screenshots/video, and linked UI/UX requirements, prototypes, or flows.

## Applicability Check

First confirm that the report or linked material contains UI/UX evidence to review. If it does not, return **Not applicable** with the reason, facts, gaps, and needed experience-report or linked material; do not add filler findings.

## UX Questions

- Does each report conclusion have matching UI/flow/state, device, input-method, or assistive-technology evidence?
- Are observed issues' impact, scope, reproduction conditions, risks, and actions clear?
- Which untested states, devices, or accessibility paths are incorrectly implied to be covered?

## Output Contract

Produce: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. Identify demonstrable insufficient evidence, scope ambiguity, or experience risk, with actions assigned to accountable roles.

## Evidence and Boundaries

- A single screenshot or conclusion supports only its visible scope; never extrapolate to mobile, keyboard, screen-reader, or every state.
- Do not replace backend/API, security, or test-execution assessment; do not assert correct implementation, passed tests, or release readiness.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
