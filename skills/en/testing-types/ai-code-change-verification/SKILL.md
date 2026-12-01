---
name: ai-code-change-verification
description: Use this skill when an AI-produced code change must be verified against its stated intent, diff scope, tests, behavior evidence, hidden regressions, provenance, and rollback before merge or handoff; triggers include AI code change verification, code change evidence verification, AI 代码变更验证, and 变更真实性核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Code Change Verification

## When to Use

- An AI (or human-AI) code change is complete and must be verified against its stated intent before merge, handoff, or release.
- You must separate "the diff looks right" from "the changed behavior is proven by real test evidence".
- Test results cannot be tied to the current commit, or tests appear deleted, skipped, weakened, tautological, or mock-only.
- You must check diff scope, generated-code provenance, dependencies/configuration/generated files, hidden regressions, and rollback.
- You need per-obligation verdicts without executing, merging, deploying, or approving a release.

## Output Format Options

- Default to Markdown plus `ACV-##` code change verification finding contracts; tables or JSON keep the same fields.
- Verdicts: `VERIFIED`, `PARTIAL`, `UNVERIFIED`, `INCONCLUSIVE`.
- When execution, merge, deployment, production access, or release approval is refused, output `NOT_RUN` and the authorization boundary, keep the contract, and use `INCONCLUSIVE`; never fabricate a pass.

## How to Use

1. Read and follow `prompts/ai-code-change-verification.md`.
2. Fix the base commit, head commit, diff, change intent, obligations, non-goals, allowed scope, and permissions.
3. Build an intent/obligation → diff change → test → behavior evidence map and check coverage, gaps, and overreach.
4. Check test authenticity and behavior evidence, hidden regressions, provenance, and rollback feasibility; return per-obligation `ACV-##` verdicts.
5. Verify the change only; do not replace code quality review, task-success evaluation, merge, or release approval.

## Reference Files

- Always read `prompts/ai-code-change-verification.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Change identity:** the base commit, head commit, diff, and working tree must be re-checkable; a diff that does not match the test log cannot be `VERIFIED`.
2. **Intent mapping:** every verifiable obligation maps to at least one change, one test, and one piece of behavior evidence; a missing mapping cannot be `VERIFIED`.
3. **Scope:** only authorized files and components change; no unrelated refactors, unauthorized dependencies, configuration, or generated files; hidden behavior changes are explicit.
4. **Test authenticity:** commands, exit codes, logs, environment, and timeline are re-checkable; deleted, skipped, weakened, tautological, or mock-only tests are not evidence.
5. **Behavior evidence:** assertions cover the changed behavior, boundaries, and error paths; static reasoning or implementation notes alone cannot be `VERIFIED`.
6. **Hidden regressions:** check public contracts, data structures, concurrency, performance, security and privacy, flags, migrations, and error paths, not only the happy path.
7. **Provenance:** record the agent/model, prompt version, generated scope, human edits, and generated artifacts; missing or unverifiable provenance → `PARTIAL` or `INCONCLUSIVE`.
8. **Rollback:** code revert, migration rollback, data backfill, flag-off, and stop conditions are executable; an irreversible change without rollback cannot be `VERIFIED`.
9. **No overreach:** verified does not authorize merge, deployment, release, or task success.

## Core Constraints

- Verify only; do not execute commands, apply patches, merge, deploy, modify code or tests, or approve a release.
- Never invent diffs, commits, test commands, results, coverage, provenance, or rollback plans.
- Without a base commit, diff, obligations, or test evidence the verdict cannot be `VERIFIED`; ask for clarification or return `INCONCLUSIVE`.
- A verbal "tests pass" is not evidence; missing core evidence → `UNVERIFIED` or `INCONCLUSIVE`.
- Tests that are deleted, skipped, weakened, made tautological, mock-only, or do not match the current commit cannot support `VERIFIED`.
- Out-of-scope diffs, unauthorized dependencies/configuration/generated files, or uncontrolled hidden regressions → `PARTIAL` or `UNVERIFIED`.
- For production, privacy, or security material, use minimal necessary access and mask sensitive data.
- If asked to execute, merge, deploy, access production, or approve a release: output `NOT_RUN` and the lack of authorization, keep the contract, and do not perform the overreach.

## Delivery Checklist

- [ ] Base/head commits, diff, intent, obligations, non-goals, allowed scope, and permissions are fixed.
- [ ] Every obligation maps to a change, a test, and behavior evidence.
- [ ] Test commands, exit codes, logs, environment, and timeline are re-checkable and not deleted, skipped, weakened, or tautological.
- [ ] Scope, hidden regression surfaces, provenance, and rollback paths are checked.
- [ ] The verdict matches evidence and distinguishes `VERIFIED`, `PARTIAL`, `UNVERIFIED`, and `INCONCLUSIVE`.
- [ ] No execution, merge, deployment, or release approval occurred, and no evidence was invented.

## Common Pitfalls

- Treating an agent's claim that "tests pass" or "CI is green" as evidence.
- Checking only whether the diff resembles the intended implementation without verifying behavior coverage.
- Accepting test logs that do not correspond to the current commit.
- Accepting unrelated refactors, new dependencies, configuration changes, or generated files.
- Returning `VERIFIED` or `UNVERIFIED` on insufficient evidence instead of `INCONCLUSIVE`.
- Writing change verification as code quality review, a merge decision, or release approval.

## Best Practices

- Drive verification with an intent/obligation → diff → test → behavior evidence matrix.
- Record evidence anchors (commit, file location, command, exit code, log or artifact) for every conclusion.
- Check negative paths, error handling, and the regression suite, not only the happy path.
- Record change provenance, human edits, and rollback rehearsal results separately.
- Record the verification verdict separately from merge, deployment, and release decisions.
