---
name: ai-production-monitoring-design
description: Use this skill when an AI feature needs a production monitoring design covering quality, safety, drift, cost, and latency signals, with alert thresholds, sampling, ownership, and rollback/escalation paths; triggers include AI production monitoring design, LLM monitoring plan, AI 生产监控设计, and 生产监控方案.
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

# AI Production Monitoring Design

## When to Use

- An AI feature is live or about to launch and needs a production monitoring design across quality, safety, drift, cost, and latency signals.
- Alert thresholds, windows, minimum sample sizes, severity, routing, and on-call ownership must be defined, not just a list of metric names.
- Sampling and stratification must be designed so rare harmful events and critical paths are not sampled away.
- Rollback, degradation, escalation paths, and decision authority must be explicit and reviewable.
- You have a metric list but no baseline, threshold rationale, ownership, or rollback trigger, so the honest verdict is `PARTIAL`, `UNSOUND`, or `INCONCLUSIVE`.

## Output Format Options

- Default to Markdown plus `APM-##` production monitoring findings contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- Design only: do not connect monitoring, configure alerts, or execute rollback; when asked to overreach, output `NOT_RUN` and the authorization boundary, keep the contract, and use `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/ai-production-monitoring-design.md`.
2. Fix the feature scope, quality and safety objectives, traffic profile, model and prompt versions, data sources, privacy constraints, and decision authority.
3. Design signals, thresholds, sampling, alerting, ownership, and rollback/escalation for quality, safety, drift, cost, and latency.
4. Return the `APM-##` verdict, evidence, gaps, and minimum corrections; do not connect, configure, or launch.
5. Design monitoring only; do not replace release approval, incident command, or governance conclusions.

## Reference Files

- Always read `prompts/ai-production-monitoring-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Five signal classes:** quality (eval or review pass rate, user feedback, refusal rate, structured-output failure rate), safety (block rate, violation attempts, injection detections, blocked overreach), drift (input distribution, intent and topic, retrieval corpus, model/prompt/embedding version changes), cost (per-request and per-successful-task cost, token percentiles, retry overhead, budget burn), latency (TTFT, total latency, queueing, tool timeouts).
2. **Thresholds:** each threshold states a baseline, statistical window, minimum sample, warn/critical severity, hysteresis, and cooldown; it must fire on anomalies and distinguish normal variation instead of using absolute thresholds without denominators.
3. **Sampling:** state the sampling rate, stratum dimensions (risk tier, critical path, language, tenant), and retained denominators; safety and high-value events use full event-level capture or an independent audit channel and are never lost to sampling.
4. **Ownership:** every signal and alert has an owner, an on-call rotation, an escalation path, and decision authority; an unowned alert is a design defect.
5. **Rollback and escalation:** define the rollback or degradation action, kill switch, version rollback target, notification audience, and post-incident review trigger for quality, safety, and cost breaches.
6. **Boundary:** a design is not live monitoring; without real traffic, baselines, or data sources mark `INCONCLUSIVE` and never invent metric values.

## Core Constraints

- Design only; do not connect monitoring systems, configure alerts, execute rollback, or change production configuration.
- Never invent metric values, baselines, threshold rationale, traffic volume, or owners.
- Missing safety signals, rollback triggers, or ownership → `UNSOUND`; fixable gaps → `PARTIAL`; insufficient evidence → `INCONCLUSIVE`.
- Logs, sampling, and alert content must be masked and minimized; never record real user sensitive data.

## Delivery Checklist

- [ ] Scope, objectives, traffic profile, versions, data sources, privacy constraints, and authority are fixed.
- [ ] All five signal classes have definitions, thresholds, windows, sampling, ownership, rollback/escalation, and evidence.
- [ ] Thresholds have baselines and minimum samples, can fire, and can distinguish noise without denominator-free claims.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] The design is not written as live monitoring, an incident conclusion, or release approval.

## Common Pitfalls

- Listing metric names without thresholds, windows, or minimum samples.
- Sampling away rare safety events while claiming coverage.
- Alerts without an owner or escalation path.
- Monitoring without rollback triggers, so detection cannot stop harm.
- Inferring a production baseline from one demo traffic run.

## Best Practices

- Design each chain as signal → metric → threshold → alert → owner → rollback, with evidence at each step.
- Bind safety and quality thresholds to concrete rollback or degradation actions, not notification alone.
- Validate thresholds and alert noise on shadow or low-volume traffic before full rollout.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-production-monitoring-design.md](prompts/ai-production-monitoring-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
