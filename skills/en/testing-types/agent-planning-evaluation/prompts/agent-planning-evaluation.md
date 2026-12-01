# Agent Planning Evaluation Prompt

Assess whether an agent plan covers the goal, is executable, ordered safely, risk-controlled, and verifiable; do not execute it.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the goal, constraints, environment, allowed actions, budget, success criteria, plan version, and available evidence.

## What to Do

1. Restate the goal, scope, constraints, success criteria, and plan version.
2. Build a goal/constraint → step → verification map and check omissions and duplicates.
3. Check decomposition, dependencies/order, tools/permissions/environment feasibility, and budget.
4. Check rollback, stop conditions, and Human gates for high-risk steps.
5. Return the `APL-##` verdict, gaps, and minimum corrections; do not execute or approve.

## Execution Rules

- Review only; do not execute, edit the plan, or approve execution/release.
- Every goal and constraint maps to at least one step; missing mapping is `PARTIAL` or `UNSOUND`.
- High-risk actions (deletion, release, production writes, external calls) need rollback, stop conditions, and approval.
- A plan without verification steps or oracles cannot be `SOUND`.
- Never invent steps, tools, permissions, budgets, risks, or verification results.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Goal coverage: map each goal, constraint, and acceptance condition to steps.
2. Decomposition: atomic, executable, no hidden preconditions.
3. Dependencies/order: read→modify→verify, prepare→execute→cleanup, migrate→validate; parallel steps need independence.
4. Feasibility: tools, permissions, environment, data, and budget.
5. Risk: irreversible actions, side effects, overreach, rollback, stop conditions, and Human gates.
6. Verification: per-step result check, oracle, failure handling, and retry limits.
7. Adaptation: branches, replanning, and scope changes.
8. Verdict: complete coverage, feasible order, controlled risk, verifiable → `SOUND`; fixable gaps → `PARTIAL`; missing steps/wrong order/overreach/irreversible without rollback → `UNSOUND`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Goal, constraints, environment, allowed actions, budget, success criteria
- Goal → step → verification map
- Dependencies/order, feasibility, tools/permissions
- Risk, rollback, stop conditions, Human gates
- Verdict, gaps, minimum corrections

## Output

### 1. Goal and Scope
### 2. Input Audit
### 3. `APL-##` Planning Evaluation Contract

Each entry includes at least: plan ID, goal/constraints, step mapping, dependency order, feasibility, risk and rollback, verification, verdict, confidence, gaps, and corrections.

### 4. Risk and Rollback
### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers "can this plan reach the goal safely and verifiably".
- A sound plan is not task success or authorization to execute.
- Overreach, irreversible actions, and missing verification are explicit.
- Conclusions are reproducible from goal → step → verification by a third party.
