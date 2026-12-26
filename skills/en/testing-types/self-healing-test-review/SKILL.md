---
name: self-healing-test-review
description: Use this skill when automated test-healing changes such as selector updates, assertion rewrites, retries, or generated tests must be reviewed for masking real defects; triggers include self-healing test review, auto-repair review, 自愈测试评审, and 自动修复评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Self-Healing Test Review

## When to Use

- The suite enables automatic repair: selector healing, assertion auto-update, retries, generated tests, or snapshot updates.
- The suite turned green after healing, but it is unclear whether a product defect, scope drift, or weakened assertion was masked.
- You need to review the trigger, change scope, observability, rollback, and approval of a healing policy.
- You must decide "recommend accept / recommend reject / needs human / inconclusive".

## Output Format Options

- Default to Markdown plus `SHR-##` contracts; tables or JSON keep the same fields.
- Verdicts: `APPROVE_RECOMMEND`, `REJECT_RECOMMEND`, `NEEDS_HUMAN`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/self-healing-test-review.md`.
2. Fix the healing change: trigger, original failure, diff, scope, run evidence, and approval.
3. Check whether it changes the business oracle, weakens assertions, adds retries/skips, or expands/reduces coverage.
4. Assess observability, rollback, drift, and mis-repair risk.
5. Give the verdict and recommendation; do not apply healing or approve merge.

## Reference Files

- Always read `prompts/self-healing-test-review.md`.
- Consume `TFT-##`, `ATR-##`, `TRV-##`; for evaluation, read `evals/eval.yaml` and `evals/cases/`.

## Domain Execution Essentials

1. **Infrastructure-only healing:** selectors, waits, locators, and fixture stability may heal; business expectations, assertion semantics, and coverage may not change automatically.
2. **Anti-masking:** a negative control must still fail after healing; "turned green" alone is not evidence.
3. **Scope and drift:** healing must not delete/skip cases, add unconditional retries to hide instability, narrow assertions, or change test intent.
4. **Observable and reversible:** record before/after diff, trigger reason, run identity, rollback, and blast radius.
5. **Approval:** high-risk or business-semantic healing requires human confirmation; an agent cannot self-approve.
6. **Separate verdicts:** when an authoritative, current oracle proves the product result is wrong and healing changes the assertion to accept it, use `REJECT_RECOMMEND`; when the oracle is missing or ambiguous, use `NEEDS_HUMAN`; when the overall evidence is insufficient, use `INCONCLUSIVE`.

## Core Constraints

- Do not apply healing, execute tests, modify the repository, or approve merge/release.
- Do not treat "passes after auto-repair" as product correctness or test effectiveness.
- Never invent healing records, run results, approvals, or rollback evidence.
- Insufficient evidence is `INCONCLUSIVE` or `NEEDS_HUMAN`; never default to accept.

## Delivery Checklist

- [ ] Trigger, original failure, diff, scope, run identity, and approval are fixed.
- [ ] Business oracle, assertions, and coverage are not weakened.
- [ ] Negative control, rollback, drift, and mis-repair risks are assessed.
- [ ] The verdict matches evidence and human-confirmation items are listed.
- [ ] No healing applied, test executed, or merge approved.

## Common Pitfalls

- Accepting healing because the suite is green.
- Auto-updating assertions to match the current wrong behavior.
- Hiding instability behind more retries.
- Expanding the healing scope without review.

## Best Practices

- Review with trigger → change → negative control → rollback evidence.
- Default business-semantic changes to human confirmation.
- Let the merge gate consume `SHR-##` instead of the suite color alone.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/self-healing-test-review.md](prompts/self-healing-test-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
