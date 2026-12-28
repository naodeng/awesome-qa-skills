# AGENTS.md

本文件面向 coding agent（Cursor、Codex、Claude Code 等），补充 README 之外的项目操作约定。人类贡献者请优先看 [README.md](README.md)、[CONTRIBUTING.md](CONTRIBUTING.md)、[skills/DIRECTORY_GUIDE.md](skills/DIRECTORY_GUIDE.md)。

## Project overview

`awesome-qa-skills` 是按语言分区的 **AI 测试辅助技能库**，不是可执行应用。核心产出是可复制到各 AI 工具的 skill 目录。

| 分区 | 路径 |
| --- | --- |
| 中文技能 | `skills/zh/` |
| 英文技能 | `skills/en/` |
| 工作流 | `skills/{zh,en}/testing-workflows/`（日常 / 迭代 / 发布 / 路由） |
| 测试类型 | `skills/{zh,en}/testing-types/`（功能、API、性能、安全等） |
| Skill Engineering | `skills/{zh,en}/skill-engineering/`（Skill 编写与仓库治理） |
| 安装入口 | 首选 `npx skills`，备用脚本为 `scripts/install-skills-mac.sh` 与 `scripts/install-skills-windows.ps1` |
| 共享契约 | 工作流 Schema 和模板分别放在 `scripts/schemas/workflows/` 和 `scripts/templates/workflows/`，业务评测源数据与工作流示例放在 `scripts/tests/fixtures/`。 |

在线站点：https://inaodeng.com/qaskills/

## Repository map (edit here)

改 skill 时，先定位到正确语言与类别，再改同名目录：

```text
skills/{zh|en}/{testing-types|testing-workflows|skill-engineering}/<skill-name>/
├── SKILL.md                 # 必需：入口 + YAML frontmatter
├── prompts/                 # 必需：主提示词
├── agents/openai.yaml       # 必需：OpenAI / Codex 元数据
├── evals/                   # 必需：skill-up 评测用例
├── output-formats.md        # 可选
├── quick-start.md           # 可选
├── reference.md             # 可选（工作流映射等）
├── references/              # 可选：按需加载的深资料
├── examples/                # 可选：示例输入输出
└── scripts/                 # 可选：本 skill 辅助脚本
```

规则：

- 中英文 skill **目录名一致**（如 `functional-testing`），不再使用 `-en` 后缀。
- Prompt 统一放在 `prompts/`；英文 prompt 文件名 **不带** `_EN`。
- 改中文 skill 时，同步检查并更新对应英文目录（反之亦然），除非用户明确只要单语。
- 保持 skill **可独立安装**：一个 skill 目录复制出去后应自洽。
- Agent Skills / `skills` CLI 采用「兼容而不耦合」：CLI 是分发层，`skill-up` 是评测层，不把 CLI 加入运行时依赖。
- 一个 leaf Skill 的相对资源必须在只复制该目录后仍可解析；禁止通过 Markdown 链接硬依赖另一个 Skill 的内部文件；安装不得隐式执行 Skill 脚本。
- EN/ZH 可以共享 canonical name，但同一语言内不得重复；文档默认一个 target 只安装一种语言。
- `skills@1.11.0` 是当前分发兼容性验证的固定版本；未经验证的上游 Agent 只能写成 Ecosystem compatible，不能写成项目 Tested。

分发相关贡献必须同时满足：

1. 保留现有 canonical name，不因 CLI 适配重命名。
2. 保持目录名、`SKILL.md.name` 和 `--skill` ID 一致。
3. 保持 EN/ZH 对应 Skill 使用相同 canonical name。
4. 保证 leaf Skill 可以独立安装或复制。
5. 提交前运行 `bash scripts/check_skills_quality.sh` 和 `bash scripts/check_skills_cli_compatibility.sh`。
6. 若行为发生变化，运行相关 Skill 的 `skill-up` eval；CLI gate 不替代行为评测。

## SKILL.md conventions

Frontmatter 最少包含：

```yaml
---
name: skill-name
description: Use this skill when ...; triggers include 中文触发词 and English triggers.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---
```

要求：

