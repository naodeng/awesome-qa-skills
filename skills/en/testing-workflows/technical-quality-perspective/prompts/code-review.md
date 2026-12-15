# Technical quality perspective: code review

## Required inputs and gate

`stage: code-review`; both code identity (PR, commit, branch, release version, or equivalent) and reviewable changes (diff, changed files, or code). Relevant requirements, architecture, API/data contracts, tests, security/performance/observability evidence are supporting inputs.

If either code identity or reviewable changes is absent, return **Blocked code review**. State the missing identity and/or material, request it, and do not produce code findings, merge readiness, correctness, or test-pass conclusions.

## Technical assessment

For reviewable code only, trace findings to the identified change. Assess relevant architecture boundaries, API and data validation, compatibility, authorization/security, errors and resilience, performance-sensitive paths, logs/metrics/traces, and maintainability. Distinguish static observations from verified runtime behavior; missing evidence yields qualified risk only.

## Boundary and output

Never invent code behavior, vulnerabilities, execution results, or product acceptance. Otherwise output **Summary, Facts, Evidence, Technical findings, Impact and severity, Missing information, Questions, Actions and next steps, Confidence**.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Tie performance, maintainability or reliability concerns to specific technical constraints; identify verification when evidence is missing and distinguish preferences from defects.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
