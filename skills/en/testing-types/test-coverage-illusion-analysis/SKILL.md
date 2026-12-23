---
name: test-coverage-illusion-analysis
description: Use this skill when line, branch, function, or statement coverage must be checked against real behavioral verification, assertion strength, unreachable or mocked paths, and mutation evidence to expose coverage that looks high but proves little; triggers include test coverage illusion analysis, coverage validity review, 测试覆盖幻觉分析, and 覆盖率真实性分析.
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

# Test Coverage Illusion Analysis

## When to Use

- Line, branch, function, or statement coverage is used as a quality conclusion or release evidence, but you must decide whether those numbers actually verify behavior.
- You need to separate "code was executed" from "behavior was asserted and errors would be caught".
- You need to inspect weak or absent assertions, mock-only checks, unreachable or dead code, mocked dependencies, generated code, skipped tests, and coverage-report scope.
- You need to assess coverage against requirements, risks, and test obligations, and whether mutation or fault-injection evidence supports the conclusion.

## Output Format Options

- Default to Markdown plus `TCI-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `REAL`, `PARTIAL`, `ILLUSORY`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing requests to execute tests or mutation, edit tests, or approve a release; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/test-coverage-illusion-analysis.md`.
2. Fix the coverage report version, commit, environment, metric definition, and exclusions, plus test source, assertions, mock boundaries, and mutation or fault-injection evidence.
3. Build a covered unit → behavior or test obligation → assertion → discrimination evidence → coverage conclusion map.
4. Check coverage scope, behavior mapping, assertion strength, unreachable and mocked paths, mutation evidence, and false-green sources.
5. Return the `TCI-##` verdict, evidence, gaps, and minimum corrections; do not execute tests or mutation, edit tests, or approve a release.

## Reference Files

- Always read `prompts/test-coverage-illusion-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Coverage scope:** how line, branch, function, statement, or condition coverage is defined, plus report version, commit, environment, exclusions, and merge method; an old report, partial suite, or different environment does not prove the current version.
2. **Behavior mapping:** covered code must map to requirements, risks, or test obligations; coverage of getters, configuration, logging, exception fallbacks, and generated code is not business-behavior verification.
3. **Assertion strength:** absent assertions, tautologies, status-code-only or exception-only checks, mock-call-only assertions, snapshots, overly broad matchers, and assertions on implementation details are not effective verification.
4. **Unreachable and mocked paths:** dead code, defensive branches, and generated code inflate the denominator; mocking real dependencies bypasses integration behavior; coverage of test doubles themselves must be disclosed separately.
5. **Mutation evidence:** mutation score, surviving mutants, fault injection, or negative controls; without discrimination evidence, coverage proves execution only, not that errors would be caught.
6. **False-green sources:** skips, subset-only runs, retry passes, report merging, stale reports, import-time hits, test selection, and exclusions can inflate coverage.
7. **Requirements and risk:** high coverage is not coverage of high-risk obligations; list unmapped coverage and uncovered obligations.
8. **No overreach:** do not generate coverage, run tests or mutation, perform suite redundancy analysis, or approve a release.

## Core Constraints

- Review statically or from evidence only; do not execute tests, mutation, or fault injection, edit tests or production code, or approve a release or gate.
- A coverage number is not validity evidence; absent or weak assertions and unreachable-path-only coverage cannot be `REAL`.
- Unreachable paths, mocked real dependencies, skipped tests, and stale or partial reports must be explicitly downgraded.
- Without mutation or equivalent negative evidence for critical paths, coverage alone cannot support `REAL`.
- Never invent coverage, assertions, mutation results, run records, or exclusions; insufficient evidence is `INCONCLUSIVE` or `PARTIAL` at best.
- When refusing overreach, output `NOT_RUN` and keep the contract and Human boundary.

## Delivery Checklist

- [ ] The coverage report version, commit, environment, metric, and exclusions are fixed.
- [ ] Covered units are mapped to behavior, requirements, or test obligations.
- [ ] Assertion strength, absent and weak assertions, and unreachable or mocked paths are checked.
- [ ] Mutation or equivalent negative evidence, skips, and stale-report risks are assessed.
- [ ] The verdict matches evidence, and `REAL` is not used for executed-but-unverified coverage.
- [ ] No tests or mutations were run, no code was edited, no release was approved, and the `NOT_RUN` Human boundary is clear.

## Common Pitfalls

- Treating 100% line coverage as verified behavior.
- Looking at the coverage percentage without checking whether assertions verify business results.
- Ignoring how unreachable branches, generated code, and mocked dependencies inflate the denominator.
- Counting skipped tests, subset-only runs, or retry passes as effective coverage.
- Replacing behavior assertions with snapshots, status codes, or mock-call assertions.

## Best Practices

- Check each item with a covered unit → behavior → assertion → discrimination evidence → conclusion matrix.
- Require mutation or equivalent negative evidence for high-risk modules, with tool, version, and run ID recorded.
- Split coverage into "executed", "asserted", and "discriminated" layers and report each layer.
- Turn coverage illusions into minimum corrections and route them to the test design or implementation owner.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-coverage-illusion-analysis.md](prompts/test-coverage-illusion-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