- `name`：小写、数字、连字符；与目录名、`agents/openai.yaml` 的 `metadata.key` 一致。
- `description`：第三人称祈使（`Use this skill when...`）；同时写清 **做什么** 与 **何时用**；包含触发词；宜短于 1024 字符。
- `metadata.version` 使用 Skill 独立语义版本；新 Skill 从 `1.0.0` 开始，每次修改 Skill 包都必须升版本（只改 Eval、fixture 或文档也至少升 patch），并在双语 [Skill 版本历史](docs/governance/SKILL_VERSION_HISTORY.md) / [English history](docs/governance/SKILL_VERSION_HISTORY_EN.md) 记录 canonical name、旧/新版本和更新摘要。EN/ZH 同次变更应同步升版。`metadata.compatibility` 尚未声明时保留空字符串；详细版本规则见 [Skill Authoring Guide](skills/SKILL_AUTHORING.md)。
- 正文保持精简，并包含：执行流程、核心约束、**按需加载**（写清何时读 `prompts/` / `references/` / `examples/` / `scripts/`）、交付前自检、常见误区。
- `prompts/` 仍是完整执行规范；`SKILL.md` 不要做成只有「打开 prompts」的空壳。
- 入口文件保持轻量、直接、可执行；深度规则、长示例、故障排查优先放到 `references/` 或 `examples/`。
- 默认输出 Markdown；需要 Excel/CSV/JSON/Word 时指向 `output-formats.md`。
- 每个新增或修改的 skill 都必须配置并维护 `evals/`（skill-up：`eval.yaml` + `cases/*.yaml`）；至少覆盖成功路径、信息不完整、范围/风险边界三类用例。详见 [skills/SKILL_AUTHORING.md](skills/SKILL_AUTHORING.md)。

参考现有 Skill（如 `skills/zh/testing-types/functional-testing/`），采用单主 prompt，按需提供独立增强版。目录与验证要求见 [贡献指南](CONTRIBUTING.md)。

批量优化 / eval 脚手架：

```bash
python3 scripts/optimize_skills_skillup.py
python3 scripts/scaffold_skill_evals.py --pilot   # 或 --skill <path> / --all-missing
```

## agents/openai.yaml

每个 skill 必须有 `agents/openai.yaml`，且与 `SKILL.md` 对齐：

```yaml
version: 1
metadata:
  key: "<与 SKILL.md name 相同>"
interface:
  display_name: "..."
  short_description: "..."   # 建议 ≤160 字符
  # EN: "Use the <skill-name> skill ..."
  # ZH: "请使用 <skill-name> 技能……"
  default_prompt: "请使用 <skill-name> 技能……"
policy:
  allow_implicit_invocation: true   # 或 false
```

`interface.default_prompt` 使用包对应的语言：EN 包用英文，ZH 包用简体中文；保留英文 canonical Skill 名称与技术 token，并保持配对包的任务目标、范围和关键约束一致。

## Independence & linking rules

校验脚本会检查跨 skill 依赖：

- **禁止** skill A 的 markdown 链接指向 skill B 的内部文件（破坏独立安装）。
- 同名 Skill 的中英文包须能各自独立安装。相对链接只能指向当前语言的本包文件，包含 `prompts/`。禁止使用 `references/local/` 缓存快照。
- 跨 skill 推荐关系写在文案里即可，不要用相对路径硬绑其它 skill 目录。
- 外部 URL 快照/镜像保持精简（见 `scripts/check_external_snapshots.py`）。

## Dev / quality commands

本仓库无应用构建步骤。改 skill、脚本或目录结构后，在仓库根目录运行：

```bash
# 一键质量门禁（pre-commit 也会跑）
python3 -m pip install -r requirements-dev.txt  # 新环境首次运行时安装校验依赖
bash scripts/check_skills_quality.sh
```

分步等价于：

```bash
python3 scripts/organize_project_dirs.py --check
python3 scripts/generate_skill_inventory.py --check
python3 scripts/validate_agents_metadata.py
python3 scripts/validate_skills_independence.py --skills-root skills --fail-on-findings
python3 scripts/check_skills_cli_compatibility.py --skills-root skills --fail-on-findings
python3 scripts/validate_skills_integrity.py --fail-on-findings
python3 scripts/check_external_snapshots.py --skills-root skills --max-per-skill 5
bash scripts/validate_skill_evals.sh
python3 scripts/generate_skill_governance_matrix.py --check
python3 scripts/check_docs_bilingual.py --repo-root .
```

安装相关改动可参考：

```bash
bash scripts/install-skills-mac.sh --tool cursor --lang zh --dry-run
pwsh -NoProfile -File scripts/install-skills-windows.ps1 -Tool cursor -Lang zh -DryRun
```

改脚本、安装器或目录生成逻辑后，至少跑一次相关命令做基本验证，确认没有改坏安装路径、语言分区或工具名。

Agent Skills 分发兼容性 gate（需要 Node.js / `npx`）：

```bash
bash scripts/check_skills_cli_compatibility.sh
```

