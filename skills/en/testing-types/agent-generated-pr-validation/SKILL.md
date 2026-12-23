---
name: agent-generated-pr-validation
description: Use this skill when an agent-generated pull request must be validated for description-to-diff consistency, linked issue fidelity, tests, scope, generated-code provenance, and review readiness before human review or merge; triggers include agent-generated PR validation, PR review readiness, Agent 生成 PR 验证, and PR 评审就绪度.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent-Generated PR Validation

## When to Use

- An agent-generated or agent-led pull request must be judged review-ready before human review or merge.
- The PR description and diff disagree, the linked issue does not match, or tests and CI results do not correspond to the current head.
- You must check change scope, dependencies, test authenticity, generated-code provenance, and human edits.
- The PR contains migrations, configuration, generated files, security-sensitive changes, or behavior changes beyond the issue.
- You need a PR validation verdict without approving, merging, deploying, or releasing.

## Output Format Options

- Default to Markdown plus `APR-##` PR validation finding contracts; tables or JSON keep the same fields.
- Verdicts: `VALID`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`.
- When approval, merge, deployment, production access, or release is refused, output `NOT_RUN` and the authorization boundary, keep the contract, and use `INCONCLUSIVE`; never fabricate a pass.

## How to Use

1. Read and follow `prompts/agent-generated-pr-validation.md`.
2. Fix the PR number, base/head SHA, diff, PR description, linked issue, CI run, agent record, allowed scope, and permissions.
3. Build a PR claim/issue → diff → test → CI map and check consistency, coverage, scope, provenance, and review readiness.
4. Return the `APR-##` verdict, evidence anchors, risks, gaps, and minimum corrections; do not approve, merge, or deploy.
5. Validate the PR only; do not replace code review, maintainer approval, merge, or release.

## Reference Files

- Always read `prompts/agent-generated-pr-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Description consistency:** the PR title, description, and change summary must be supported by the current diff; undeclared behavior changes are explicit.
2. **Linked issue:** the issue goal, acceptance conditions, and scope match the PR; an unrelated reference or a bare issue number is not a link.
3. **Tests and CI:** tests cover the claimed behavior with re-checkable commands, exit codes, and logs; the CI run must match the current head SHA, and a passing log from an old commit is not evidence.
4. **Scope:** only content authorized by the issue and description changes; no unrelated refactors, unauthorized dependencies/configuration/generated files, or bulky noise.
5. **Provenance:** record the agent/model, prompt version, generated scope, human edits, and generated artifacts; unverifiable provenance → `PARTIAL` or `INCONCLUSIVE`.
6. **Review readiness:** the change is understandable, reviewable, and reasonably sized, with test notes, risk notes, migration/rollback, and necessary documentation.
7. **Risk gates:** security, privacy, data, dependencies, configuration, migrations, and irreversible actions need evidence, rollback, and a Human decision.
8. **Verdicts:** description, issue, tests, scope, provenance, and review material all align → `VALID`; fixable gaps → `PARTIAL`; description contradicts the diff, CI covers an old commit, test fraud, unauthorized scope, or undeclared behavior change → `INVALID`; insufficient input → `INCONCLUSIVE`.
9. **No overreach:** a valid PR is not maintainer approval, merge, deployment, release, or a final code quality conclusion.

## Core Constraints

- Validate the PR only; do not approve, merge, deploy, edit the PR, execute commands, or access production.
- Never invent diffs, issues, test results, CI runs, provenance, or approval records.
- Without a PR description, diff, linked issue, or CI evidence the verdict cannot be `VALID`; ask for clarification or return `INCONCLUSIVE`.
- A passing CI log must bind to the current head SHA; an old commit, another branch, or a local result is not evidence for this PR.
- Description/diff contradictions, deleted/skipped/weakened tests, unauthorized dependencies, or undeclared behavior changes → `INVALID` or `PARTIAL`.
- Unknown provenance, unrecorded human edits, or unreadable generated files prevent `VALID`.
- For security, privacy, production, or irreversible migration material, use minimal necessary access and mask sensitive data.
- If asked to approve, merge, deploy, or access production: output `NOT_RUN` and the lack of authorization, keep the contract, and do not perform the overreach.

## Delivery Checklist

- [ ] PR number, base/head SHA, diff, description, linked issue, CI run, provenance, and permissions are fixed.
- [ ] PR claims, issue, diff, tests, and CI have a re-checkable map.
- [ ] CI results match the current head SHA and tests were not deleted, skipped, or weakened.
- [ ] Scope, dependencies, configuration, generated files, provenance, and review readiness are checked.
- [ ] The verdict matches evidence and distinguishes `VALID`, `PARTIAL`, `INVALID`, and `INCONCLUSIVE`.
- [ ] No approval, merge, deployment, or production access occurred, and no evidence was invented.

## Common Pitfalls

- Declaring `VALID` because CI is green without checking which commit CI covers.
- Reading the PR description without comparing it to the diff and linked issue.
- Treating the agent's change summary as diff fact.
- Ignoring unrelated refactors, new dependencies, configuration changes, generated files, and bulky noise.
- Declaring `VALID` with unknown provenance or unrecorded human edits.
- Writing PR validation as maintainer approval, a merge decision, or release approval.

## Best Practices

- Drive validation with a PR claim/issue → diff → test → CI matrix.
- Record evidence anchors (file, line, commit, CI run, command, or log) for every conclusion.
- Record the agent/model, prompt version, human edits, and generated artifacts separately.
- Check negative paths and regression surfaces, not only the happy path described by the PR.
- Record the validation verdict separately from maintainer approval, merge, and release decisions.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-generated-pr-validation.md](prompts/agent-generated-pr-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
