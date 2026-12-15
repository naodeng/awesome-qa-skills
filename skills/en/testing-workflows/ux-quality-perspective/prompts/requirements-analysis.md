# UX Quality Perspective: Requirements Analysis

## Inputs

- `stage: requirements-analysis`
- Requirements, user stories, prototypes, screenshots, UI descriptions, design specifications, user flows, or acceptance criteria.

## Applicability Check

First confirm that a requirement or change exists to analyze. If not, return **Not applicable** with the reason, known facts, gaps, and needed material; do not generate findings. If a requirement exists but no prototype/UI evidence is supplied, this stage remains applicable: report only requirement facts, missing flow/screen/state/breakpoint/accessibility evidence, and questions; never assume a screen, control, copy, state, or device behavior.

## UX Questions

- Do the supplied information architecture, navigation, and content hierarchy support the target task and discoverability?
- Is evidence for interaction states, feedback, error/empty/loading states, and consistency sufficient?
- Can supplied breakpoint, device, or assistive-technology evidence support responsive and accessibility judgment?
- Which ambiguities could cause task failure, cognitive burden, exclusionary experience, or untestable risk?

## Output Contract

Produce a standalone report: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. Findings must trace to supplied UX evidence; actions name priority and a product, design, engineering, or QA owner.

## Evidence and Boundaries

- Separate facts, evidence, and inferences; without a prototype, do not treat generic UX patterns as facts about this UI.
- Do not invent screens, components, copy, interaction states, responsive behavior, accessibility results, or test results.
- Do not determine implementation correctness, API reliability, security, passed tests, or release readiness.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
