<div align="right"><a href="./SKILL_AUTHORING.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill Authoring Guide

This guide adapts skill-up and Agent Skills practices to this QA Skill repository. Skills must be measurable, reproducible, independently installable, and evolvable.

## Quality Goals

1. **Accurate triggering:** `description` loads the Skill for the right user intent.
2. **Efficient context:** `SKILL.md` contains only recurring constraints; depth loads on demand.
3. **Stable output:** the primary prompt defines minimum coverage, output order, and quality gates.
4. **Evaluability:** every Skill maintains skill-up regression cases.

## `SKILL.md`

Minimum frontmatter:

```yaml
---
name: skill-name
description: Use this skill when ...; triggers include 中文触发词 and English triggers.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---
```

- `name` uses lowercase letters, digits, and hyphens and matches the directory and `agents/openai.yaml` key.
- `description` uses `Use this skill when...`, states what and when, includes trigger phrases, and stays below 1024 characters.
- `license` is the Skill's SPDX identifier; the repository default is `PolyForm-Noncommercial-1.0.0`. `metadata.license-url` links to its terms so a separately copied Skill can still find them. Preserve and verify separate license declarations for examples.
- `metadata.version` is an independent semantic version. Every new Skill must start at `1.0.0`. For existing Skills, `1.0.0` is the baseline when metadata was introduced, not a claim about their first historical release or the repository release version.
- **Every Skill package change must increment its version and include an update note.** This applies to `SKILL.md`, Prompts, references, examples, scripts, Evals/fixtures, metadata, and package READMEs. Eval-, fixture-, or documentation-only changes still require at least a patch increment. Use a major increment for incompatible contract changes, minor for backward-compatible capability additions, and patch for compatible fixes.
- For every new or modified Skill, record the initial version or update in the bilingual [Skill version history](../docs/governance/SKILL_VERSION_HISTORY_EN.md) / [Chinese version history](../docs/governance/SKILL_VERSION_HISTORY.md), including canonical name, previous/current version, and a concise change summary. Chinese and English are independent installable packages; bilingual changes should increment both together and keep the notes aligned.
- `metadata.compatibility` is a string; use `""` when no compatibility information has been declared. It is custom metadata and does not prove compatibility testing. For specific environment requirements, use the Agent Skills specification's separate top-level `compatibility` field.
- `metadata.author` credits the project contributors collectively; `source` points to the source repository; `language` matches the language directory (`zh-CN` or `en`); and `category` matches the physical category directory. These are repository-specific string metadata and clients may ignore them.
- Add top-level `compatibility` only for actual environment requirements. Do not add dates or pre-approved tool permissions merely to fill fields; `allowed-tools` is experimental and should be used only when explicitly needed and applicable.
- Write for user intent rather than internal implementation.
- Test neighboring negative intents so descriptions do not over-trigger.

### `agents/openai.yaml`

- `interface.default_prompt` follows the package language: English for `skills/en/` and Simplified Chinese for `skills/zh/`. Preserve the English canonical Skill name and necessary technical tokens.
- Keep EN/ZH default prompts aligned in task goal, scope, and key constraints. Localize against the paired Skill's capability description; do not mechanically replace the opening phrase or copy the English short description.

Recommended body:

1. When to use
2. Execution flow
3. Core constraints
4. Progressive disclosure
5. Pre-delivery checklist
6. Domain-specific pitfalls

Keep `SKILL.md` under roughly 500 lines and usually much shorter.

## Relationship to `prompts/`

- `prompts/` remains the complete execution specification.
- `SKILL.md` summarizes the recurring constraints and says exactly when to load prompts, references, examples, scripts, or format guidance.
- Move long examples, troubleshooting, and deep rules to progressive-disclosure files.
- Do not make `SKILL.md` an empty pointer to the prompt.

## Evaluations

Required structure:

```text
<skill>/
  SKILL.md
  prompts/
  evals/
    eval.yaml
    cases/
      basic-success.yaml
      edge-incomplete-input.yaml
      edge-risk-priority.yaml
```

- Start with three realistic cases: success, incomplete context, and scope/risk boundary.
- Prefer rule-based judges for stable structure assertions.
- Use script judges for executable artifacts and agent judges sparingly for semantic grading.
- Match the case language to the Skill language.
- Do not weaken reasonable assertions merely to pass the eval.
- Quote YAML titles containing colons.
- Incomplete-input cases should assert assumptions and open questions without becoming brittle about synonyms.

Scaffold and validate:

