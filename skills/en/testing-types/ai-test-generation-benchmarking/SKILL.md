---
name: ai-test-generation-benchmarking
description: Use this skill when AI test generators must be compared under pinned tasks, datasets, and metrics, including generation quality, cost, comparability, and leakage; triggers include ai test generation benchmarking, test generation benchmark, AI 测试生成基准评估, and 测试生成基准.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Test Generation Benchmarking

## When to Use

- You need to compare two or more AI test generators, model versions, prompting strategies, or toolchains on test-generation work.
- You must first decide whether the comparison is comparable: tasks, datasets, metrics, judges, environment, and budget must be pinned.
- You need to assess generation quality and cost together, not just generated counts or raw pass rates.
- You need to check leakage, contamination, and benchmark-specific tuning so memorization is not mistaken for generalization.
- You need reviewable benchmark evidence for selection, regression, or procurement review, without replacing the procurement decision or release approval.

## Output Format Options

- Default to Markdown plus `ATB-##` benchmark contracts; tables or JSON keep the same fields and verdicts.
- Respond in English unless the user explicitly requests another language.
- Verdicts: `COMPARABLE`, `PARTIAL`, `INCOMPARABLE`, `INCONCLUSIVE`.
- Comparability states: `PINNED`, `PARTIAL`, `UNPINNED`, with the deviation and impact boundary stated.

## How to Use

1. Read and follow `prompts/ai-test-generation-benchmarking.md`.
2. Fix the compared objects, generator versions, task set, dataset, metrics, judge, environment, budget, and time window.
3. Verify that tasks and data are pinned, metrics are reproducible, cost accounting is complete, and leakage checks were performed.
4. Assess generation quality, failure types, cost per valid test, and comparability separately; return the `ATB-##` verdict.
5. Review the benchmark and comparability only; do not run generators, call models, publish rankings, or make procurement conclusions.

## Reference Files

- Always read `prompts/ai-test-generation-benchmarking.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `scripts/` only when those directories exist and the task needs them; never assume missing assets.

## Domain Execution Essentials

1. **Pinned tasks:** task IDs, sources, versions or hashes, selection criteria, difficulty distribution, and held-out sets are fixed; swapping tasks breaks comparability.
2. **Dataset and oracle:** dataset commit, fixtures, expected artifacts, judge version, and acceptance thresholds must match; changing the oracle makes scores incomparable.
3. **Reproducible metrics:** define validity, executability, oracle preservation, defect detection, coverage, mutation score, false positives, and flakiness with explicit denominators.
4. **Complete cost:** count model calls, tokens, retries, infrastructure, and human review; use cost per valid or accepted test, never cost per generated test alone.
5. **Controlled comparability:** same task set, dataset, environment, model version, prompt budget, judge, and time window; any deviation is recorded and bounds the conclusion.
6. **Leakage and contamination:** check task/training-data overlap, seen examples, benchmark-specific tuning, and memorization signals; downgrade when leakage cannot be excluded.
7. **Failure taxonomy:** compile failure, run failure, wrong assertion, oracle drift, duplicate test, flaky test, and overfitting are counted separately.
8. **Verdict:** all tasks/data/metrics/judge pinned with sufficient evidence → `COMPARABLE`; bounded deviation → `PARTIAL`; mismatched critical definitions → `INCOMPARABLE`; insufficient evidence → `INCONCLUSIVE`.

## Core Constraints

- Perform a static benchmark review only; do not run generators, call models, download datasets, or execute generated tests.
- Never invent scores, costs, versions, task sets, leakage checks, or human-review conclusions.
- Generated counts, raw pass rates, or a single demo do not establish quality; invalid tests and retries count against cost.
- Mismatched task sets, datasets, metrics, or judges yield `INCOMPARABLE` or `PARTIAL`; never silently rank.
- No supplied task set, dataset, metric, or judge yields `INCONCLUSIVE`; `INCOMPARABLE` requires supplied but mutually inconsistent pinned definitions.
- Use masked material and least privilege for proprietary code, personal data, or credentials; never output plaintext secrets or real user data.
- A verdict is not a procurement decision, model rollout approval, or release authorization.

## Delivery Checklist

- [ ] Compared objects, generator versions, task set, dataset, metrics, judge, environment, and budget are fixed.
- [ ] Generation quality, failure types, cost accounting, comparability, and leakage checks each have evidence and a verdict.
- [ ] Unit cost is per valid or accepted test, with retries and human review included.
- [ ] Deviations, contamination risk, unverified items, and conclusion boundaries are listed.
- [ ] Benchmark review is not written as a ranking publication, procurement decision, or rollout approval.

## Common Pitfalls

- Comparing generated test counts or raw pass rates without checking validity and oracle preservation.
- Comparing scores directly across different task sets, dataset versions, or judges.
- Counting tokens only and ignoring retries, infrastructure, and human review.
- Skipping leakage checks and treating training-set hits or benchmark tuning as capability gains.
- Treating one demo or the best run as a stable benchmark.

## Best Practices

- Freeze the task set, dataset, metrics, and judge before comparing.
- Organize conclusions with a task → metric → denominator → cost → failure type → leakage matrix.
- Keep run manifests, version hashes, and raw artifact references for each compared object.
- Keep benchmark conclusions, selection recommendations, and procurement decisions as separate records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-test-generation-benchmarking.md](prompts/ai-test-generation-benchmarking.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
