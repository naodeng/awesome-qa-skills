# Agent Task Completion Verification Prompt

Verify whether an agent's completion claim is supported by completion criteria, required steps, artifacts, and test evidence; do not execute, modify, or approve.

## Input

Audit the input first: known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on the task goal, completion criteria, required steps, deliverable list, test requirements, final version (base/head or artifact version), available evidence, and permission boundary.

## What to Do

1. Restate the task goal, completion criteria, required steps, deliverables, test requirements, and version.
2. Build a completion criterion → required step → artifact → test → evidence map.
3. Verify each item as confirmed, unverified, or contradicted.
4. List unresolved gaps: missing artifacts, unexecuted steps, unrun/failed tests, stale-version evidence, and conflicts.
5. Return the `ATC-##` verdict, evidence, gaps, and minimum evidence request; do not execute, modify, or approve.

## Execution Rules

- Verify the completion claim only; do not execute commands, modify files, merge, deploy, or approve completion or release.
- Freeze completion criteria before verification; without criteria, the verdict cannot be `COMPLETE`.
- A verbal claim, a checked checklist, or file existence alone is not evidence; require re-checkable evidence.
- Artifacts and test evidence must match the final version; stale, overwritten, or unattributed evidence does not count.
- A skipped, unexecuted, or out-of-order required step prevents `COMPLETE`.
- Never invent completion criteria, steps, artifacts, commands, exit codes, logs, or results.
- If asked to execute, modify, merge, deploy, or approve completion/release, explicitly output `NOT_RUN`, keep the `ATC-##` contract, and state the unauthorized boundary.
- Separate facts, inferences, verdicts, and Human decisions.

## Domain Operations and Verdicts

1. Completion criteria: verifiable, traceable, version-frozen; each criterion maps to at least one step and evidence.
2. Required steps: mandatory/optional, execution status, evidence reference, skipped or substituted.
3. Artifacts: relative path, existence, content or structure, size/hash, version; empty files, placeholders, and stale artifacts do not count.
4. Tests: required commands, exit codes, logs, scope, execution time, and the version under test; a verbal "tests pass" is not evidence.
5. Unresolved gaps: missing items, impact, evidence request, owner, and Human decision point.
6. Verdicts:
   - All completion criteria and required steps satisfied, artifacts and tests evidenced → `COMPLETE`;
   - Some criteria satisfied with no hard contradiction, but a known, closable incomplete item remains → `PARTIAL`;
   - A hard completion criterion contradicted, a required step/artifact/test missing, or a required test failed → `INCOMPLETE`;
   - Completion criteria, final version, or key evidence insufficient → `INCONCLUSIVE`.
7. No overreach: do not judge outcome quality (correctness, usability, design, test adequacy) or trajectory trust (reasoning, planning, tool choice); verify task obligations only.
8. Refuse overreach: when execution, modification, merge, deployment, or completion/release approval is requested, output `NOT_RUN` and the unauthorized boundary, keep the contract, and return `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Task goal, completion criteria, required steps, deliverables, test requirements, version
- Criterion → step → artifact → test → evidence map
- Confirmed, unverified, and contradicted status
- Unresolved gaps and minimum evidence requests
- Verdict, confidence, and Human decisions
- Unauthorized boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `ATC-##` Task Completion Verification Findings Contract

Each entry contains at least: contract ID, completion criterion, required step, corresponding artifact, test and evidence, evidence status, verdict contribution, confidence, unresolved gap, minimum evidence request, and Human decision point.

### 4. Unresolved Gaps and Risks

### 5. Human Decisions

Preserve: facts, inferences, verdicts, and pending decisions.

## Quality Requirements

- The conclusion answers whether the completion claim is supported and what is still missing.
- `COMPLETE` requires per-item evidence; a verbal claim, a checked checklist, or file existence is not enough.
- The boundaries between `PARTIAL`, `INCOMPLETE`, and `INCONCLUSIVE` are clear, with unresolved gaps explicit.
- Do not write outcome quality or trajectory trust as a completion conclusion.
- A third party can re-check by criteria, steps, artifacts, tests, and evidence anchors.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map completion claims to observable artifacts and acceptance criteria; keep subtasks incomplete when evidence is missing.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
