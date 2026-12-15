---
name: evaluation-strategy-design
description: Use this skill when you must design a risk-proportionate evaluation strategy that selects deterministic assertions, model evaluation, and human review under a fixed budget and baseline; triggers include evaluation strategy design, risk-based evaluation layering, 评估策略设计, and 分层评估设计.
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

# Evaluation Strategy Design

## When to Use

- You must decide what evidence to collect, how much of it, and when to stop for an agent, model capability, or business workflow.
- The task includes high-risk permission operations (authorization, deletion, release, money movement, privacy access) and needs deterministic evidence rather than subjective scoring.
- Goals, budget, and baseline exist but must be combined into an executable layered strategy with stop conditions.
- You need to catch designs that stack metrics without matching risk, set an unaffordable budget, or plan conclusions with no baseline.
- You need to keep strategy design separate from evaluation execution and release approval.

## Output Format Options

- Default to Markdown plus `EVS-##` evaluation strategy findings contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- For layer-by-layer presentation, use a risk layer → evidence type → threshold → stop condition → owner table.

## How to Use

1. Read and follow `prompts/evaluation-strategy-design.md`.
2. Fix task risk, evaluation goal, failure cost, budget (time/cost/samples), and the existing baseline with its version.
3. Select deterministic assertions, model evaluation, and human review per risk layer, with thresholds, sampling, stop, and escalation conditions.
4. Return the `EVS-##` contract, gaps, and minimum corrections; do not run evaluation, edit the target, or approve release.
5. Design the strategy only; do not replace evaluation execution, outcome judgment, or release approval.

## Reference Files

- Always read `prompts/evaluation-strategy-design.md`.
- For evaluation examples, read `evals/eval.yaml` and the cases under `evals/cases/`.

## Domain Execution Essentials

1. **Risk sets evidence strength:** high-risk permission, deletion, release, money, and privacy operations need deterministic assertions or reviewable objective evidence; subjective scoring cannot be the only gate.
2. **Three layers:** deterministic assertions (contracts, state diffs, permission boundaries, audit logs), model evaluation (rubric, calibration, abstention), and human review (full or sampled) have distinct conditions and cannot substitute for each other.
3. **Low-risk may sample:** low-risk summary, rewrite, or suggestion tasks may sample human review, but the sampling frame, ratio, reviewer qualification, and full-review trigger must be explicit.
4. **Affordable budget:** give time, cost, and sample caps; when the budget is short, state the degraded plan, residual risk, and what a Human must accept.
5. **Comparable baseline:** fix baseline version, metric definitions, environment, and dataset split; without a baseline, declare "no baseline available" and never invent regression or improvement claims.
6. **Stop conditions:** safety stop (high-risk failure stops immediately), quality stop (threshold reached or budget exhausted), and escalation (Human decision) must be executable.
7. **No overreach:** strategy review is not evaluation execution, outcome pass, or release approval.

## Core Constraints

- Design the strategy only; do not run evaluation, edit the target, or approve release or risk acceptance.
- High-risk permission operations must not rely on subjective scoring alone; reject such a design as `UNSOUND`.
- Never invent baselines, budgets, samples, metrics, evaluation results, or human scores.
- Missing task risk, evaluation goal, budget, or baseline is `INCONCLUSIVE`, not a default pass.
- For production, privacy, or security work, design under least privilege, isolation, and masking.

## Delivery Checklist

- [ ] Task risk, evaluation goal, failure cost, budget, and baseline version are fixed and missing items are listed.
- [ ] The layered strategy covers deterministic assertions, model evaluation, and human review with applicability conditions.
- [ ] High-risk permission operations have deterministic evidence and stop conditions; no subjective-only gate.
- [ ] Low-risk tasks state the sampling ratio, reviewer, and full-review trigger.
- [ ] Budget, sample size, thresholds, stop, and escalation conditions are executable and consistent.
- [ ] The verdict matches the evidence, with gaps and minimum corrections.
- [ ] The strategy is not written as an evaluation result, execution authorization, or release approval.

## Common Pitfalls

- Using "a human thought it looked fine" as the only evidence for a high-risk permission operation.
- Stacking metrics without stating evidence type, threshold, and stop condition per layer.
- Ignoring budget and sample size, so the strategy cannot run without fabrication.
- Treating "no baseline" as a default pass, or treating strategy design as release approval.
- Replacing deterministic checks such as permission boundaries and state diffs with model scores.

## Best Practices

- Drive layering with a risk → evidence type → threshold → stop condition → owner matrix.
- Use deterministic assertions plus a second reviewer or reviewable evidence for high-risk actions; subjective scores are supplementary only.
- Sample low-risk summaries by strata and record the sampling frame, review ratio, and disagreement arbitration.
- Record strategy version, input versions, and baseline version in the contract for replay and audit.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-strategy-design.md](prompts/evaluation-strategy-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
