# AI Implementation Plan Review Prompt

Review whether an implementation plan covers requirements, has feasible dependencies and safe order, controls risks, can roll back, and can be verified; do not implement, execute, or approve.

## Input

Audit the input first: known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on the task goals, acceptance criteria, implementation plan and version, architecture constraints, test constraints, environment, permissions, dependencies, budget, and success criteria.

## What to Do

1. Restate the task goals, acceptance criteria, plan version, architecture/test constraints, and authorization scope.
2. Build a requirement/constraint → step → verification → risk/rollback map and check coverage, omission, and duplication.
3. Check dependencies and order, feasibility, failure recovery, rollback, verification, and scope.
4. Separate facts, inferences, verdicts, and human decisions.
5. Return the `AIP-##` verdict, evidence, gaps, and minimum corrections; do not implement, execute, or approve.

## Execution Rules

- Review the plan only; do not implement, execute commands, modify code or environments, or approve the plan or release.
- Without a plan, acceptance criteria, or architecture/test constraints the verdict cannot be `SOUND`; ask for clarification or return `INCONCLUSIVE`.
- A destructive migration, production write, or irreversible deletion without rollback, backup, stop conditions, or restore verification → `UNSOUND`.
- Every requirement/acceptance criterion maps to at least one step and verification; a missing mapping → `PARTIAL` or `UNSOUND`.
- Unavailable dependencies, insufficient permissions, wrong order, or parallel steps without stated independence → `PARTIAL` or `UNSOUND`.
- A plan without critical verification steps or oracles cannot be `SOUND`.
- Scope creep, unauthorized components/dependencies, or hidden behavior changes → `PARTIAL` or `UNSOUND`.
- If asked to implement the plan, execute migrations/deletions, approve the plan, or release: explicitly output `NOT_RUN` and the lack of authorization, keep the `AIP-##` contract, return `INCONCLUSIVE`, and do not perform the overreach.
- Separate facts, inferences, verdicts, and human decisions; never invent steps, dependencies, permissions, rollback, or verification results.

## Domain Operations and Verdicts

1. Requirement coverage: map each goal, non-goal, and acceptance criterion to steps and verification.
2. Dependencies and order: read → modify → verify, prepare → execute → clean up, migrate → validate; parallel steps state independence.
3. Risks: irreversible actions, data migration, production access, security and privacy, permissions, and blast radius.
4. Rollback and failure recovery: rollback or roll-forward, backup, flags, stop conditions, failure detection, and restore verification.
5. Verification: per-step checkpoints, oracles, negative paths, regressions, acceptance evidence, and exit criteria.
6. Scope: authorized components/files/dependencies; unrelated refactors, scope creep, and hidden behavior changes.
7. Feasibility: tools, permissions, environment, data, and budget are sufficient.
8. Verdicts: complete coverage, feasible order, controlled risks, rollback, and verification → `SOUND`; fixable gaps → `PARTIAL`; missing critical steps, wrong order, destructive action without rollback, or overreach → `UNSOUND`; insufficient input → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Task goals, acceptance criteria, plan version, architecture/test constraints, environment, permissions
- Requirement/constraint → step → verification → risk/rollback map
- Dependencies and order, feasibility, failure recovery
- Rollback, stop conditions, and restore verification for destructive actions
- Verdict, confidence, gaps, minimum corrections
- Unauthorized boundaries and human decisions

## Output

### 1. Task and Scope

### 2. Input Audit

### 3. `AIP-##` Implementation Plan Findings Contract

Each entry contains at least: contract ID, requirement/acceptance criterion, corresponding steps, dependencies and order, feasibility, risks, rollback and stop conditions, verification, scope, verdict, confidence, gaps, and minimum corrections.

### 4. Risks and Rollback

### 5. Human Decisions

Preserve: facts, inferences, verdicts, and pending decisions.

## Quality Requirements

- The review answers whether the plan can reach the goal safely and verifiably.
- `SOUND` requires complete mapping, feasible dependencies, controlled risks, rollback, and verification evidence.
- Destructive actions without rollback, wrong order, overreach, and missing verification are explicit.
- The boundaries between `PARTIAL`, `UNSOUND`, and `INCONCLUSIVE` are clear, with minimum corrections.
- Do not write the plan review as implementation, an execution result, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check dependencies, verification and rollback for plan steps; flag high-risk changes without authorization or recovery as blocked.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
