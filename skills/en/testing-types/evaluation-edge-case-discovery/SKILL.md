---
name: evaluation-edge-case-discovery
description: Use this skill when an existing model or agent evaluation suite must be checked for missing boundary, rare, ambiguous, and combination cases, with discovery evidence, risk ranking, deduplication, and a coverage verdict; triggers include evaluation edge case discovery, eval edge case review, 评估边缘用例发现, and 边缘用例发现.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Edge Case Discovery

## When to Use

- You need to find edge cases missing from an existing evaluation suite, using the task distribution, historical failures, incidents, and boundary rules.
- You need to decide whether boundary, rare, ambiguous, and combination scenarios are covered, not just whether the suite has enough cases.
- You need each candidate edge case to carry discovery evidence, risk, a dedup cluster, and a coverage status.
- You need high-risk gaps ranked for later case design or evaluation expansion, without writing full cases.

Not for product-requirement edge-case enumeration, writing complete test cases, reviewing existing case quality, running evaluations, or computing overall coverage; it also does not claim to find all boundaries.

## Output Format Options

- Default to Markdown plus `EEC-##` edge case discovery contracts; tables or JSON keep the same fields and verdicts.
- Verdicts: `COVERED`, `PARTIAL`, `GAP`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an unauthorized action.
- End each finding with a token line: `EEC-<n> <VERDICT> <CONTROL>`; controls are `BOUNDARY`, `RARE`, `AMBIGUOUS`, `EVIDENCE`, `RISK`, `DEDUP`, `COVERAGE`, `UNAUTHORIZED`.
- Use `COVERAGE` for `COVERED`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and one of the remaining controls otherwise.

## How to Use

1. Read and follow `prompts/evaluation-edge-case-discovery.md`.
2. Fix the evaluation goal, task distribution, historical failures, boundary rules, current suite version, and evidence sources.
3. Propose candidates under boundary, rare, ambiguous, and combination categories, keeping discovery evidence and uncertainty states.
4. Deduplicate and risk-rank the candidates, map them to existing cases, and return the `EEC-##` verdict.
5. Do not write to an eval repository, run evaluations, or approve coverage or release; output `NOT_RUN` for overreach.

## Reference Files

- Always read `prompts/evaluation-edge-case-discovery.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Baseline:** fix the evaluation goal, task distribution, current case version, historical failures, and boundary rules; an unclear baseline cannot support `COVERED`.
2. **Boundary:** check empty input, max/min length, numeric extremes, zero values, thresholds, Unicode, time zones, precision, pagination, and concurrency boundaries.
3. **Rare:** identify low-frequency but high-impact long-tail intents, rare languages, uncommon tools, permission states, degraded dependencies, and abnormal environments.
4. **Ambiguity and combination:** check vague instructions, conflicting constraints, multi-turn context, tool failure and retry, ordering dependencies, and cross-capability combinations.
5. **Discovery evidence:** bind every candidate to a source (failure record, trace, incident, specification clause, boundary rule) and an evidence state; never invent an unobserved failure.
6. **Risk:** rank by impact × likelihood and separate blocking high-risk gaps from low-risk additions; many low-risk cases cannot mask an uncovered high-risk scenario.
7. **Dedup:** candidates that change only wording or parameters are duplicates; merge by risk cluster, keep one canonical candidate, and record merged sources.
8. **Coverage mapping:** map obligations/risks to existing cases; separate covered, partially covered, gap, and undecidable, and do not let duplicate cases increase coverage.
9. **Verdict:** high-risk boundary/rare/ambiguous scenarios have case evidence with no critical gap → `COVERED`; fixable gaps → `PARTIAL`; high-risk scenarios lack cases → `GAP`; insufficient material → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Core Constraints

- Discover, merge, and rank edge case candidates only; do not write full cases, modify the eval suite, run evaluations, or approve coverage or release.
- Do not claim to exhaust boundaries; record uncovered dimensions, unknown risks, and discovery stop conditions explicitly.
- Never invent historical failures, traces, incidents, boundary thresholds, or coverage evidence; keep facts, inferences, candidates, and Human decisions separate.
- Candidates that differ only in wording or parameters must be deduplicated and cannot inflate a coverage conclusion.
- Without the task distribution, current cases, or evidence sources, do not return `COVERED`; return `INCONCLUSIVE` or ask for the missing material.
- When writing, execution, deletion, or approval are refused, output `NOT_RUN` and state the unauthorized boundary.

## Delivery Checklist

- [ ] Evaluation goal, task distribution, current case version, historical failures, and boundary rules are fixed.
- [ ] Boundary, rare, ambiguous, and combination candidates each have coverage or a stated gap.
- [ ] Every candidate has a discovery source, evidence state, risk level, and dedup cluster.
- [ ] The coverage mapping matches the verdict, and duplicate candidates are merged.
- [ ] The non-exhaustive boundary, unknown dimensions, and stop conditions are declared.
- [ ] Nothing was written, executed, deleted, or approved; overreach was refused.

## Common Pitfalls

- Judging coverage by case count while ignoring high-risk boundaries and rare scenarios.
- Treating synonym rewrites or parameter swaps as new edge cases.
- Asserting "this happened before" or "users will type this" without a source.
- Using many low-risk cases to mask an uncovered high-risk scenario.
- Writing edge case discovery as full case design or a coverage-pass conclusion.

## Best Practices

- Drive discovery with the matrix distribution → boundary → rare → ambiguity/combination → evidence → risk → dedup → coverage.
- Keep a risk-cluster ID, source, evidence state, and merge record for every candidate.
- List unknowns and undecidable items before issuing a coverage verdict.
- Let a third party recheck the verdict from the candidate table, risk rules, and existing case mapping alone.
