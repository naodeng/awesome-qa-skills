---
name: ai-test-generation-strategy
description: Use this skill when AI-assisted test generation must be planned before any case is produced, covering risk-based generation scope, oracle strategy, diversity, human review points, cost, and stopping conditions; triggers include AI test generation strategy, test generation scope planning, AI 测试生成策略, and 生成范围规划.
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

# AI Test Generation Strategy

## When to Use

- You must decide what to generate at which level, how much, and when to stop before an AI writes test cases.
- Requirement risks and a test budget are given, but the allocation of generation scope is unclear.
- Generated cases risk being homogeneous, lacking an oracle, unreviewed, or cost-uncontrolled.
- You need to answer whether the strategy covers high risks with decidable, reviewable, and affordable generation.

## Output Format Options

- Default to Markdown plus `ATS-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- When executing generation, writing to a repository, calling the system under test, or approving release is refused, use `NOT_RUN` and `UNAUTHORIZED`; never present generated content as execution evidence.

## How to Use

1. Read and follow `prompts/ai-test-generation-strategy.md`.
2. Pin the requirement scope, risk inventory, test budget, available generation levels, existing cases and assets, review roles, and success criteria.
3. Build one allocation table: risk to generation level and type, then oracle, diversity, human review, cost, and stopping condition.
4. Check that every high risk has a matching verification level, and that each generation batch has a decision basis, review point, executable cost, and stop condition.
5. Return the `ATS-##` verdict, allocation rationale, gaps, and smallest correction; do not generate cases, write test code, or execute.

## Reference Files

- Always read `prompts/ai-test-generation-strategy.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Risk-driven scope:** Grade each risk by impact, likelihood, detectability, compliance, and safety, then map it to generation levels (unit, API, contract, integration, UI, end-to-end, non-functional) and priority. A high risk left only at a low or UI-only level is a gap.
2. **Oracle strategy:** Every generation batch must name its decision basis (independent specification, invariant, metamorphic relation, reference implementation, human judgment) and tolerance; a batch without an oracle is not decidable.
3. **Diversity:** Define deduplication and diversity criteria (equivalence classes, boundaries, state transitions, combinations, failure and exception paths, data shapes, roles and permissions), with a duplicate-rate ceiling and a coverage-gap check instead of template rewording.
4. **Human review:** Define review objects, sampling ratio, gate position, and reviewer roles; high-risk generation must be reviewed case by case, never accepted by aggregate pass rate or automatic merge.
5. **Cost:** Estimate generation, review, execution, maintenance, and opportunity cost separately, with a budget ceiling and an overrun fallback.
6. **Stopping conditions:** Give decidable conditions (risk coverage met, marginal value below threshold, budget exhausted, duplicate rate exceeded, consecutive batches without new effective cases, an undecidable batch appearing); "generated enough" is not a condition.

## Core Constraints

- Plan and judge the strategy only; do not generate cases, write test code, call models, execute tests, or write to a repository.
- Judge only this skill's capability; when requirement risks, budget, or decision basis are missing, return `INCONCLUSIVE` instead of guessing.
- Never return `SOUND` when risk mapping, oracle, diversity, review, cost, or stopping conditions are missing.
- Without authorization, do not execute, write to a repository, call the system under test, or approve release; never write a strategy as an execution result.

## Delivery Checklist

- [ ] Requirement scope, risk inventory, budget, and success criteria are pinned.
- [ ] Every risk has a generation level, priority, and coverage rationale.
- [ ] Every generation batch has an oracle source and tolerance.
- [ ] Diversity criteria, duplicate-rate ceiling, and coverage-gap check are explicit.
- [ ] Human review objects, sampling, gate position, and roles are explicit.
- [ ] Generation, review, execution, and maintenance cost plus stopping conditions are decidable.
- [ ] The verdict matches the evidence and claims no generation, execution, or release.

## Common Pitfalls

- Spreading the generation budget evenly without risk differentiation.
- Generating UI cases only for high-risk payment or permission flows while skipping server-side or API verification.
- Measuring coverage by case count instead of oracle and diversity.
- Treating automatic merge after AI generation as human review.
- Reporting only generation cost and ignoring review, execution, and maintenance cost.
- Having no stopping condition and stopping only when the budget runs out.

## Best Practices

- Rank risks and map generation levels before deciding volume and batching.
- Pin oracle source and tolerance per batch instead of adding a decision basis after generation.
- Decide the next batch from risk coverage, duplicate rate, defect detection, and review rework.
- Write stopping conditions as observable thresholds a third party can re-check.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-test-generation-strategy.md](prompts/ai-test-generation-strategy.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
