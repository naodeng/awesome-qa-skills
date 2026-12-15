---
name: test-case-semantic-deduplication
description: Use this skill when a test case set must be reviewed for semantic duplication before merge or cleanup, comparing preconditions, actions, oracles, data, permissions, environments, and variants so equivalent cases are merged while unique obligations stay covered; triggers include test case semantic deduplication, duplicate test case review, 测试用例语义去重, and 用例重复评审.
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

# Test Case Semantic Deduplication

## When to Use

- A test case set is being merged, reviewed, trimmed for regression, or migrated, and you must find semantic duplicates.
- Cases share similar steps but have different titles, or share a title but differ in permissions, data, or environment, and you must separate true duplicates from variants.
- You must propose merges that keep every unique obligation covered by a retained case.
- You must refuse unauthorized merging, deletion, or writes to a test management system while keeping a read-only review result.

## Output Format Options

- Default to Markdown plus a `TCD-##` deduplication findings contract; tables or JSON keep the same fields.
- Verdicts: `DEDUPLICATED`, `PARTIAL`, `DUPLICATED`, `INCONCLUSIVE`.
- When merging, deletion, rewriting, or writing to a test management system is refused, output `NOT_RUN` and the authorization boundary, and keep the contract.

## How to Use

1. Read and follow `prompts/test-case-semantic-deduplication.md`.
2. Fix the input baseline: case IDs, version, source, preconditions, actions and parameters, oracles, data, permissions, and environment.
3. Normalize preconditions, actions, and oracles, then cluster semantically into true duplicates, in-class parameter variants, cross-class variants, and independent cases.
4. Build a case-to-unique-obligation map and verify that every proposed merge keeps each unique obligation and its coverage.
5. Return the `TCD-##` verdict, evidence anchors, gaps, and minimum corrections; do not execute, delete, or merge.
6. Review semantic duplication only; do not replace case review, coverage review, or execution conclusions.

## Reference Files

- Always read `prompts/test-case-semantic-deduplication.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Semantic equivalence:** for the same behavior under test, preconditions, actions and inputs, oracles and post-state must match, with no unique obligation, before cases can merge; similar titles or wording are not evidence of duplication.
2. **Variants are not duplicates:** cases with the same title but different permissions, tenants, data, environments, states, or time zones are variants and must not merge; same title with different permissions is a classic counterexample.
3. **In-class parameters:** several values inside one equivalence class (for example multiple values in the same range) may merge into one representative value, but the class rationale must be recorded; inside and outside a boundary are different classes.
4. **Coverage-preserving merge:** build a case-to-unique-obligation, assertion, and risk map first; every merge must name the retained case that carries each unique obligation, and a merge without a carrier is not allowed.
5. **Traceable evidence:** anchor on case IDs, version, source, original steps, and assertions; never invent case content, execution results, or coverage data.
6. **Read-only boundary:** review only; do not execute, delete, edit, merge, or write to a test management system; when unauthorized, output `NOT_RUN`.
7. **Verdicts:** no unmerged semantically equivalent duplicate group remains and every unique obligation in the merge history has a carrier → `DEDUPLICATED`; some groups confirmed clean and others short of evidence or with a fixable carrier doubt → `PARTIAL`; at least one unmerged semantic duplicate group remains (including a merge proposal that was refused or not executed) → `DUPLICATED`; missing preconditions, actions, oracles, data, or permissions → `INCONCLUSIVE`.

## Core Constraints

- Review semantic duplication only; do not run commands, edit or delete cases, merge, or write or publish to any system.
- Never invent case content, preconditions, actions, assertions, execution records, or coverage data.
- If preconditions, actions, oracles, data, permissions, or environment are insufficient to prove equivalence, the verdict cannot be `DEDUPLICATED`.
- Do not merge on identical titles alone; compare permissions, data, environment, and assertions first.
- Every merge requires a unique-obligation carrier; keep a suspected duplicate rather than sacrifice coverage.
- For production, privacy, or security cases, use least necessary data and masking.
- When asked to merge, delete, write, or publish: output `NOT_RUN` and the lack of authorization, keep the `TCD-##` contract, and do not perform the overreach.

## Delivery Checklist

- [ ] Case IDs, version, source, preconditions, actions, oracles, data, permissions, and environment are fixed.
- [ ] Every duplicate group has an equivalence rationale, not just a similar title or steps.
- [ ] Variants (permission, data, environment, state, time zone, inside/outside boundary) are listed separately and not merged.
- [ ] Every merge names the retained case that carries each unique obligation and assertion.
- [ ] The verdict (`DEDUPLICATED`, `PARTIAL`, `DUPLICATED`, `INCONCLUSIVE`) matches the evidence.
- [ ] No execution, deletion, merge write, or publication occurred, and no case or coverage evidence was invented.

## Common Pitfalls

- Declaring duplicates from similar titles or steps while ignoring permission, data, and oracle differences.
- Merging cases that share a title but differ in permission, losing the unauthorized and rejection paths.
- Treating inside/outside boundary, different tenants, or different environments as one equivalence class.
- Merging unique obligations away to reduce case count.
- Treating "already merged" as "coverage verified" without checking the post-merge obligation map.

## Best Practices

- Drive the review with a case → precondition/action/oracle → equivalence class → unique obligation → retained case matrix.
- Record the representative case ID and class rationale for every merge group so a third party can reproduce it.
- List permission, data, environment, and state differences as variants that stay unmerged unless justified.
- Keep deduplication conclusions separate from authorization to execute, delete, or write to a test management system.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-case-semantic-deduplication.md](prompts/test-case-semantic-deduplication.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
