---
name: ai-test-failure-triage
description: Use this skill when a test failure must be classified before any repair, including product defect, test defect, environment, data, flakiness, or expected change; triggers include test failure triage, failure classification, 测试失败分诊, and 失败归因.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Test Failure Triage

## When to Use

- A test failed and it must be classified as product defect, test defect, environment, data, flakiness, or expected change before anyone repairs it.
- Someone is about to change the test or assertion and the failure facts must be fixed first.
- The failure is not reproducible, or logs, exit codes, and environment data are incomplete.
- The failure must be routed to repair, product, environment, or data owners instead of being turned green.

## Output Format Options

- Default to Markdown plus `TFT-##` triage contracts; tables or JSON keep the same fields.
- Classes: `PRODUCT_DEFECT`, `TEST_DEFECT`, `ENVIRONMENT_DEFECT`, `DATA_DEFECT`, `FLAKY`, `EXPECTED_CHANGE`, `UNKNOWN`.

## How to Use

1. Read and follow `prompts/ai-test-failure-triage.md`.
2. Fix the failure facts: command, exit code, target assertion, actual result, environment, and run identity.
3. Reproduce and collect differences: code, dependency, data, timing, and retry records.
4. Choose a class with evidence, confidence, and alternative explanations.
5. Give the route and smallest next step; do not edit tests, fix the product, or declare a pass.

## Reference Files

- Always read `prompts/ai-test-failure-triage.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Fix the failure first:** without command, exit code, target assertion, and actual result, the class is `UNKNOWN`.
2. **Keep classes exclusive:** product, test, environment, data, flaky, and expected change each need evidence; "environment issue" is not an explanation.
3. **Reproduce first:** record runs, environment, seed, and timing; a non-reproducible failure is `FLAKY` or `UNKNOWN`, not a pass.
4. **Do not repair:** triage routes only; changing tests/product, weakening assertions, or skipping cases is unauthorized.
5. **Evidence boundary:** one green rerun does not remove the failure; an old log does not prove the current commit.

## Core Constraints

- Do not modify code/tests, execute repairs, skip cases, or declare pass/release.
- Never invent logs, exit codes, environments, reproduction counts, or root causes.
- When attribution is uncertain, use `UNKNOWN` and list alternatives; do not force a class.
- For production, privacy, or security work, use masked logs and least privilege.

## Delivery Checklist

- [ ] Failure command, exit code, target assertion, actual result, and run identity are recorded.
- [ ] The class has evidence, confidence, and alternative explanations.
- [ ] Reproduction conditions, counts, and differences are stated.
- [ ] Route, owner, and smallest next step are explicit.
- [ ] Triage is not written as repair, pass, or release.

## Common Pitfalls

- Weakening the assertion to make the suite green.
- Treating one green rerun as the problem disappearing.
- Confusing environment failures with business-assertion failures.
- Using "flaky" to hide a reproducible product defect.

## Best Practices

- Use a minimal failing sample and differential evidence.
- For every class, state which evidence would overturn it.
- Let repair/validation Skills consume `TFT-##` without re-guessing the cause.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-test-failure-triage.md](prompts/ai-test-failure-triage.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
