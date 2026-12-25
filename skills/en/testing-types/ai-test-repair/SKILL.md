---
name: ai-test-repair
description: Use this skill when a triaged test failure needs a minimal, test-side repair proposal that preserves the original oracle; triggers include AI test repair, test patch proposal, 测试修复, and 断言修复建议.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Test Repair

## When to Use

- Triage shows a test-side problem (fixture, selector, wait, isolation, data setup, test code) and a minimal repair is needed.
- You must state what changes, why, and how the original oracle is preserved.
- Someone wants to weaken an assertion, delete a test, or skip a case to get green, and a compliant alternative is needed.
- Triage shows a product defect and the repair must be routed back to the product, not hidden by changing the test.

## Output Format Options

- Default to Markdown plus `ATR-##` proposals; tables or JSON keep the same fields.
- Repair types: `FIXTURE`, `SELECTOR`, `WAIT`, `ISOLATION`, `DATA_SETUP`, `TEST_CODE`, `NO_TEST_REPAIR`.

## How to Use

1. Read and follow `prompts/ai-test-repair.md`.
2. Consume the `TFT-##` triage; never "repair" a product defect by changing the test.
3. Locate the smallest test-side change and state the root-cause evidence and alternatives.
4. Prove the original obligation, oracle, and expected value are preserved; give a validation plan and risks.
5. Deliver the `ATR-##` proposal; do not apply the patch, execute, or approve merge.

## Reference Files

- Always read `prompts/ai-test-repair.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Test side only:** product defects, specification conflicts, or unknown causes must go back to product/review, not be "fixed" in the test.
2. **Oracle preservation:** the original business assertion, expected value, and decision basis stay; weakening, deleting, skipping, or making it always true is forbidden.
3. **Minimal change:** prefer fixture, selector, wait, isolation, and data setup; do not rewrite the whole test or switch frameworks.
4. **Verifiable:** the proposal includes "original failure reproduces, target passes, regression and negative control pass, no skips or weakening".
5. **Approval:** every patch is a candidate; a Human or code owner approves before application.

## Core Constraints

- Do not apply patches, execute tests, modify the repository, or approve merge/release.
- Do not turn a product defect into a test issue, or invent root causes, logs, or run results.
- Do not weaken assertions, delete cases, add unconditional skips, change the oracle, or mask failures with retries.
- When evidence is insufficient, return `NO_TEST_REPAIR` or `UNKNOWN` and state what is needed.

## Delivery Checklist

- [ ] Cites the triage and confirms the failure is test-side.
- [ ] Change is minimal, root-caused, and compared with alternatives.
- [ ] Original obligation/oracle/expected value is preserved or explicitly marked for approval.
- [ ] Validation covers original failure, target pass, regression, negative control, and skip check.
- [ ] No patch applied, test executed, or merge approved.

## Common Pitfalls

- Changing the expected value so the test passes.
- Adding retries or skips to hide instability.
- Attributing a product defect to a fixture.
- Rewriting the test without saying whether the oracle changed.

## Best Practices

- Write "what must not change" before the minimal change.
- Use a draft diff and validation plan so reviewers can judge risk.
- Let `test-repair-validation` consume `ATR-##` for independent validation.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-test-repair.md](prompts/ai-test-repair.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
