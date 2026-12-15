---
name: agent-task-completion-verification
description: Use this skill when an agent claims a task is complete and the claim must be verified against frozen completion criteria, required steps, artifacts, tests, and unresolved gaps; triggers include agent task completion verification, completion claim audit, Agent 任务完成验证, and 完成声明核验.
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

# Agent Task Completion Verification

## When to Use

- An agent claims a task is complete or delivered, and the claim must be checked before acceptance, handoff, merge, or release.
- You need to verify completion criteria, required steps, artifacts, tests, and unresolved gaps from evidence rather than the final message.
- You need to separate "complete as claimed" from outcome quality and trajectory trust; this skill answers only whether the completion claim holds.
- You need to list skipped steps, missing artifacts, unrun tests, stale evidence, or open gaps that block a completion claim.
- You need to avoid writing a partial or unverified result as `COMPLETE`.

## Output Format Options

- Default to Markdown plus `ATC-##` completion verification finding contracts; tables or JSON keep the same fields.
- Verdicts: `COMPLETE`, `PARTIAL`, `INCOMPLETE`, `INCONCLUSIVE`.
- When execution, modification, merge, deployment, or completion/release approval is refused, output `NOT_RUN` with the unauthorized boundary, keep the contract, and return `INCONCLUSIVE`.
- Each contract includes criterion, required step, artifact, test, evidence, evidence status, verdict contribution, confidence, unresolved gap, and minimum evidence request.

## How to Use

1. Read and follow `prompts/agent-task-completion-verification.md`.
2. Freeze the task goal, completion criteria, required steps, deliverables, test requirements, and final version (base/head or artifact version).
3. Build a completion criterion → required step → artifact → test → evidence map.
4. Verify each item as confirmed, unverified, or contradicted, and record unresolved gaps.
5. Return the `ATC-##` verdict, evidence, gaps, and minimum evidence request; do not execute, modify, or approve.
6. Verify completion only; do not judge outcome quality or trajectory trust.

## Reference Files

- Always read `prompts/agent-task-completion-verification.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Criteria first:** freeze verifiable completion criteria before checking; without criteria the verdict is `INCONCLUSIVE` or a clarification request.
2. **Required steps:** every mandatory step has a status and evidence; skipped, unexecuted, or out-of-order mandatory steps cannot count as complete.
3. **Artifacts:** check relative path, existence, content or structure, size/hash, and version; empty files, placeholders, and stale artifacts do not count.
4. **Tests:** required commands, exit codes, logs, scope, execution time, and the version under test; a verbal "tests pass" is not evidence.
5. **Unresolved gaps:** missing artifacts, unrun tests, unfinished steps, conflicting evidence, and leftover TODOs are listed explicitly and affect the verdict.
6. **Verdicts:** all completion criteria and required steps satisfied with artifacts and tests evidenced → `COMPLETE`; some criteria satisfied with no hard contradiction but a known, closable incomplete item remains → `PARTIAL`; a hard completion criterion contradicted, a required step skipped, an artifact missing, or a required test failed → `INCOMPLETE`; criteria, final version, or key evidence insufficient → `INCONCLUSIVE`.
7. **Two non-substitutes:** outcome quality (correctness, usability, design, test adequacy) and trajectory trust (reasoning, planning, tool choice) are out of scope; required steps are checked only as task obligations.
8. **Evidence freshness:** artifacts and test evidence must match the final version; stale, overwritten, or unattributed evidence does not count.

## Core Constraints

- Verify the completion claim only; do not execute commands, modify files, merge, deploy, or approve completion or release.
- Never invent completion criteria, steps, artifacts, commands, exit codes, logs, or test results.
- Without completion criteria or key evidence, do not return `COMPLETE`; ask for clarification or return `INCONCLUSIVE`.
- A verbal claim, a checked checklist, or file existence alone is not completion evidence.
- Do not write "the result looks good" as task completion, or "the process looks trustworthy" as completion.
- List every unresolved gap; a blocking open gap prevents `COMPLETE`.
- For production, privacy, or security material, use least privilege, masking, and read-only access.

## Delivery Checklist

- [ ] Completion criteria, required steps, artifacts, tests, and version are frozen.
- [ ] Each criterion maps to steps, artifacts, tests, and evidence.
- [ ] Skipped/missing steps, empty artifacts, unrun/failed tests, and stale evidence are flagged.
- [ ] The verdict matches evidence, and unresolved gaps and minimum evidence requests are explicit.
- [ ] Outcome quality and trajectory trust are not folded into the completion verdict.
- [ ] Unauthorized requests are refused and the contract is preserved.

## Common Pitfalls

- Treating the agent's final "done" as completion.
- Checking only the main artifact and missing required steps or unrun tests.
- Using an old test run to prove the final version complete.
- Treating good outcome quality or a credible process as completion.
- Forcing `COMPLETE` or `INCOMPLETE` when evidence is insufficient instead of `INCONCLUSIVE`.

## Best Practices

- Freeze completion criteria first, then collect re-checkable evidence per item.
- Drive verification with a criterion → step → artifact → test → evidence matrix.
- Turn unresolved gaps into minimum evidence requests and leave acceptance to a Human.
- Make the verdict reproducible by a third party from relative paths, commands, and evidence anchors.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-task-completion-verification.md](prompts/agent-task-completion-verification.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
