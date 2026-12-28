<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_AUTHORING_EN.md">🇬🇧 English</a></div>

# Skill Authoring Guide（对齐 skill-up / Agent Skills）

本指南把 [alibaba/skill-up](https://github.com/alibaba/skill-up) 与 [Agent Skills 最佳实践](https://agentskills.io/skill-creation/best-practices) 落到本仓库的 QA skill 上。人类贡献者与 coding agent 改 skill 时都应遵守。

## 目标

Skill 质量应**可度量、可复现、可演进**：

1. **触发准**：`description` 能让 Agent 在正确时机加载本 skill。
2. **上下文省**：`SKILL.md` 只放每次都会用到的核心约束；细节按需加载。
3. **产出稳**：主 prompt 给出最低覆盖清单、输出结构、质量门槛。
4. **可评测**：关键 skill 提供 `evals/`，可用 `skill-up` 跑回归。

## SKILL.md 约定

### Frontmatter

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

- `name`：小写、数字、连字符；与目录名、`agents/openai.yaml` 的 `metadata.key` 一致。
- `description`：第三人称祈使（`Use this skill when...`）；同时写清 **做什么** 与 **何时用**；含中英触发词；≤1024 字符。
- `license`：Skill 的 SPDX 许可证标识；本仓库默认 `PolyForm-Noncommercial-1.0.0`。`metadata.license-url` 指向相应许可条款，使独立复制的 Skill 仍能找到许可文本；示例若有单独许可声明，应保留并核实。
- `metadata.version`：使用独立的语义版本；每个新 Skill 必须以 `1.0.0` 作为初始版本。已有 Skill 的 `1.0.0` 是引入元数据时的基线，不表示其历史上的首次发布，也不等于仓库发布版本。
- **每次修改 Skill 包都必须升版本并写更新说明**：适用范围包括 `SKILL.md`、Prompt、reference、example、脚本、Eval/fixture、元数据及包内 README；仅改 Eval、fixture 或文档时至少升补丁版本。不兼容的契约变更升主版本，兼容的能力增强升次版本，兼容的修正升补丁版本。
- 每次新建或修改 Skill，必须在双语版本历史 [`docs/governance/SKILL_VERSION_HISTORY.md`](../docs/governance/SKILL_VERSION_HISTORY.md) / [`docs/governance/SKILL_VERSION_HISTORY_EN.md`](../docs/governance/SKILL_VERSION_HISTORY_EN.md) 登记初始版本或更新记录；记录 canonical name、旧版/新版和简短变更摘要。中英文是独立安装包，同一次双语变更应同步版本并保持两份摘要一致。
- `metadata.compatibility`：保留字符串；没有已声明的兼容信息时使用 `""`，不要把它当作兼容性验证证据。它是自定义元数据；如需声明具体运行环境要求，另用 Agent Skills 规范的顶层 `compatibility` 字段。
- `metadata.author` 使用项目集体署名；`source` 指向来源仓库；`language` 与语言目录对应（中文 `zh-CN`、英文 `en`）；`category` 与实际分类目录一致。它们是本仓库的自定义字符串元数据，消费者未必会使用。
- 仅在有具体运行环境要求时添加顶层 `compatibility`；不要为了字段齐全而添加日期或预批准工具权限。`allowed-tools` 是实验性字段，应只在明确需要并确认适用时使用。
- 不要只写「功能介绍」而缺少 `when` / triggers（触发会偏弱）。

### `agents/openai.yaml`

- `interface.default_prompt` 使用包对应的语言：`skills/en/` 用英文，`skills/zh/` 用简体中文。保留英文 canonical Skill 名称和必要的技术 token。
- EN/ZH 默认提示保持相同的任务目标、范围和关键约束；本地化时以配对 Skill 的能力说明为准，不要机械替换开头或直接复制英文短描述。

### 正文结构（推荐）

1. **何时使用**：2–4 条真实触发场景。
2. **执行流程**：先读 `prompts/<name>.md`，再补项目上下文；信息不全时给初版并标缺口。
3. **核心约束**：Agent 不知道就会做错的规则（优先级、事实/假设分离、工具默认值等）。
4. **按需加载**：明确 *何时* 读 `references/`、`examples/`、`scripts/`、`output-formats.md`，禁止「见 references/」这种空指针。
5. **交付前自检**：清单式自检，对应 skill-up / agentskills 的 validation loop。
6. **常见误区**：针对本 skill 的 gotchas，而不是万能空话。

`SKILL.md` 宜短于 ~500 行；本仓库多数 skill 应远短于此。

### 与 prompts/ 的关系

- `prompts/` **仍是完整执行规范**（校验脚本要求存在）。
- `SKILL.md` 在激活时加载：写清「必须遵循 prompt 中的覆盖清单/输出结构/质量要求」，避免只有「打开 prompts」而无约束摘要。
- 细节、长模板、框架规范放 `references/` 或 `prompts/`，由 SKILL 按条件引用。

## evals/（skill-up）

与 [skill-up 编写评测](https://alibaba.github.io/skill-up/zh/guide/writing-evals) 对齐：

```text
<skill>/
  SKILL.md
  prompts/
  evals/
    eval.yaml
    cases/
      basic-success.yaml
      edge-incomplete-input.yaml
    fixtures/          # 可选
```

建议：

- 每个 skill 先从 **2–3** 个真实用例起步（成功路径 + 信息不全 + 边界/近邻误用）。
- 优先 `judge.type: rule_based`；可执行产物可用 `script`（见 `api-test-bruno`）；语义分级少量用 `agent_judge`。
- 试点可开 `benchmark.enabled: true` 做 with/without skill 对比。
- 工具类 skill 在 `evals/fixtures/` 放脱敏 OpenAPI/curl/负载画像；触发词可另存 `evals/trigger_queries.json`（description 触发评测用）。
- `environment.type: none` 适合纯文本 QA skill；需要跑脚本/沙箱再换 `opensandbox` / `docker`。
- 用例语言与 skill 语言一致（中文 skill → 中文 prompt/断言；英文 skill → 英文）。
- 不要为了让用例通过而削弱合理断言。
- `title` 含英文冒号时必须加引号。

生成脚手架：

```bash
python3 scripts/scaffold_skill_evals.py --skill skills/zh/testing-types/functional-testing
python3 scripts/scaffold_skill_evals.py --all-missing --lang zh
```

本地运行（需已安装 skill-up 与对应 Agent Engine；本机可用已登录的 Codex / Claude）：

```bash
# 安装 CLI
curl -fsSL https://raw.githubusercontent.com/alibaba/skill-up/v0.12.0/install.sh | SKILL_UP_VERSION=0.12.0 bash

# 仅校验 YAML（不消耗模型，已接入 check_skills_quality.sh）
bash scripts/validate_skill_evals.sh

# 推荐入口：固定把产物写到 .skill-up-workspaces/，避免污染 skills/
bash scripts/run_skill_eval.sh skills/zh/testing-types/functional-testing/evals/eval.yaml \
  --include-case-name "basic-success"

# 等价手写（勿省略 --output-dir）
mkdir -p .skill-up-workspaces
skill-up run skills/zh/testing-types/functional-testing/evals/eval.yaml \
  --engine codex \
  --include-case-name "basic-success" \
  --output-dir .skill-up-workspaces/functional-testing
```

skill-upper（演进对话，可选）：

```bash
npx skills add https://github.com/alibaba/skill-up/tree/main/skills/skill-upper -g -a codex -y
# 然后在对话中：用 skill-upper 评测/修复某个 skill
```

本机若已安装，Codex 技能目录通常为 `~/.codex/skills/skill-upper`。

注意：

- `title` 等含英文冒号 `:` 的字段必须加引号，否则 `skill-up validate` 会失败。
- 信息不完整类用例优先断言 prompt 输出结构词（如中文「待确认」、英文 `Open Questions`），避免过脆的同义词。
- 原始运行产物应写入 `<skill>-workspace/`（已 gitignore），不要提交。仅当交付或治理记录明确要求时，才可将经筛选、脱敏且保留来源、时间、版本和输入指纹等 provenance 的证据提交到 `docs/governance/eval-runs/`；不要把原始 workspace 输出整体复制进去。

## AI Skill 效果与双语对照

要声称 Skill 带来效果提升，必须使用同一任务、等价输入、相同数据/fixture、engine、模型精确版本和采样参数，分别运行不启用 Skill 的 baseline 与启用 Skill 的候选组。记录每组的模型/Prompt/数据集版本、run ID、样本数、结果引用、成本与执行状态；只比较项目给定的行为 oracle，不以输出长度或标题命中代替质量。

检查中英文 Skill 等效时，在同一评测目标下使用语义等价的中英文输入，分别运行对应语言 Skill，并对照相同的必需行为、风险边界、证据状态和失败分类；不要求逐字相同。baseline 或任一语言缺实际运行证据时，将对照标为 `NOT_RUN`/`UNKNOWN`，不得声称 Skill 有增益或双语等效。YAML 验证、静态检查和 fixture 文件存在只证明结构，不证明行为。

## Distribution Compatibility

本仓库采用「兼容而不耦合」：`skills` CLI 是分发层，`skill-up` 是评测层，Skill 自身仍必须可以直接复制或被其他兼容消费者使用。完整的安装命令、固定版本和验证边界见 [`docs/integrations/SKILLS_CLI_INTEGRATION.md`](../docs/integrations/SKILLS_CLI_INTEGRATION.md)。

- leaf Skill 目录名、`SKILL.md` frontmatter 的 `name` 和 CLI 的 `--skill` ID 必须一致。
- 新 Skill 必须能从仓库级入口被发现；不要依赖隐藏的叶子路径或未记录的命名别名。
- leaf Skill 必须可以独立安装或复制，包含自洽的 `SKILL.md`、prompt、metadata 和所需资源。
- EN/ZH 可以共享 canonical name，但两种语言应保持相同 ID；同一语言内不得重复，默认一个 target 只选一种语言。
- `description` 同时是触发提示和 discovery metadata，必须说明能力、触发时机和 QA 区分度。
- `SKILL.md`、prompt、examples、references 和 scripts 中的相对链接必须在单独复制当前语言包后仍可解析，包括指向 Prompt 的链接。安装不应隐式执行脚本。
- 提交前运行 `bash scripts/check_skills_quality.sh` 和 `bash scripts/check_skills_cli_compatibility.sh`。

新建或明显修改 Skill 后，还要运行该 Skill 对应的 `skill-up` eval；兼容性 gate 不替代行为评测。

演进闭环（推荐配合上游 [skill-upper](https://github.com/alibaba/skill-up/tree/main/skills/skill-upper)）：评测 → 诊断失败 → 修 SKILL/prompt 或修 eval → 补回归用例 → 再跑。

安装 skill-upper（可选）：

```bash
npx skills add https://github.com/alibaba/skill-up/tree/main/skills/skill-upper -g -a codex -y
```

## description 优化提示

- 写用户意图，不写内部实现细节。
- 覆盖「用户没点名 skill 但语义匹配」的场景。
- 用近邻负例自检（例如 CSV 分析 vs Excel 改公式），避免 description 过宽误触发。
- 改完后可用 skill-up / 手工抽样验证触发是否合理。

## 禁止事项

- 示例与 prompt 中硬编码真实 token、密码、cookie、私钥。
- skill A 的 markdown 链接指向 skill B 内部文件（破坏独立安装）。
- 把 `Reference/` 大段无差别复制进多个 skill。
- 为通过评测而删除有效断言。

## 改完后

```bash
bash scripts/check_skills_quality.sh
```


## 无 Claude 环境的 Codex 评测

该入口只改评测副本，不改原 Skill 或全局设置；要求显式指定用例模式和本机支持的模型。执行引擎与语义 Judge 同用 OpenAI 协议，保留沙箱，基线强制关闭。派生配置和原包/执行包哈希写入输出目录；不将派生配置的成功当作原始全套评测通过，也不声称独立模型评审。

先将 `EVAL_MODEL_ID` 设为本机已支持并可访问的模型 ID。

```bash
python3 scripts/run_skill_eval_codex.py \
  --skill-dir skills/zh/testing-types/functional-testing \
  --case basic-success-semantic --model "$EVAL_MODEL_ID" \
  --reasoning-effort max --output-dir /path/to/new-evidence-directory
```

可选 `--reasoning-effort max` 显式设置 Codex 执行与 Judge 的推理档位。运行记录包含模型、档位和沙箱调用信息。此模式需要 Bash。
