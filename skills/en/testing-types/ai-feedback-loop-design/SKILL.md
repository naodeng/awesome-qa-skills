---
name: ai-feedback-loop-design
description: Use this skill when an AI product feedback loop must be designed or reviewed, covering signal capture, triage, fix ownership, verification, closure, latency, and feedback poisoning; triggers include ai feedback loop design, feedback triage design, AI 反馈闭环设计, and 反馈闭环评审.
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

# AI Feedback Loop Design

## When to Use

- You need to design a complete loop from feedback signal to fix, verification, and closure for an AI product or evaluation system.
- You need to decide whether a piece of feedback can enter the candidate area, become a regression sample, or become a golden label.
- You need to define signal capture, triage, fix, verification, closure, owners, and latency metrics.
- You need to catch feedback poisoning, unauthorized collection, unverified labels, stale open items, and runaway loop latency.

## Output Format Options

- Default to Markdown plus `AFL-##` feedback loop finding contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- Loop states: `CAPTURED`, `TRIAGED`, `FIXED`, `VERIFIED`, `CLOSED`; when unfinished use `OPEN`, `BLOCKED`, `STALE`.
- Use `NOT_RUN` when refusing unauthorized collection, labeling, training, or release requests; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/ai-feedback-loop-design.md`.
2. Fix the feedback sources, authorization, deduplication rules, labeling specification, versions, and available evidence.
3. Design capture, triage, fix, verification, and closure stage by stage, with an owner, latency target, and evidence per stage.
4. Return the `AFL-##` verdict, evidence, gaps, and minimum corrections; do not collect unauthorized data, auto-train, or claim effects.
5. Design or review the loop only; a loop state is not a model-effect conclusion or release approval.

## Reference Files

- Always read `prompts/ai-feedback-loop-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Signal capture:** sources include user feedback, support tickets, evaluation failures, production alerts, and telemetry; record sampling bias, duplicates, noise, authorization, masking, and version.
2. **Triage:** deduplication key, merge rules, severity, impact, reproducibility, and owning domain must be explicit; unverified feedback stays in the candidate area only.
3. **Fix:** every item entering fix has an owner, priority, change scope, dependencies, and rollback; a fix is not a closure.
4. **Verification:** use an independent oracle, control, reproduction steps, and regression samples; without verification evidence an item cannot be `VERIFIED` or `CLOSED`.
5. **Closure and review:** closure conditions, reviewer, reopen conditions, and duplicate-merge rules are explicit; report reopen rate, not only volume.
6. **Ownership and latency:** every stage has an owner and SLA; measure capture, triage, fix, verification, and closure latency, and escalate on breach.
7. **Feedback poisoning:** source authentication, source reputation, injected feedback, label contamination, and bulk spam must be isolated, evidenced, and escalated to human review.
8. **No overreach:** do not auto-train, collect unauthorized data, or edit labels; loop design is not an effect conclusion or release approval.

## Core Constraints

- Design or review the loop only; do not collect unauthorized data, auto-train or fine-tune, edit labels, or claim effects.
- Unverified feedback cannot become a golden label, training sample, or effect evidence; mark it as a candidate.
- Items without independent verification evidence cannot be marked `VERIFIED` or `CLOSED`.
- Feedback poisoning, unknown sources, malicious injection, and bulk spam must be isolated and escalated, never counted as improvement evidence.
- Missing sources, authorization, deduplication rules, labeling specification, or versions caps the result at `PARTIAL` or `INCONCLUSIVE`.
- Never invent feedback counts, latency, owners, SLAs, deduplication results, or verification evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Feedback sources, authorization, deduplication rules, labeling specification, and versions are fixed.
- [ ] Capture, triage, fix, verification, and closure stages have owners, SLAs, and evidence.
- [ ] Unverified feedback is not in golden labels or training data; items without verification are not `CLOSED`.
- [ ] Latency metrics, escalation, poisoning controls, privacy, and unauthorized collection are handled.
- [ ] The verdict matches evidence, and loop state is not written as a model-effect conclusion.

## Common Pitfalls

- Treating collected feedback as a completed loop.
- Promoting an unverified complaint directly to a golden label or training data.
- Closing an item when the fix lands, without independent verification and regression samples.
- Counting feedback volume without latency and open-item aging.
- Writing "closed" as "model quality improved".

## Best Practices

- Drive the design with a source → triage → fix → verification → closure table and per-stage owner/SLA.
- Keep source, version, authorization, deduplication key, and evidence references for every item.
- Sample closed items periodically; track reopen rate and latency distribution to find loop bottlenecks.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-feedback-loop-design.md](prompts/ai-feedback-loop-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
