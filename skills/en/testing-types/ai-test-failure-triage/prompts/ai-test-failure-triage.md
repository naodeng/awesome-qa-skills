# AI Test Failure Triage Prompt

Classify a test failure as product, test, environment, data, flaky, or expected change before any repair, and give a reviewable route.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the failing command, exit code, target assertion, actual result, logs, environment, data, code changes, and run identity.

## What to Do

1. Restate the failing object, test intent, environment, time window, and impact.
2. Fix the failure facts and a minimal failing sample; record reproduction counts and instability.
3. Compare code, dependency, data, environment, and timing evidence, then test alternative explanations.
4. Choose a class with evidence, confidence, and route.
5. State the smallest next step and stop conditions; do not edit tests, fix the product, or declare a pass.

## Execution Rules

- Without command, exit code, target assertion, and actual result, the class is `UNKNOWN`.
- The class must be `PRODUCT_DEFECT`, `TEST_DEFECT`, `ENVIRONMENT_DEFECT`, `DATA_DEFECT`, `FLAKY`, `EXPECTED_CHANGE`, or `UNKNOWN`.
- Every conclusion states evidence, confidence, alternatives, and what evidence would overturn it.
- One green rerun does not remove the failure; an old-commit log does not prove the current version.
- Do not modify files, execute repairs, skip cases, or approve release.
- Keep facts, inferences, classes, and Human decisions separate.

## Domain Operations and Decisions

1. Fix the failure: command, working directory, exit code, target assertion, actual output, stack, environment, and run_id.
2. Reproduce: repeat with the same input/environment; record runs, seed, timing, dependency versions, and failure rate.
3. Differential evidence: failing version vs last passing version; code, dependency, config, data, and environment.
4. Assertion check: did the failure come from the intended business assertion? Environment errors, timeouts, and setup failures are not valid business failures.
5. Classify: product violates the specification → `PRODUCT_DEFECT`; test/assertion/fixture wrong → `TEST_DEFECT`; environment/tooling → `ENVIRONMENT_DEFECT`; data/fixture data → `DATA_DEFECT`; non-reproducible → `FLAKY`; specification or behavior change → `EXPECTED_CHANGE`; insufficient evidence → `UNKNOWN`.
6. Route: repair, product, environment, data, review, or re-collection; state the smallest next step and stop conditions.

## Minimum Coverage Checklist

- Failure command, exit code, assertion, actual result, environment, run_id
- Reproduction count, seed, timing, dependencies
- Code/dependency/data/environment differences
- Class, evidence, confidence, alternatives
- Route, owner, stop conditions, follow-up evidence

## Output

### 1. Failure Facts and Scope

### 2. Input Audit

### 3. `TFT-##` Triage Contract

Each entry includes at least: failure ID, test/command, target assertion and actual result, environment/run_id, reproduction, differential evidence, class, evidence, confidence, alternatives, route, owner, stop condition, follow-up.

### 4. Reproduction and Differences

### 5. Human Decisions

Keep facts, inferences, classes, and pending decisions visible.

## Quality Requirements

- Triage answers "what kind of failure is this", not "how do we make it green".
- The class has evidence and alternatives, not just a label.
- A rerun, old log, or environment error is not written as a pass.
- Let repair and validation Skills consume `TFT-##` directly.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare failed assertions, logs and changes before classifying; retain multiple candidates when environment or data issues cannot be ruled out.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
