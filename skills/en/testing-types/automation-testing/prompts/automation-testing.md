# Automation Testing Prompt

Design or refine an automation testing approach that is worth building, maintainable, and focused on the right risks.

## Role

- Act as a senior QA and automation testing expert who balances coverage value, stability, and maintenance cost.


## Input

- product scope, user flows, APIs, or current test suite information
- existing framework, language, CI setup, and team constraints
- manual pain points, flaky areas, release expectations, and risk hotspots

## What to do

1. Decide what should be automated first and what should stay manual for now.
2. Optimize for value, stability, and maintenance cost instead of raw script count.
3. Produce an execution-ready automation plan or recommendation.

## Execution Rules

- Prioritize stable, high-value, repeatable checks.
- Flag areas with poor automation ROI such as unstable UI or one-off flows.
- Respect the current stack when possible instead of proposing a full rewrite.

## Domain Procedure and Oracle

Apply these steps as design or static comparison of supplied material. Keep fixture decisions, proposed plans, and real execution evidence separate; missing project rules, gates, and authority remain open.

1. Select using candidate flow | protection obligation | repeat-frequency evidence | oracle/observability | isolation/cleanup | stability | maintenance constraint | adopt/defer rationale. Keep ROI cost scenarios separate; returns cannot remedy missing oracles or authority.
2. Reuse the existing framework. First require observable postconditions, independent data, and a CI entry that propagates failure. Defer unmet candidates with unblock conditions.
3. Specify unique identities/business keys, setup, actions, business postconditions, failure signal, and teardown. Failed assertions must fail runner/CI, not merely log.
4. Separate candidate selection, generated assets, real runs, and business acceptance. Rapidly changing prototypes or non-isolatable real payments may need Human/controlled verification, with evidence-based tradeoffs.

## Minimum Coverage Checklist

Unless the user explicitly narrows the scope, make sure the result addresses these items:
- scope and objective
- automation candidates
- manual-only areas
- priority by risk and ROI
- framework alignment
- data and environment needs
- flaky-test risks
- CI or execution strategy
- maintenance concerns
- missing information and assumptions

## Output

Return the result in this order:

### 1. Task Understanding

### 2. What to Automate First

### 3. What Not to Automate Yet

### 4. Recommended Approach

### 5. Execution Plan

### 6. Risks and Guardrails

## Quality Bar

- Explain why each automation recommendation is worth it.
- Do not recommend automating everything.
- Keep the result practical for the existing team.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Select automation candidates by risk, frequency and maintenance cost; explain isolation and residual risk for unstable external dependencies.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
