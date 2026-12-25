---
name: skill-prose-trim
description: Use this skill when auditing or trimming process residue from Skills, Prompts, comments, or docs; triggers include process prose cleanup, review residue, and current-state rewriting.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "skill-engineering"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Process Prose Trimming

Use this Skill to remove text that cannot be understood from the repository's current state, while preserving contracts and durable facts.

## Workflow

1. Confirm file scope, language pairs, and edit permission.
2. Classify each passage as current fact, contract, history, reasoning transcript, or review dialogue.
3. Delete pure process residue and restate durable facts in present tense.
4. Preserve negative guarantees, measured bounds, formal references, archives, and fixture fidelity.

## Constraints

- Never turn an assumption into a shipped capability.
- Do not edit generated files, sealed archives, or recorded fixtures without explicit authorization.
- Keep bilingual meaning aligned.

Read `prompts/skill-prose-trim.md` before producing output.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/skill-prose-trim.md](prompts/skill-prose-trim.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.

## Edit decisions

For unique rules, version conflicts or bilingual differences, read [edit decisions and verification](references/edit-decisions.md).