```bash
curl -fsSL https://raw.githubusercontent.com/alibaba/skill-up/v0.12.0/install.sh | SKILL_UP_VERSION=0.12.0 bash
python3 scripts/scaffold_skill_evals.py --skill skills/en/testing-types/functional-testing
bash scripts/validate_skill_evals.sh
bash scripts/run_skill_eval.sh skills/en/testing-types/functional-testing/evals/eval.yaml \
  --include-case-name "basic-success"
```

Always write raw eval artifacts outside the Skill package, under `.skill-up-workspaces/<skill>-workspace/`, and do not commit those raw runs. When a delivery or governance record explicitly requires it, curated and sanitized evidence with source, time, version, and input-fingerprint provenance may be committed under `docs/governance/eval-runs/`; do not copy raw workspace output there wholesale.

## AI Skill Effect and Bilingual Comparisons

To claim that a Skill improves outcomes, run a no-skill baseline and a Skill-enabled candidate on the same task, equivalent input, data/fixture, engine, exact model version, and sampling parameters. Record model/prompt/dataset versions, run IDs, sample counts, result references, cost, and execution state for both groups. Compare only against the project's behavioral oracle; output length or heading matches are not quality evidence.

To assess Chinese/English Skill parity, run the corresponding language Skill on semantically equivalent inputs for the same evaluation target. Compare required behavior, risk boundaries, evidence states, and failure classes; outputs need not be word-for-word identical. If the baseline or either language lacks actual run evidence, mark the comparison `NOT_RUN`/`UNKNOWN` and make no benefit or parity claim. YAML validation, static checks, and fixture presence establish structure only, not behavior.

## Distribution Compatibility

This repository follows a compatible-not-coupled model: the `skills` CLI is the distribution layer, `skill-up` is the evaluation layer, and each Skill must remain directly copyable or usable by another compatible consumer. See the [Skills CLI integration guide](../docs/integrations/SKILLS_CLI_INTEGRATION_EN.md) for the pinned version, commands, and evidence boundary.

- A leaf Skill directory, the `SKILL.md` frontmatter `name`, and the CLI `--skill` ID must be identical.
- A new Skill must be discoverable from the repository-level entry point; do not rely on hidden leaf URLs or undocumented aliases.
- A leaf Skill must be independently installable or copyable, with a self-contained `SKILL.md`, prompts, metadata, and required resources.
- EN and ZH may share a canonical name, but both languages must keep the same ID; names must be unique within each language, and one target should use one language by default.
- `description` is both trigger guidance and discovery metadata: state capability, trigger intent, and QA differentiation instead of only naming a feature.
- Relative links in `SKILL.md`, prompts, examples, references, and scripts must resolve within a standalone copy of the current language package, including links to prompts. Installation must not implicitly execute scripts.
- Before submitting, run `bash scripts/check_skills_quality.sh` and `bash scripts/check_skills_cli_compatibility.sh`.

After creating or substantially changing a Skill, also run that Skill's `skill-up` eval; the compatibility gate does not replace behavioral evaluation.

## Metadata

Every Skill includes `agents/openai.yaml`:

```yaml
version: 1
metadata:
  key: "skill-name"
interface:
  display_name: "..."
  short_description: "..."
  default_prompt: "Use the skill-name skill ..."
policy:
  allow_implicit_invocation: true
```

The metadata key, frontmatter name, and directory must match.

## Prohibited Patterns

- Real tokens, passwords, cookies, private keys, or personal data in examples.
- Markdown links from one Skill package to another Skill's internal files.
- Unnecessary copies of shared resources in many packages.
- Removing meaningful eval assertions to make tests green.
- Inventing APIs, fields, versions, metrics, evidence, or execution results.

## Completion

Run:

```bash
bash scripts/check_skills_quality.sh
```

The full gate validates directories, metadata, independence, integrity, snapshot hygiene, eval YAML, and bilingual documentation.


## Codex evaluation without Claude

This entry changes only a derived package, preserving source Skills and global settings. Explicitly select case patterns and a locally supported model. Agent and semantic Judge use OpenAI protocol, sandboxing stays enabled and baselines stay disabled. Profile and source/execution hashes are archived; success is scoped to derived selected cases, not the full original suite or independent-model review.

Set `EVAL_MODEL_ID` to a model ID supported and accessible in your local environment.

```bash
python3 scripts/run_skill_eval_codex.py \
  --skill-dir skills/en/testing-types/functional-testing \
  --case basic-success-semantic --model "$EVAL_MODEL_ID" \
  --reasoning-effort max --output-dir /path/to/new-evidence-directory
```

The optional `--reasoning-effort max` sets the Codex agent and Judge reasoning effort. The run records model, effort and sandbox invocations. This mode requires Bash.
