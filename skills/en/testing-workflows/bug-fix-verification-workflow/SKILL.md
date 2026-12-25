---
name: bug-fix-verification-workflow
description: Use this skill when coordinating the full bug fix verification workflow from preparation through evidence review and handoff; triggers include 缺陷修复验证流程 and bug-fix-verification-workflow.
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

# Bug fix verification workflow

## When to use

Coordinate preparation, specialist verification, evidence review and handoff. Use specialist Skills for individual technical analyses.

## Workflow

1. Anchor original reproduction and root cause — Record source, owner, status, gaps and next action.
2. Design original and adjacent counterexamples — Record source, owner, status, gaps and next action.
3. Compare patched build with identical inputs — Record source, owner, status, gaps and next action.
4. Review regression cases — Record source, owner, status, gaps and next action.
5. Recommend closure reopening or blocking — Record source, owner, status, gaps and next action.

## Constraints

Separate plans from execution evidence. Use UNKNOWN for missing run records and NOT_RUN for explicitly unexecuted work. Honor existing user authorization and seek approval only for operations outside it. Unconfirmed host installation is UNKNOWN; do not claim another Skill ran. Input or build changes invalidate checkpoints as STALE; never silently replay side effects.

## Progressive loading

Read before coordinating [prompt](prompts/bug-fix-verification-workflow.md). Read the stage checklist when needed in [scenario guide](references/scenario-guide.md).

## Delivery checks

Check input versions, stage states, handoff evidence, untested scope, owners and stopping conditions.

## Common mistakes

Do not treat plans as execution, hide stage failures behind aggregate passes, close defects automatically or approve a release.
