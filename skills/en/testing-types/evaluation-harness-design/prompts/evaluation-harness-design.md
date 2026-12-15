# Evaluation Harness Design Prompt

Design or review an evaluation harness: task interface, environment, budget, evaluator contract, runner, isolated reset, timeout, logging, and error taxonomy; do not execute evaluations or run real tasks.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the task interface, environment and dependencies, budget (time/token/cost/concurrency), evaluator contract, runner design, isolation and reset plan, timeout policy, log fields, error taxonomy definition, harness version, and available run records.

## What to Do

1. Restate the evaluation goal, task interface, environment, budget, evaluator contract, and harness version.
2. Build a task interface → evaluator contract → runner behavior map and check omissions and inconsistencies.
3. Check isolated reset: whether each run starts from a clean initial state; whether files, processes, caches, databases, sessions, and tool state from the previous task were cleared.
4. Check timeout, logging, error taxonomy, and failure cleanup across success, failure, timeout, and interruption paths.
5. Return the `EHD-##` verdict, evidence, gaps, and minimum corrections; do not execute evaluations, run frameworks, or approve adoption.

## Execution Rules

- Design or review the harness only; do not execute evaluations, run real tasks, edit code or environments, or approve adoption/release.
- Prior task state leakage (leftover files, processes, caches, databases, credentials, sessions) blocks the run; never return `SOUND`.
- Without isolated reset, timeout, logging, or error taxonomy the ceiling is `PARTIAL`; a missing critical item or a contamination path is `UNSOUND`.
- The evaluator contract must cover input, output schema, abstention, timeout, and errors; the runner must not bypass it.
- Do not lock into a specific evaluation framework; describe contracts and behavior instead of hard-coding framework APIs.
- Never invent run records, logs, error classes, or evaluation results; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Task interface: input/output schema, invocation, idempotency, failure semantics, acceptance signal.
2. Environment: image/dependency versions, resource quotas, network and external services, permissions; environment drift is a run risk.
3. Budget: time, token, cost, concurrency, and retry limits; over-budget runs need stop conditions and records.
4. Evaluator contract: input format, output schema, decision order, abstention, error and unavailability handling.
5. Runner: execution steps, state machine, parallel/serial, retries, failure cleanup, and artifact collection.
6. Isolated reset: filesystem, processes, caches, databases, sessions, tool state, and temporary credentials are cleared and verified.
7. Timeout and logs: per-step timeout, exit, and cleanup; logs contain input references, commands, timestamps, exit codes, error class, and artifacts.
8. Error taxonomy: task/evaluator/data/environment/tool/unknown; unknown is never attributed to the system under test.
9. Verdict: complete interface contract, reliable isolated reset, complete timeout/logs/error taxonomy, no state leakage → `SOUND`; fixable gaps → `PARTIAL`; missing critical items or contamination/broken contract → `UNSOUND`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Task interface, environment, budget, evaluator contract, harness version
- Task interface → evaluator contract → runner map
- Isolated reset and state-leakage checks
- Timeout, logging, error taxonomy, failure cleanup
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `EHD-##` Harness Design Finding Contract

Each entry includes at least: finding ID, task interface, environment and budget, evaluator contract, runner steps, isolated reset, timeout/logs, error taxonomy, verdict, confidence, gaps, and minimum corrections.

### 4. State Leakage and Blocking Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The design answers "can this harness produce evaluation evidence from independent, observable, reproducible runs".
- A runnable harness is not evaluation results, task success, or adoption approval.
- State leakage, missing isolation, and missing timeout/logs/error taxonomy are explicit.
- Conclusions are re-checkable by a third party from the same contract and logs.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Separate task failure, evaluator failure and timeout; define artifacts and stop conditions for each rather than treating timeout as semantic failure.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
