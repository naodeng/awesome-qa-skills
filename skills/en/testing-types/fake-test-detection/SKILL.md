---
name: fake-test-detection
description: Use this skill when test source, runner configuration, or test reports must be checked for empty, skipped, always-true, assertion-free, or silently swallowed tests; triggers include fake test detection, empty test scan, 无效测试检测, and 假测试检测.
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

# Fake Test Detection

## When to Use

- Test counts, coverage, or pass rates look healthy but empty tests, skipped tests, always-true assertions, or assertion-free tests are suspected.
- AI-generated, bulk-generated, or migrated tests may be "green shells" that verify nothing.
- You need to identify fake-test patterns in static source, runner configuration, and reports with locatable evidence.
- You need to separate "skipped or disabled", "invalid assertion", "test that really failed", and "valid test that does not cover the target risk".

## Output Format Options

- Default to Markdown organized by finding class, file location, confidence, impact, and remediation validation.
- Assign every finding a unique `FTD-##` ID. Include it in the overview table's first column and reuse the same ID in its detailed contract heading.
- When the user requests tables, CSV, JSON, or ticket fields, preserve the same `FTD-##` fields, evidence, and evidence states.
- Before machine consumption, confirm the schema, class enums, severity scale, and evidence-reference format.

## How to Use

1. Read and follow `prompts/fake-test-detection.md`, including its input audit, detection modes, and output order.
2. Build the input inventory: test source, test-framework configuration, CI or run reports, coverage reports, and known exceptions.
3. Scan file by file and test by test for empty tests, skips, always-true assertions, missing assertions, swallowed errors, mock-only checks, and retry masking.
4. Record location, pattern, evidence, confidence, false-positive risk, and post-fix validation for every finding.
5. Deliver `FTD-##` findings. Do not execute tests, edit test code, or declare the suite ineffective.

## Reference Files

- Always read `prompts/fake-test-detection.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Load `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those directories exist and the task needs them.

## Domain Execution Essentials

1. **Static first, evidence levels:** `assert True`, an empty body, or a `skip` marker is static evidence. Retry masking, pass counts, and skip reasons need run or CI evidence. The three evidence types cannot substitute for each other.
2. **Classify, don't hand-wave:** separate empty tests, no assertions, always-true/tautological assertions, swallowed errors, conditional execution, skips/disabled tests, mock-only assertions, retry masking, and self-referential expectations.
3. **False-positive control:** a skip with a ticket and expiry, framework-level property tests, snapshot tests, platform-conditional tests, and generated-code markers need separate judgment; do not mark all of them high severity.
4. **Explain impact:** every finding states why it can produce false green, which risk it may miss, and how to validate the fix. Never infer that the whole suite is ineffective from a count.
5. **No edits:** report candidates and remediation only. Deleting tests, removing skips, changing assertions, or running tests are unauthorized actions.

## Core Constraints

- Detect statically or from reports only; do not execute tests, modify source, change CI, or approve release.
- Do not turn "skipped" into "passed", or "empty tests exist" into "the suite is ineffective".
- Never invent file content, line numbers, run records, coverage, or skip reasons; mark unreadable files `UNKNOWN`.
- When evidence is too thin to assign a detection class to a named test, label that test `UNKNOWN` and state the smallest evidence needed; do not infer validity or invalidity from its name.
- When evidence is insufficient, use pending confirmation, `UNKNOWN`, `NOT_RUN`, or `NOT_SCORED` and give the smallest validation action.
- For production, privacy, or security work, use masked test source and never read real credentials, personal data, or production logs.

## Delivery Checklist

- [ ] Every finding has a file, location, class, evidence, and confidence.
- [ ] Static, configuration, and run evidence are separated and not mixed into an execution conclusion.
- [ ] False-positive risks for legitimate skips, property tests, snapshot tests, and platform conditions are addressed.
- [ ] Every finding has impact, remediation, and post-fix validation.
- [ ] Finding counts, empty tests, or skips are not presented as suite ineffectiveness or a release conclusion.

## Common Pitfalls

- Counting test files or pass rates without checking whether the test body asserts the target behavior.
- Treating every `skip` as an invalid test and ignoring tickets, expiry, and platform conditions.
- Accepting `expect(response.status).toBe(200)` as a complete business assertion.
- Asserting only that a mock was called without checking product behavior or side effects.
- Producing permanent green through swallowed errors, retries, or unreachable branches.

## Best Practices

- Start with a minimal pattern set per framework and language, then scan file by file.
- Keep a reproducible code reference and rationale for every finding.
- Let the fixer locate and validate the issue from the `FTD-##` record without re-deriving the detection rule.
