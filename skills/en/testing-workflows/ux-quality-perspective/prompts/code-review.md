# UX Quality Perspective: Code Review

## Inputs

- `stage: code-review`
- A PR/diff, change description, and linked UI/UX requirements, prototypes, design specifications, or UI-test evidence.

## Applicability Check

First confirm that change material shows traceable UI/UX impact. If the change is backend-only, infrastructure-only, or explicitly has no UI impact, return **Not applicable** with the reason, known facts, gaps, and screen/flow/component-impact evidence needed to reassess; do not generate UI-defect or accessibility findings.

## UX Questions

- Does visible change align with supplied information architecture, states, interaction feedback, consistency, responsive, or accessibility requirements?
- Which evidenced UX requirements lack supporting change or test evidence?
- What UI behavior, keyboard, assistive-technology, or multi-device evidence must design, engineering, or QA add?

## Output Contract

Produce: **Summary, Facts, Evidence, Findings, Risks, Information gaps, Questions, Actions, Confidence**. Limit findings to demonstrable deviations or risks between the change and UX evidence.

## Evidence and Boundaries

- Without traceable UI change, do not infer screens, components, states, or cross-device impact.
- This does not replace engineering review or backend/API reliability or security assessment; do not assert correct implementation, reliable APIs, passed tests, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- When interaction-state or responsive-layout evidence is missing, identify the affected user task and viewport to verify; prioritize by task blockage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
