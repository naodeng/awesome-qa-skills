---
name: quality-friction-analysis
description: Use this skill when analyzing friction across software delivery, distinguishing waste from useful quality controls, or investigating AI verification overhead; triggers include 质量工程阻力、交付阻力、quality friction, delivery friction, constructive friction.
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

# Quality Engineering Friction Analysis

## When to use

- Delivery delays, testing queues or repeated rework with unclear causes.
- Reviewing quality controls, approval overhead or AI verification costs.
- Not for simple test generation or release authorization.

## Workflow

1. Read and follow `prompts/quality-friction-analysis.md`.
2. Establish scope, observation window, evidence and gaps from the supplied context; a bounded first pass is useful without metrics.
3. Scan requirements, process, people and culture, resources, technology and architecture, tooling, environment and AI; deepen only relevant dimensions.
4. Classify friction as unnecessary, constructive, mixed, constrained or unknown; separate facts from causal hypotheses.
5. Recommend prioritized actions, owner roles, quality guardrails and validation methods; default to Markdown.

## Core constraints

- Never invent data, causes or execution results. Waiting is not necessarily waste or labor time.
- Do not remove mandatory safety, compliance or quality controls based on duration; authorized owners decide high-risk changes.
- Faster AI generation alone is not proven benefit; check quality equivalence and downstream load.
- Read-only by default; no automatic installation, invocation of other skills or project changes.

## Load on demand

- Read `output-formats.md` for a structured report; answer simple requests directly.
- Read `evals/eval.yaml` and cases only for evaluation.

## Delivery checklist

- [ ] Separate facts, hypotheses, unknowns and sources.
- [ ] Priorities include owner roles, validation metrics and close conditions.
- [ ] Preserve mandatory controls, check friction transfer and never claim unperformed validation.

## Common pitfalls

- Busy QA is not proof of a bottleneck; the eight dimensions are not a maturity score; do not rank individuals.
