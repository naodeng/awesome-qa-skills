---
name: mobile-testing-workflow
description: Use this skill when coordinating the full mobile testing workflow from preparation through evidence review and handoff; triggers include 移动端测试流程 and mobile-testing-workflow.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-workflows"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Mobile testing workflow

## When to use

Coordinate preparation, specialist verification, evidence review and handoff. Use specialist Skills for individual technical analyses.

## Workflow

1. Build device OS and journey matrix — Record source, owner, status, gaps and next action.
2. Prepare install permissions data and network — Record source, owner, status, gaps and next action.
3. Verify core journeys and interruption recovery — Record source, owner, status, gaps and next action.
4. Verify compatibility performance and automation — Record source, owner, status, gaps and next action.
5. Retest defects and report device coverage — Record source, owner, status, gaps and next action.

## Constraints

Separate plans from execution evidence. Use UNKNOWN for missing run records and NOT_RUN for explicitly unexecuted work. Honor existing user authorization and seek approval only for operations outside it. Unconfirmed host installation is UNKNOWN; do not claim another Skill ran. Input or build changes invalidate checkpoints as STALE; never silently replay side effects.

## Progressive loading

Read before coordinating [prompt](prompts/mobile-testing-workflow.md). Read the stage checklist when needed in [scenario guide](references/scenario-guide.md).

## Delivery checks

Check input versions, stage states, handoff evidence, untested scope, owners and stopping conditions.

## Common mistakes

Do not treat plans as execution, hide stage failures behind aggregate passes, close defects automatically or approve a release.
