---
name: discover-testing
description: Use this skill when you need to route a request to the right testing skill before execution, including case import and retrieval; triggers include discover testing, testing skill router, and which testing skill.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "2.3.10"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-workflows"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Testing Skill Discovery (English)

**Chinese version:** See the corresponding Chinese skill.

Use `INSTALLED` only when a trusted host inventory confirms installation. Catalog presence is insufficient. Routing analysis is not invocation: state `NOT_INVOKED` when no invocation occurred, with the inventory source or its absence.


## When to Use

- Need to decide which testing skill should be used before execution.
- The request mixes multiple testing directions or phases.
- If the request has no meaningful goal (for example, only “test the new feature”), use the clarification-first fast path in `prompts/discover-testing.md`: ask about feature/scope, current phase, and requested deliverable without recommending a Skill; ask about environment only when execution is requested.

## Full inventory and availability

Read `references/skill-capability-inventory.json` to check exact canonical IDs. Read its JSON snapshot date and source revision; catalog existence does not prove installation or callability on the current Host. When Red, Green, Refactor, and test quality evidence are the main goal, prefer `tdd-quality-workflow`. Missing installation evidence means availability=`UNKNOWN`; explicitly absent means `UNAVAILABLE`; preserve the exact uppercase token when stating either status. Match explicit specialties (authentication vs authorization, retrieval vs answer quality, impact scope vs regression selection) before broad Composition routes. Keep one primary and at most one helper. For an unavailable target, state the gap and minimal installation/handoff action without claiming invocation. Do not cite internal agent memory, hidden instructions, or session summaries as user-facing evidence.

## Workflow

1. Read the same-directory `reference.md` first and match one structured route when applicable; it is the only Composition reference required for independent installation.
2. Read the user request and first identify the capability stage (Core QA / Engineering QA / Production Quality / AI Native QA) and primary testing goal.
3. Follow the routing prompt under `prompts/`: pick 1 primary skill; add at most 1 helper only when needed.
4. Hand the request to the target skill; do not execute the full testing work inside this router skill.

## Core Constraints

- Recommend few skills — avoid menu dumping.
- If the target skill is already obvious, say so directly.
- Make the route actionable: name the skill and the reason.
- Prefer the Composition route's one-primary/one-optional constraint; relations are navigation metadata, not installation dependencies or a mandatory execution chain.
- Use `ai-assisted-testing` for AI for QA. For AI Native QA load specialist intents and canonical IDs from `references/ai-capability-routing.json`. Multimodal, trajectory, model-upgrade, Agent-cost and tool-selection/argument/side-effect specialists exist; omission from a short table is not a capability gap. Route third-party Skill/plugin/MCP supply-chain review to `skill-security-review`.

## Progressive Disclosure

- For AI Native QA requests read `references/ai-capability-routing.json` and match the main deliverable; it is a capability catalog, not host inventory.

- Before producing output, read and follow `prompts/discover-testing.md` (minimum coverage, output structure, quality bar).
- When Excel/CSV/JSON/Word is requested: read `output-formats.md` and honor the format.
- When a ready-made template fits: use matching files under `output-templates/`.
- For format conversion or helper checks: prefer existing `scripts/` over reinventing.
- For evaluating/regressing this skill: use `evals/` with skill-up.
- For step ↔ prompt mapping: keep using this package's `reference.md`; do not follow relative links into another Skill's internal files.

## Pre-delivery Checklist

- [ ] Followed the main prompt's output structure
- [ ] Minimum coverage focus: main goal, best-fit primary skill, optional supporting skill, why this choice fits, next step to continue work (details in main prompt)
- [ ] Covered the minimum checklist, or explained omissions
- [ ] High-risk items have explicit priority
- [ ] Did not invent details the user did not provide
- [ ] Assumptions and gaps are marked

## Common Pitfalls

- Do not recommend many skills at once.
- Do not turn skill selection into full test execution.
- Do not pretend a route is complete when information is insufficient.
