# AI E2E Test Generation Prompt

Generate end-to-end test case candidates from a user journey and return a reviewable generation contract; do not run a browser or change the repository.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the journey goal, environment and entry point, accounts and seed data, allowed actions, acceptance criteria, target framework, and existing engineering conventions.

## What to Do

1. Restate the journey, environment, preconditions, data constraints, and acceptance criteria.
2. Decompose the journey into user-visible steps and mark the observable result and failure branch of each.
3. Give a selector strategy, wait condition, isolation, and cleanup per step.
4. Write assertions for user-visible results, state changes, and verifiable side effects.
5. Return the `AEG-##` generation contract with verdict, gaps, and minimum corrections; do not execute, commit, or change gates.

## Execution Rules

- Generate and statically review only; do not run a browser, edit code, or change CI or release gates.
- Every candidate must run independently: own data, own session, its own cleanup.
- Selectors must stay maintainable; nth-child, hashed classes, and absolute XPath are downgraded.
- Waits must be observable conditions; a fixed sleep is only a flagged temporary workaround.
- Assertions must target user-visible results or verifiable side effects; a weak assertion is never `ACCEPTED`.
- A missing evidence plan (trace, screenshot, log, network record) blocks `ACCEPTED`.
- Never invent accounts, data, endpoints, selectors, or engineering conventions.

## Domain Operations and Decisions

1. Journey closure: start, action, observable end, failure branch.
2. Preconditions: account permissions, seed data, feature flags, timezone, locale.
3. Selectors: role or accessible name and test id first, with a stability rating.
4. Waits: interactable, response, URL change, network idle; no implicit sleep.
5. Isolation and cleanup: per-case data, per-case session, teardown.
6. Assertions: result, state, side effects, error copy; minimal effective oracle.
7. Evidence: trace, screenshot, log, network record, reproduction command.
8. Verdict: all satisfied → `ACCEPTED`; fixable gaps → `PARTIAL`; brittle, fake-green, or non-reproducible → `REJECTED`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Journey goal, environment, entry point, acceptance criteria
- Preconditions, data, account permissions
- Step → selector → wait → assertion map
- Isolation, cleanup, stability
- Evidence plan, verdict, gaps, minimum corrections

## Output

### 1. Journey and Scope

### 2. Input Audit

### 3. `AEG-##` E2E Test Findings Contract

Each entry includes at least: case ID, journey goal, preconditions, steps, selectors, waits, assertions, isolation and cleanup, evidence plan, verdict, confidence, gaps, and minimum corrections.

### 4. Selectors, Waits, and Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The output answers "can this generated case represent the journey stably and verifiably".
- Generation success is not execution success or merge approval.
- Brittle selectors, fixed waits, weak assertions, and shared state are explicit.
- Conclusions are reproducible from journey → step → assertion → evidence by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Connect preconditions and assertions from journey start to business outcome; flag unverified external steps as end-to-end coverage gaps.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
