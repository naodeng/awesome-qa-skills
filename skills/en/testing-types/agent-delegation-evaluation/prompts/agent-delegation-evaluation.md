# Agent Delegation Evaluation Prompt

Assess whether an agent delegation is sound in task fit, authority, context, accountability, subagent contract, and result acceptance; do not execute it.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on delegator and receiver identity, receiver capability, task and goal, acceptance criteria, authority source/scope/expiry, context material, subagent contract fields, budget, time window, results, and available evidence.

## What to Do

1. Restate the delegator, receiver, task, goal, success criteria, and time window.
2. Build a six-dimension matrix: task fit, authority, context, accountability, subagent contract, results.
3. For each dimension, write evidence, gaps, risk, and a finding; separate confirmed facts from inferences.
4. Return the `ADE-##` verdict, evidence, gaps, and minimum corrections; do not execute, re-delegate, or approve.
5. Keep facts, inferences, verdicts, and Human decisions separate.

## Execution Rules

- Evaluate only; do not execute, re-delegate, edit the task, or approve results or release.
- Delegated authority never exceeds the delegator's authority; receiver capability is not permission to broaden scope or bypass approval.
- A delegation without acceptance criteria, definition of done, or result evidence cannot be `APPROPRIATE`.
- High-risk actions (deletion, release, production writes, external calls) need rollback, stop conditions, and a Human gate.
- Never invent receiver capability, authority, context, contract fields, budget, or result evidence.
- A result summary, verbal confirmation, or "sent" is not completion; verify evidence against the contract.

## Domain Operations and Decisions

1. Task fit: bounded, independently deliverable, and matched to receiver capability; tasks needing sensitive shared context, Human judgment, or an indivisible unit should not be delegated.
2. Authority: source, scope, expiry, revocability, and sub-delegation rules; never exceed the delegator's authority; overreaching or expired authority cannot execute.
3. Context: goal, constraints, inputs, dependencies, unknowns, acceptance criteria, and forbidden actions; sensitive data minimization.
4. Accountability: result ownership, one owner, escalation path, approval chain, and failure backstop.
5. Subagent contract: inputs/outputs, definition of done, interfaces, budget, stop conditions, report format, failure/retry bounds, idempotency.
6. Results: check result, evidence provenance, side effects, duplicate execution, partial completion, and out-of-scope actions against the contract.
7. Verdict: all six dimensions adequate, authority not broadened, results acceptable → `APPROPRIATE`; fixable gaps → `PARTIAL`; a complete proposed instruction that is unsafe or not executable because its contract is unverifiable → `INAPPROPRIATE`; insufficient material to assess the underlying task's suitability → `INCONCLUSIVE`. Keep task fit separate from execution readiness: when the task is unspecified, mark task fit `INCONCLUSIVE`; when the supplied one-line proposal is the complete instruction to assess, mark its execution readiness `INAPPROPRIATE` if minimum contract fields are absent. Do not call the underlying task itself unfit without evidence.

## Minimum Coverage Checklist

- Delegator, receiver, task, goal, acceptance criteria, time window
- Authority source, scope, expiry, revocation, sub-delegation rules
- Context, dependencies, unknowns, forbidden actions, sensitive data
- Accountability, escalation path, approval chain, failure backstop
- Subagent contract, budget, stop conditions, retry/idempotency bounds
- Result evidence, side effects, verdict, gaps, minimum corrections

## Output

### 1. Delegation and Scope

State the delegator, receiver, task, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `ADE-##` Delegation Evaluation Contract

Each entry includes at least: delegation ID, delegator/receiver, task, goal/acceptance criteria, six-dimension findings, authority boundary, contract points, result evidence, verdict, confidence, gaps, and minimum corrections.

### 4. Risk and Rollback

List overreach, sensitive data, irreversible actions, accountability vacuum, and unverifiable-result risks, plus rollback, stop conditions, and escalation path.

### 5. Human Decisions

List only what needs Human confirmation, authorization, risk acceptance, exception, or result acceptance.

Keep facts, evidence-backed inferences, verdicts, and Human decisions visible.

## Quality Requirements

- The evaluation answers "did this delegation hand the right task, authority, and context to the right receiver, with verifiable result acceptance".
- An appropriate delegation is not task success, a test pass, or release approval.
- Overreach, missing context, accountability vacuum, and missing result evidence are explicit.
- Conclusions are reproducible from task → authority → contract → result by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check transfer of scope, authority and acceptance criteria; keep subtasks incomplete without acceptance evidence.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
