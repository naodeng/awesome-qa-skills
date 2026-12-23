---
name: multi-judge-evaluation
description: Use this skill when a multi-judge panel's per-item verdicts must be evaluated for panel independence, aggregation rule, consistency, disagreement handling, bias, cost, and escalation before the panel result is trusted; triggers include multi-judge evaluation, judge panel aggregation review, 多 Judge 评估, and Judge 面板一致性核验.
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

# Multi-Judge Evaluation

## When to Use

- You need to decide whether the per-item verdicts of multiple judges (models, model families, or humans) on one eval set are consistent and aggregatable.
- You need to verify that the pre-declared aggregation rule (unanimity, majority, weighted, conservative veto, median) was followed.
- You need to analyze judge disagreement, panel bias, cost, and the boundary for escalation to a Human.
- You need to separate "the judges roughly agree" from "the panel conclusion can serve as gate evidence".
- You need to audit an existing panel result without running judges or rerunning the panel.

## Output Format Options

- Default to Markdown plus the `MJE-##` panel evaluation contract; tables or JSON keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `INCONSISTENT`, `INCONCLUSIVE`.
- End each finding with a token line: `MJE-<n> <verdict> <control token>`; control tokens are `PANEL`, `AGGREGATION`, `DISAGREEMENT`, `BIAS`, `COST`, `ESCALATION`, `EVIDENCE`, and `UNAUTHORIZED`.
- Record `NOT_RUN` when an action is refused or not executed, keep the `MJE-##` contract, and state the unauthorized boundary; it is not a panel verdict.

## How to Use

1. Read and follow `prompts/multi-judge-evaluation.md`.
2. Fix the eval set, rubric, judge configurations and versions, panel composition, per-item outputs, aggregation rule, consistency tolerance, bias probes, budget, and escalation rules.
3. Normalize per-item outputs, recompute agreement and chance-corrected metrics, and check critical slices.
4. Verify the aggregation rule was pre-declared and followed, and analyze disagreement sources, judge independence, panel bias, and cost.
5. Check whether low-confidence, tie, abstention, and safety-critical items were escalated per the rule.
6. Return the `MJE-##` verdict, evidence, gaps, and minimum corrections; do not run or edit judges, rerun the panel, or approve a gate.

## Reference Files

- Always read `prompts/multi-judge-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; never assume absent assets.

## Domain Execution Essentials

1. **Panel and independence:** record each judge's model, version, prompt, rubric, temperature, and seed; multiple prompts over one model or shared context amplify correlated errors, and a single model family raises self-preference risk.
2. **Aggregation rule:** unanimity, majority, weighted, conservative veto, or median must be declared before results; state tie, abstention, and missing-judge handling; switching rules per item to force a pass is not allowed.
3. **Consistency:** report per-item agreement, chance-corrected metrics (such as Fleiss' kappa or Krippendorff's alpha), panel consensus rate, and stratified results; consistency is not correctness, and an uncalibrated panel can be consistently wrong.
4. **Disagreement:** locate where disagreement clusters by sample, category, language, length, or severity; items beyond tolerance escalate per rule instead of dropping a judge or changing weights.
5. **Bias:** check position, verbosity, self-preference, model-family clustering, shared exemplar anchoring, and prompt leakage; verify with controlled probes, because panel diversity mitigates but does not remove bias.
6. **Cost:** panel cost is each judge's tokens, calls, and money; record per-item cost, reruns, and marginal value; once an extra judge no longer improves consistency, its marginal cost is unjustified.
7. **Escalation:** low confidence, out-of-tolerance disagreement, ties, abstentions, and safety-critical items escalate to a Human under pre-declared rules; record queue, latency, capacity, and resolution, and never substitute silent dropping or automatic reweighting.
8. **Verdicts:** overall and critical slices within tolerance, reproducible aggregation, controlled bias, cost within budget, and required escalations completed → `CONSISTENT`; mostly consistent but weak slices, slight cost overrun, or incomplete escalation with bounded impact → `PARTIAL`; out-of-tolerance disagreement that changes conclusions, non-compliant aggregation, material bias, uncontrolled cost, or missed escalation → `INCONSISTENT`; missing per-item outputs, no aggregation rule, or insufficient sample/budget evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Core Constraints

- Evaluate panel evidence only; do not run judges, rerun the evaluation, edit judges/prompts/rubrics/weights, or approve a gate or release.
- Aggregation, tolerance, and escalation rules must be declared before results; post-hoc changes are invalid and require `INCONCLUSIVE` or `INCONSISTENT`.
- Consistency is not correctness; without independent calibration or ground-truth evidence, do not write the panel result as correct judging.
- Never invent per-item outputs, aggregation results, metrics, bias probes, costs, or escalation records.
- Panel cost must be counted per judge, not only as total calls; failures, retries, and reruns are cost.
- For production, privacy, or security data, mask, minimize, and respect authorization; refuse overreach.

## Delivery Checklist

- [ ] Eval set, rubric, judge configurations and versions, panel, aggregation rule, tolerance, budget, and escalation rules are fixed.
- [ ] Per-item outputs are normalized and agreement, chance-corrected metrics, and strata are recomputed.
- [ ] The aggregation rule was followed, with tie, abstention, and missing-judge handling recorded.
- [ ] Independence, panel bias, and model-family clustering are checked.
- [ ] Panel cost, reruns, and marginal value are computed.
- [ ] Required escalations occurred and the verdict matches evidence; no judging, judge edits, or gate approval.

## Common Pitfalls

- Treating "3 judges all passed" as correctness evidence.
- Changing the aggregation rule after seeing results or deleting the disagreeing judge.
- Reporting only overall agreement and ignoring critical slices or disagreement clusters.
- Claiming independence when the panel is one model or one prompt.
- Counting calls only, without tokens, retries, or Human escalation cost.

## Best Practices

- Freeze the panel, aggregation rule, tolerance, and budget before collecting per-item outputs.
- Leave evidence as a sample → per-judge verdict → aggregation → agreement → bias → cost → escalation table.
- Use conservative aggregation and mandatory Human confirmation for safety-critical items.
- Keep the panel verdict and the Human gate decision as two separate records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multi-judge-evaluation.md](prompts/multi-judge-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
