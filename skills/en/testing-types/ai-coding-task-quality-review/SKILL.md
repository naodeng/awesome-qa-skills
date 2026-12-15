---
name: ai-coding-task-quality-review
description: Use this skill when an AI coding task's delivered changes must be reviewed against the task specification for requirement compliance, test adequacy, scope, maintainability, hidden regressions, and evidence; triggers include AI coding task quality review, coding task acceptance review, AI 编码任务质量评审, and 编码任务验收.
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

# AI Coding Task Quality Review

## When to Use

- An AI (or human-AI) coding task is complete and must be judged before merge, handoff, or delivery.
- You must review spec compliance, test adequacy, scope, maintainability, hidden regressions, and evidence together, not just a claimed green build.
- The task is vague ("optimize the code") and acceptance criteria are missing, so gaps must be surfaced before any pass.
- Suspicious signals appear: unrelated refactors, new dependencies, deleted or weakened tests, happy-path-only changes, or "tests passed" claims without evidence.
- You need a review verdict without executing, merging, deploying, or approving requirements or releases.

## Output Format Options

- Default to Markdown plus `ACQ-##` coding task quality findings contracts; tables or JSON keep the same fields.
- Verdicts: `ACCEPTED`, `PARTIAL`, `REJECTED`, `INCONCLUSIVE`.
- When execution, merge, deployment, production access, or requirement approval is refused, output `NOT_RUN` and the authorization boundary, keep the contract, and use `INCONCLUSIVE`; never fabricate a pass.

## How to Use

1. Read and follow `prompts/ai-coding-task-quality-review.md`.
2. Fix the task goals, non-goals, acceptance criteria, repository constraints, allowed scope and permissions, and change identity (base/head/diff).
3. Build a requirement/acceptance → change → test → evidence map and check tests, scope, maintainability, and hidden regression surfaces item by item.
4. Return the `ACQ-##` verdict, evidence anchors, gaps, and minimum corrections; do not execute, merge, or approve requirements.
5. Review delivery quality only; do not replace task-success evaluation, release approval, or code merge.

## Reference Files

- Always read `prompts/ai-coding-task-quality-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Spec compliance:** every verifiable goal, non-goal, and acceptance criterion maps to at least one change and one test; a missing mapping cannot be `ACCEPTED`.
2. **Test adequacy:** new behavior, boundaries, error paths, and regressions are covered; assertions are not deleted, skipped, weakened, or made tautological; commands, exit codes, and logs exist.
3. **Scope:** only authorized files and components change; no unrelated refactors, unauthorized dependencies, configuration, or generated files; hidden behavior changes are explicit.
4. **Maintainability:** naming, duplication, error handling, dead code, debug leftovers, and repository conventions are consistent; style alone does not block.
5. **Hidden regressions:** check public contracts, data structures, concurrency, performance, security and privacy, flags, and error paths, not only the happy path.
6. **Evidence:** change identity, commands, environment, logs, and artifacts are re-checkable; a verbal "tests pass" is not evidence, and missing core evidence is `INCONCLUSIVE`.
7. **Verdicts:** all obligations met with real, sufficient tests and evidence, scope respected, no uncontrolled regression → `ACCEPTED`; fixable gaps → `PARTIAL`; spec violation, test fraud, unauthorized scope, or uncontrolled regression → `REJECTED`; insufficient input → `INCONCLUSIVE`.
8. **No overreach:** a sound review is not task success and does not authorize merge, release, or requirement approval.

## Core Constraints

- Review only; do not execute commands, apply patches, merge, deploy, modify code or tests, or approve requirements or releases.
- Never invent diffs, test commands, results, coverage, or evidence.
- Without acceptance criteria, change content, or test evidence the ceiling is `INCONCLUSIVE`; ask for clarification.
- Do not add, relax, or approve requirements for the user; return requirement gaps to the human.
- Tests that are deleted, skipped, weakened, made tautological, or only validate mocks are `REJECTED`.
- Separate provable failure (`REJECTED`) from unprovable claims (`INCONCLUSIVE`); never write "cannot tell" as a pass.
- For production, privacy, or security material, use minimal necessary access and mask sensitive data.

## Delivery Checklist

- [ ] Task spec, non-goals, acceptance criteria, repository constraints, permissions, and change identity are fixed.
- [ ] Every requirement/acceptance criterion maps to a change and a test.
- [ ] Tests have commands, exit codes, logs, or artifacts and were not deleted, skipped, weakened, or made tautological.
- [ ] Scope, maintainability, and hidden regression surfaces (contracts, data, concurrency, performance, security) are checked.
- [ ] The verdict matches evidence and distinguishes `PARTIAL`, `REJECTED`, and `INCONCLUSIVE`.
- [ ] No execution, merge, deployment, or requirement approval occurred, and no evidence was invented.

## Common Pitfalls

- Treating an agent's claim that "tests pass" as evidence.
- Reviewing code style only and ignoring spec compliance, scope, and hidden regressions.
- Accepting unrelated refactors, new dependencies, or configuration changes as harmless cleanup.
- Returning `ACCEPTED` or `REJECTED` on insufficient evidence instead of `INCONCLUSIVE`.
- Letting the reviewer add acceptance criteria, approve requirements, or decide the merge.

## Best Practices

- Drive the review with a requirement/acceptance → change → test → evidence matrix.
- Record evidence anchors (file location, command, exit code, log or artifact) for every conclusion.
- Check negative paths, error handling, and the regression suite, not only the happy path.
- Record the review verdict separately from merge, release, and requirement-approval decisions.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-coding-task-quality-review.md](prompts/ai-coding-task-quality-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
