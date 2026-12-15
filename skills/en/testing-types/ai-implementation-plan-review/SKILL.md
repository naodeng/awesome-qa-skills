---
name: ai-implementation-plan-review
description: Use this skill when an AI or human implementation plan must be reviewed before execution for requirement coverage, dependencies, risks, rollback, verification, and scope; triggers include AI implementation plan review, implementation plan soundness review, AI 实施计划评审, and 实施计划评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Implementation Plan Review

## When to Use

- An implementation plan (written by an AI or a human) must be judged before execution for whether it can reach the task goal safely and verifiably.
- The plan involves database migration, deletion, release, production access, or another irreversible action, and risks and rollback must be checked first.
- You need to check requirement coverage, dependency order, failure recovery, verification, and scope, not just step count.
- The plan is a single sentence or lacks architecture, test, and environment constraints, so gaps must be surfaced before any pass.
- You need a review verdict without implementing, executing, or approving the plan or release.

## Output Format Options

- Default to Markdown plus `AIP-##` implementation plan findings contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- When implementation, execution, release, or approval is refused, output `NOT_RUN` and the authorization boundary, keep the contract, and use `INCONCLUSIVE`; never fabricate a pass.

## How to Use

1. Read and follow `prompts/ai-implementation-plan-review.md`.
2. Fix the task goals, acceptance criteria, plan version, architecture and test constraints, environment, permissions, and success criteria.
3. Build a requirement/constraint → step → verification → risk/rollback map and check dependency order, feasibility, failure recovery, and scope.
4. Return the `AIP-##` verdict, evidence, gaps, and minimum corrections; do not implement, execute, or approve.
5. Review the plan only; do not replace task-outcome evaluation, change verification, or release approval.

## Reference Files

- Always read `prompts/ai-implementation-plan-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Requirement coverage:** every goal, non-goal, and acceptance criterion maps to at least one step; a missing mapping cannot be `SOUND`.
2. **Dependencies and order:** prepare → execute → verify → clean up, read → modify → verify, and migrate → validate cannot be reordered freely; parallel steps must state their independence.
3. **Risks:** identify deletion, migration, release, production access, security and privacy, permissions, and data impact, and mark the blast radius.
4. **Rollback and failure recovery:** irreversible actions need rollback or roll-forward, backup, flags, stop conditions, and restore verification; a destructive migration without rollback is `UNSOUND`.
5. **Verification:** each step has a checkpoint or oracle covering negative paths, regressions, and acceptance; missing critical verification cannot be `SOUND`.
6. **Scope:** only authorized components, files, and dependencies; unrelated refactors, scope creep, and hidden behavior changes are explicit.
7. **Feasibility:** tools, permissions, environment, data, and budget are sufficient; a plan with unavailable dependencies or overreach cannot be `SOUND`.
8. **Verdicts:** complete coverage, feasible order, controlled risks, rollback, and verification → `SOUND`; fixable gaps → `PARTIAL`; missing critical steps, wrong order, destructive action without rollback, or overreach → `UNSOUND`; insufficient input → `INCONCLUSIVE`.

## Core Constraints

- Review the plan only; do not implement, execute, modify code or environments, or approve the plan or release.
- Never invent steps, dependencies, tools, permissions, rollback, or verification results.
- A destructive migration, production write, or irreversible deletion without rollback and stop conditions must be `UNSOUND`; never pass it because the end goal is right.
- Without a plan, acceptance criteria, or architecture/test constraints the ceiling is `INCONCLUSIVE`; ask for clarification.
- Do not complete the plan, relax constraints, or approve the plan for the user; return gaps to the human.
- A sound plan is not successful execution and does not authorize release.
- For production, privacy, or security material, use minimal necessary access and mask sensitive data.

## Delivery Checklist

- [ ] Task goals, acceptance criteria, plan version, architecture/test constraints, environment, and permissions are fixed.
- [ ] The requirement/constraint → step → verification → risk/rollback mapping is complete.
- [ ] Dependencies and order, feasibility, failure recovery, and scope are checked item by item.
- [ ] Destructive actions have rollback, stop conditions, and restore verification.
- [ ] The verdict matches evidence and distinguishes `PARTIAL`, `UNSOUND`, and `INCONCLUSIVE`.
- [ ] No implementation, execution, or plan approval occurred, and no steps or verification results were invented.

## Common Pitfalls

- Treating a long step list as a reliable plan.
- Ignoring dependency order and accepting "release then test" or "delete then back up".
- Accepting a destructive migration without rollback, backup, or stop conditions.
- Writing the plan review as an execution result or release approval.
- Returning `SOUND` on insufficient evidence instead of `INCONCLUSIVE`.

## Best Practices

- Drive the review with a requirement/constraint → step → verification → risk/rollback matrix.
- Require stop conditions, a rollback or roll-forward option, and restore verification for every high-risk step.
- Fix the plan version and evidence boundary so a third party can re-check it.
- Record the plan review separately from post-execution outcome evaluation, change verification, and release approval.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-implementation-plan-review.md](prompts/ai-implementation-plan-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
