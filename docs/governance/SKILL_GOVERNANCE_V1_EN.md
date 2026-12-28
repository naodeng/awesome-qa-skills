<div align="right"><a href="./SKILL_GOVERNANCE_V1.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill governance and release criteria

## Purpose and boundary

Maintain Skills in language pairs. Read current counts from the generated inventory. Static checks cover structure, versions, references and distribution. Behavior requires execution evidence for the tested version.

The baseline therefore provides no Quality Score and never presents a static record as runtime effectiveness, test pass rate, or capability-quality conclusion. Runtime behavior, semantic equivalence, model evaluation, and effectiveness are `UNASSESSED` when matching execution evidence is unavailable.

## Field contract

| Field | Meaning | Allowed conclusion boundary |
| --- | --- | --- |
| Virtual Domain | Assigns one primary Domain to each logical Skill using the [D01–D16 source](./virtual-domains.yaml). | Navigation classification, not an installation dependency, execution order, semantic-equivalence proof, or quality conclusion. |
| Status | `STRUCTURALLY_RECORDED` means this script found both packages, declared metadata, and Eval file structure; a gap is `UNASSESSED (structural gap)`. | Not a functional, quality, or execution-success status. |
| Scope boundary | Preserves the source description per package and states what static review excludes. | Does not infer unexecuted capability from a description. |
| Similar/Plus relation | Records only explicit Plus variants, named tool families, or an unassessed semantic relation. | Naming is not proof of semantic equivalence. |
| Match/Merge review | `match_reviews` records typical relationships, target Skills, evidence paths, and follow-up actions. | The relationship review remains `REVIEWED_WITH_LIMITATION`; it does not authorize directory creation, modification, or deletion. |
| Eval structure | `eval.yaml`, actual case count, and case count declared by the configuration. | File-structure evidence only; it does not mean an Eval ran or passed. |
| Capability Match evidence | Traceable paths for zh/en directories, frontmatter name, Agent metadata, and Eval structure. | Semantics and effectiveness remain `UNASSESSED` unless separate execution evidence exists. |

## D01–D16 Virtual Domains

| ID | English | 中文 |
| --- | --- | --- |
| D01 | Requirement Quality | 需求质量 |
| D02 | Engineering Quality | 工程质量 |
| D03 | Test Analysis & Strategy | 测试分析与策略 |
| D04 | Test Design | 测试设计 |
| D05 | Functional & Exploratory Testing | 功能与探索式测试 |
| D06 | API & Integration Quality | API 与集成质量 |
| D07 | UI & E2E Quality | UI 与端到端质量 |
| D08 | Automation Engineering | 自动化工程 |
| D09 | Performance Quality | 性能质量 |
| D10 | Security Quality | 安全质量 |
| D11 | Reliability & Resilience | 可靠性与韧性 |
| D12 | Release & Production Quality | 发布与生产质量 |
| D13 | Observability & Incident Quality | 可观测性与事故质量 |
| D14 | Quality Engineering & Productivity | QE 与效能 |
| D15 | AI for QA | AI 辅助 QA |
| D16 | AI / LLM / Agent Quality | AI / LLM / Agent 质量 |

Each Skill has one primary Domain. Mixed catalog groups use explicit slug overrides; a new unmapped directory must be added to the taxonomy source before it can pass validation.

## Reproducible inventory

- [Per-package governance inventory](../generated/skill-governance-inventory_EN.md): one record per bilingual Skill pair.
- [Governance Matrix](../SKILL_MATRIX_EN.md): displays D01–D16 labels, priority, and evidence boundaries.
- [Typical Match/Merge review](../SKILL_MATCHING_REGISTER_EN.md#mappings): displays the 20 Registry relationships and follow-up actions.
- [Taxonomy source](./virtual-domains.yaml): Domain definitions, section defaults, and slug overrides.
- Generate: `python3 scripts/generate_skill_governance_inventory.py`
- Freshness check: `python3 scripts/generate_skill_governance_inventory.py --check`
- Matrix generation and check: `python3 scripts/generate_skill_governance_matrix.py --check`

The generator uses the current `skills/{zh,en}/{testing-workflows,testing-types,skill-engineering}` directories and reuses the taxonomy source to resolve catalog headings and slug overrides. Regenerate after any package addition, removal, rename, or Eval-structure change; missing Domain mappings and generated-file drift fail the quality gate.

<a id="release-checks"></a>

## Release checks

1. Define scope, risk and rollback. Check the Prompt, Non-goals, Workflow handoffs and Deprecation migration. Combine requirements, change impact and regression scope when relevant. Enhance an existing package first when capabilities overlap.
2. Update both language packages, bump at least the patch version and align history, examples, indexes and standalone resources. Cover success, missing input and risk boundaries. For file-producing cases, verify artifacts, provenance and negative controls.
3. Run `bash scripts/check_skills_quality.sh` and `SKILLS_CLI_PACKAGE="$PWD" bash scripts/check_skills_cli_compatibility.sh` on the target commit. Verify both Windows runtimes and installer safety for distribution changes. Block affected delivery for lost packages, modified sources, false acceptance or a failed required gate.
4. Check the PR, CI, residual risks, approval and release notes before an authorized release. Use `N/A` for unrelated checks, `BLOCKED` for impediments, `NOT_RUN` for unexecuted work and `NOT_SCORED` for missing scores. Static scores are advisory. Sample significant behavior changes or reported defects only with authorization. Limit conclusions to tested versions and cases.

The Registry retains Project #4 scope, duplicate groups and status. `Done` refers only to card completion. Use the `ai-feature-validation` route in `discover-testing` to reach specialist Skills. A separate AI workflow needs its own stages, inputs, outputs and host execution evidence.