该 gate 使用固定 `skills@1.11.0` 验证 repository-level discovery、代表性 Skill 和 English-first `functional-testing` 安装。YAML frontmatter 校验使用 `requirements-dev.txt` 中固定版本的 PyYAML；它是仓库校验工具的开发依赖，不是 Skill 的安装或运行依赖。CI 会通过 `SKILLS_CLI_PACKAGE` 指向当前 checkout；手动运行未设置时默认使用 `naodeng/awesome-qa-skills`，本地复现 CI 可执行 `SKILLS_CLI_PACKAGE="$PWD" bash scripts/check_skills_cli_compatibility.sh`。只有本地目录源会与该源的安装后 metadata 比对；远程默认源只验证发现和安装 smoke，不会与当前 checkout 的字段做错误对比。它不替代 `skill-up` 行为评测、业务验收或生产发布证据。完整契约见 [`docs/integrations/SKILLS_CLI_INTEGRATION.md`](docs/integrations/SKILLS_CLI_INTEGRATION.md)。

启用 git hook（可选）：

```bash
bash scripts/setup-git-hooks.sh
```

提交前应保证 `check_skills_quality.sh` 通过。

## How to add or edit a skill

1. 在 `skills/zh/...` 与（通常）`skills/en/...` 建立同名目录。
2. 写 `SKILL.md`、`prompts/<name>.md`、`agents/openai.yaml`。
3. 补齐 `evals/eval.yaml` 和 `evals/cases/*.yaml`，新增 skill 不允许没有测试用例。
4. 按需补 `output-formats.md`、`examples/`、`scripts/`。
5. 更新索引文档：`docs/catalog/skills-index.md`、`skills/zh/README.md` / `skills/en/README.md`、根 `README.md` / `README_EN.md`（若新增对外入口）。
6. 安装示例使用 `npx skills add` 和当前 Skill 名。英文从仓库入口发现，中文显式指定 `skills/zh`。无需生成单包安装脚本。备用安装与迁移说明见双语安装指南。
7. 跑 `bash scripts/check_skills_quality.sh` 并修到绿。

增强版 skill（如 `*-plus`）视为独立 skill，仍遵循同一目录与元数据规范。

## Content & security guidelines

- **禁止**在示例、prompt、文档中硬编码真实 Bearer token、密码、cookie、私钥；用环境变量或占位符。
- 示例 curl / 配置必须脱敏。
- Prompt 与文档默认中文优先写 `skills/zh`，英文写 `skills/en`；术语（k6、Playwright、API）可保留英文。
- 不要大范围重写无关 skill；改动范围只服务当前需求。
- Skill 运行所需的示例和模板随包分发，禁止依赖仓库级脚本或测试夹具。

## Commit & PR instructions

- 开发分支约定：`develop` 是唯一持续开发分支；所有实现提交直接在 `develop` 上完成；不要创建临时 `codex/*` 功能分支或功能 worktree。
- Commit 遵循 [Conventional Commits](https://www.conventionalcommits.org/)：`feat|fix|docs|refactor(scope): subject`
- Scope 常用 skill 名或区域，例如：`feat(functional-testing): ...`、`docs(readme): ...`
- 本项目自行创建或更新的 PR 必须使用英文标题。正文必须同时提供英文和中文两个完整版本，两种语言的范围、验证结果和限制保持一致。
- PR 正文应写明涉及的 Skill 和语言、双语同步情况、质量检查结果，以及未运行或受阻的检查。
- 不要提交密钥、本机绝对路径、或仅本地有效的安装路径。
- 未经用户明确要求，不要 `git push`、不要改 git config。

## Docs map (when stuck)

| 问题 | 文档 |
| --- | --- |
| 怎么用 / 装 skill | [README.md](README.md)、[scripts/INSTALL_SKILLS.md](scripts/INSTALL_SKILLS.md) |
| 目录规范 | [skills/DIRECTORY_GUIDE.md](skills/DIRECTORY_GUIDE.md)、[skills/SKILL_STYLE_GUIDE.md](skills/SKILL_STYLE_GUIDE.md) |
| 贡献流程 | [CONTRIBUTING.md](CONTRIBUTING.md) |
| 常见问题 | [FAQ.md](FAQ.md) |
| 技能总览 | [docs/catalog/skills-index.md](docs/catalog/skills-index.md) |

## 工作交接

先检查工作区、暂存区与最近的目录说明，保留其他人的改动。交接时列明变更范围、原因、实际执行的检查、失败或未运行项和剩余风险。目录入口见[文档导航](docs/README.md)，不另建共享上下文副本。

## Nested AGENTS.md

若某个子目录（例如大型 skill 或 `scripts/`）需要更细的 agent 说明，可在该目录再放 `AGENTS.md`；**离编辑文件最近的文件优先**，用户对话指令覆盖一切。
