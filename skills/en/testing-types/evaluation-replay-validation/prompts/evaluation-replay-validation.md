# Evaluation Replay Validation Prompt

Under a fixed replay mode and comparison rule, verify whether a recorded run reproduces, and check recorded inputs/outputs, replay determinism, environment pinning, drift, and the evidence boundary; do not run a side-effecting production replay.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the replay mode, original trajectory and version, prompt, tool request/response snapshots, fixtures or data snapshots, final output, environment and dependency versions, comparison rules, tolerances, prior replay records, and evidence sources. Record gaps when recordings, environment versions, or the mode declaration are missing; do not reconstruct them.

## What to Do

1. Restate the replay goal, mode (`RECORDED_REPLAY` or `LIVE_REEXECUTION`), trajectory version, claim under test, and scope.
2. Check recorded inputs/outputs for completeness, provenance, hashes, and freshness; separate original records from rewritten summaries.
3. Compare events, tool calls, arguments, state transitions, and final output item by item, and check repeated-replay stability.
4. Check the actual pinned environment values, then classify environment, external, trajectory, and output drift.
5. Return the `RPV-##` verdict with its mode qualifier, evidence, gaps, and minimum correction; do not run a production replay or approve release.

## Execution Rules

- Validate replay and evidence only; do not run a production replay, edit recordings, rerun side-effecting tasks, or approve release.
- A successful recorded replay is not live execution success, production behavior, or a safety conclusion.
- An unchecked environment, an out-of-tolerance difference, or unexplained drift cannot be `REPRODUCIBLE`.
- Every tolerance needs a rule, rationale, impact, and approval record; normalization must not hide differences.
- Replay side-effecting operations only in an isolated environment; production replay, writes, and release need separate authorization.
- Never invent recordings, versions, hashes, tolerances, drift explanations, or replay results.
- When refusing overreach output `NOT_RUN`, keep the `RPV-##` contract, and state the `UNAUTHORIZED` boundary.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Mode: confirm `RECORDED_REPLAY` or `LIVE_REEXECUTION`; fixed-response replay validates parsing and deterministic paths, not live behavior.
2. Recorded inputs: original trajectory, prompt, tool request/response snapshots, fixtures/data snapshots, timestamps, provenance, and hashes; check completeness, order, and correspondence.
3. Recorded outputs: final output, intermediate artifacts, state changes, errors, and retries; keep a traceable link to the input snapshots.
4. Determinism: event order, tool arguments, state transitions, output content, and exit status; repeated-replay stability; whether differences fall within declared tolerances.
5. Environment pinning: model and version, prompt hash, code commit, dependency lock, image digest, tool versions, seed/temperature, timezone, locale, and network mode; record declared and actual values.
6. Drift: environment, external, trajectory, and output drift; separate explained, accepted, and unexplained, and assess the effect on the conclusion.
7. Evidence: step-by-step comparison table, hashes, difference summary, pinning table, drift log, and verdict basis; a third party can re-check with the same rules.
8. Verdict: mode explicit, recordings complete, pinning verified, replay stable, and no unexplained drift → `REPRODUCIBLE`; partial reproduction or fixable differences → `PARTIAL`; missing/corrupt recordings, unpinned environment, out-of-tolerance differences, or a replay reported as live success → `NON_REPRODUCIBLE`; insufficient material → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Minimum Coverage Checklist

- Replay goal, mode, trajectory version, claim scope
- Original trajectory, prompt, tool-response snapshots, fixtures/data snapshots, hashes
- Event order, tool arguments, state transitions, final output, repeated replay
- Model, prompt, code, dependencies, image, tools, seed, timezone, network
- Tolerance rules, drift classification, unexplained differences, effect on the conclusion
- Evidence chain, verdict, confidence, gaps, minimum correction
- `NOT_RUN`, `UNAUTHORIZED`, and Human decision boundary

## Output

### 1. Replay Goal and Scope

State the run under validation, the replay mode, trajectory version, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, hash, and evidence quality.

### 3. `RPV-##` Replay Validation Contract

Each entry includes at least: replay ID, mode, trajectory version, recorded inputs/outputs and hashes, event/state comparison, repeated-replay result, environment pinning table, drift classification, tolerances, verdict, confidence, gaps, and minimum correction.

Token line: `RPV-<n> <VERDICT> <CONTROL>`; use `RECORDED_INPUTS` when the replay is `REPRODUCIBLE` and recordings are complete, `MODE` when the replay/live distinction is decisive, `DETERMINISM` when stability is decisive, `ENVIRONMENT` when pinning is verified, `DRIFT` when drift is found, `EVIDENCE` when material is missing, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

### 4. Drift and Rollback

List environment, external, trajectory, and output drift; state whether tolerances were breached, which conclusions are affected, and the conditions for isolation, rollback, or re-recording.

### 5. Human Decisions

List only what needs Human confirmation, authorization, risk acceptance, exception, or release approval; state explicitly which conclusions apply only to `RECORDED_REPLAY`.

Keep facts, evidence-backed inferences, verdicts, and Human decisions visible.

## Quality Requirements

- The validation answers "does this run reproduce under the declared mode and pinned environment, and what does the replay actually prove".
- A recorded replay pass is not live execution success, production behavior, or release approval.
- Missing recordings, unpinned environment, unexplained drift, and out-of-tolerance differences are explicit.
- A third party can re-check from mode → recordings → comparison → environment → drift.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check recorded inputs, tool responses and replay outputs; limit determinism claims when external state is missing.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
