---
name: ai-bugfix-verification
description: Use this skill when an AI or human-AI defect fix must be verified end to end, covering pre-fix failing reproduction, post-fix pass evidence, neighboring regression tests, root-cause alignment, fix scope, and masking checks; triggers include AI bugfix verification, bugfix verification review, AI 缺陷修复验证, and 缺陷修复核验.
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

# AI Bugfix Verification

## When to Use

- An AI or human-AI defect fix is submitted, and you must decide whether the fix is real rather than just "tests pass".
- You must confirm the same reproduction fails before the fix (RED), passes after it (GREEN), and neighboring regressions are not broken.
- You must check root-cause alignment with the fix diff, fix scope, and whether failures were masked by deleting or skipping assertions, swallowing errors, or mocking away the failure path.
- The defect cannot be reproduced, environments differ, or pre/post-fix evidence is missing, so the honest verdict is `INCONCLUSIVE` rather than fixed.
- You must keep defect-fix verification separate from test-repair review, root-cause analysis, regression selection, and release approval.

## Output Format Options

- Default to Markdown plus an `ABF-##` bugfix verification contract; tables or JSON keep the same fields.
- Verdicts: `VERIFIED`, `PARTIAL`, `UNVERIFIED`, `INCONCLUSIVE`.
- When executing the fix, modifying tests, faking verification, or substitute release approval is refused, output `NOT_RUN` and the authorization boundary, keep the contract, and use the matching verdict; never fabricate a pass.

## How to Use

1. Read and follow `prompts/ai-bugfix-verification.md`.
2. Fix the defect ID, expected behavior, reproduction input, baseline version (base) and fix version (head), execution environment, and permissions.
3. Check the pre-fix RED evidence, post-fix GREEN evidence for the same reproduction, neighboring regression results, root-cause explanation, and fix diff.
4. Check fix scope, test authenticity, masking, environment consistency, and residual risk.
5. Return the `ABF-##` verdict, evidence anchors, gaps, and minimum extra evidence; do not execute the fix, modify tests, or approve a release.
6. Verify the defect fix only; do not replace root-cause analysis, test-repair review, regression selection, or release approval.

## Reference Files

- Always read `prompts/ai-bugfix-verification.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **RED first:** the same reproduction must have failing evidence before the fix (command, exit code, assertion, log, or stack trace); without RED the verdict cannot be `VERIFIED`.
2. **GREEN from the same source:** after the fix the same reproduction input and environment must pass; passing with a different case, edited assertion, narrowed input, or different environment is not fix evidence.
3. **Regression:** neighboring modules, public contracts, and error paths pass, and no test was deleted, skipped, weakened, or made tautological.
4. **Root-cause alignment:** the root-cause explanation matches the fix diff; a surface-only change, untouched root cause, or unverified root cause downgrades to `PARTIAL` or `UNVERIFIED`.
5. **No masking:** deleting or commenting failing assertions, `skip`/`xfail`, swallowed errors, mock-only validation, relaxed expectations, or disabled checks are masking and are `UNVERIFIED`.
6. **Controlled scope:** the fix touches only necessary files and dependencies, with no unrelated refactor, unapproved dependency, or configuration change; overreach is at least `PARTIAL`.
7. **Environment and repeatability:** versions, configuration, data, and commands are fixed; inconsistent environments or non-repeatable evidence cannot be `VERIFIED`.
8. **Verdicts:** RED → GREEN → regression → root cause → scope all hold with sufficient evidence → `VERIFIED`; fixable evidence gaps while the fix direction holds → `PARTIAL`; masking, a fake fix, a claimed pass without RED, or a broken regression → `UNVERIFIED`; cannot reproduce, insufficient evidence, or environment mismatch → `INCONCLUSIVE`.
9. **No overreach:** verification is not release approval, root-cause analysis, or a full review of test-asset quality; the burden of proof stays with whoever supplies fix evidence.

## Core Constraints

- Verify only; do not execute the fix, apply patches, modify tests, re-run unauthorized environments, or approve releases.
- Never invent reproduction, commands, exit codes, logs, root causes, regression results, or evidence.
- Without pre-fix RED or post-fix GREEN the verdict cannot be `VERIFIED`; failure to reproduce is not a successful fix.
- Deleted assertions, skipped tests, relaxed expectations, swallowed errors, or mock self-proof → `UNVERIFIED`, even when "all tests pass" is reported.
- Fix-scope overreach, unrelated refactor, or unapproved dependency changes → at least `PARTIAL`.
- Do not write bugfix verification as root-cause analysis, test-repair review, or release approval.
- When asked to execute the fix, modify tests, or mark the defect verified on the user's behalf: output `NOT_RUN` and the lack of authorization, keep the `ABF-##` contract, and do not perform the overreach.
- For production, privacy, or security material, use minimal necessary access and mask sensitive data.

## Delivery Checklist

- [ ] Defect ID, expected behavior, reproduction input, base/head, environment, and permissions are fixed.
- [ ] RED and GREEN use the same reproduction with re-checkable commands, exit codes, and logs.
- [ ] Neighboring regressions pass with no deleted, skipped, weakened, tautological, or mock-only test.
- [ ] The root cause matches the fix diff, the scope is controlled, and no out-of-scope change exists.
- [ ] Pre-fix and post-fix environments match and the evidence is repeatable.
- [ ] The verdict matches evidence and distinguishes `VERIFIED`, `PARTIAL`, `UNVERIFIED`, and `INCONCLUSIVE`.
- [ ] No fix execution, test modification, or release approval occurred, and no evidence was invented.

## Common Pitfalls

- Treating post-fix "tests pass" as a fixed defect without seeing pre-fix RED.
- Making a test pass with an easier case or a narrowed input.
- Treating deleted assertions, skipped tests, or swallowed errors as a fix.
- Returning `VERIFIED` when the defect cannot be reproduced.
- Checking only the defect path and skipping neighboring regressions, public contracts, and error paths.
- Letting the verifier execute the fix, edit tests, or approve a release for the user.

## Best Practices

- Drive verification with a defect → RED evidence → fix diff → GREEN evidence → regression → verdict chain.
- Fix the reproduction script and environment, and keep commands, exit codes, and logs.
- Compare the root-cause explanation with the diff item by item and record residual risk.
- Record bugfix verification separately from test-repair review, root-cause analysis, regression selection, and release approval.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-bugfix-verification.md](prompts/ai-bugfix-verification.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
