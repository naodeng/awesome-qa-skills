---
name: ai-e2e-test-generation
description: Use this skill when end-to-end test cases must be generated from a user journey and self-assessed for journey scope, preconditions and state, selector strategy, wait strategy, flake control, assertions, and evidence; triggers include AI E2E test generation, end-to-end test case generation, AI 端到端测试生成, and 用户旅程测试生成.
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

# AI E2E Test Generation

## When to Use

- You must generate executable end-to-end (browser or full UI flow) test cases from a user journey or requirement instead of scattered assertions.
- You must generate E2E cases at scale and decide, case by case, whether each generated result is acceptable and maintainable.
- You need to review generated cases for preconditions, selectors, waits, assertions, evidence, and stability.
- You need to separate "a generated script that ran once" from "a reproducible E2E test that localizes failures and survives maintenance".

## Output Format Options

- Default to Markdown plus `AEG-##` generation contracts; tables or JSON keep the same fields.
- Verdicts: `ACCEPTED`, `PARTIAL`, `REJECTED`, `INCONCLUSIVE`.
- Each `AEG-##` covers one case candidate; candidates for the same journey sit side by side but are judged independently.

## How to Use

1. Read and follow `prompts/ai-e2e-test-generation.md`.
2. Fix the journey goal, environment and entry point, accounts and seed data, allowed actions, acceptance criteria, and target framework.
3. Decompose the journey into steps, then give selectors, waits, isolation and cleanup, assertions, and an evidence plan per step.
4. Self-assess each candidate as `ACCEPTED`, `PARTIAL`, `REJECTED`, or `INCONCLUSIVE`, with gaps and minimum corrections.
5. Generate and statically review only; do not run a browser, commit code, or change CI gates.

## Reference Files

- Always read `prompts/ai-e2e-test-generation.md`; it is the complete execution contract.
- For evaluation, read `evals/eval.yaml` and the cases under `evals/cases/`.

## Domain Execution Essentials

1. **Journey, not page parts:** one case maps to a decidable user goal (login→order→pay); steps follow the user view, not individual page widgets.
2. **Preconditions:** account permissions, seed data, feature flags, timezone, locale, and session state must be explicit; missing preconditions are `PARTIAL`.
3. **Selectors:** prefer role or accessible name and stable test ids; nth-child, hashed classes, and absolute XPath are brittle and never `ACCEPTED`.
4. **Waits:** wait on observable conditions (interactable element, response, URL change, network idle); a fixed sleep is only a flagged temporary workaround.
5. **Stability:** cases are isolated (own data and session), repeatable, and rerunnable; shared data or order dependence is `PARTIAL`.
6. **Assertions:** assert user-visible results (copy, URL, state, persisted side effects, error messages), not internal calls or DOM structure.
7. **Evidence:** every case names trace, screenshot, log, network record, and a reproduction command; a failure without evidence cannot be attributed.
8. **Verdict:** closed journey, reproducible preconditions, stable selectors, correct waits, effective assertions, complete evidence → `ACCEPTED`; fixable gaps → `PARTIAL`; brittle selectors, fake assertions, or non-reproducible → `REJECTED`; insufficient information → `INCONCLUSIVE`.

## Core Constraints

- Generate and review only; do not run a browser, write the repository, change CI or release gates, or claim the tests pass.
- Never invent selectors, endpoints, accounts, data, conventions, or run evidence.
- Fixed sleeps, arbitrary selectors, and cases that only assert "the page opened" are never `ACCEPTED`.
- For production environments, real user data, or payment actions, require an isolated environment, masked data, and human confirmation.

## Delivery Checklist

- [ ] Journey goal, environment, entry point, preconditions, data, and acceptance criteria are fixed.
- [ ] Every candidate has a selector strategy, wait condition, isolation and cleanup, assertions, and an evidence plan.
- [ ] Brittle selectors, fixed waits, weak assertions, and shared state are flagged.
- [ ] The verdict matches the evidence, with explicit gaps and minimum corrections.
- [ ] The output is not written as "tests pass", "code committed", or "gate wired".

## Common Pitfalls

- Counting page objects instead of checking whether the journey closes.
- Turning a flaky case green with a fixed sleep or retries.
- Asserting implementation details (call counts, DOM structure) instead of user-visible results.
- Sharing session and order data across generated cases so order changes break them.
- Treating "the generated script ran once" as `ACCEPTED`.

## Best Practices

- Drive generation and self-assessment with four columns: journey → step → assertion → evidence.
- Declare seed data and cleanup per case so it repeats safely.
- Review selector and wait strategy before judging assertion strength.
- Record generation, static review, and real execution as separate evidence.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-e2e-test-generation.md](prompts/ai-e2e-test-generation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
