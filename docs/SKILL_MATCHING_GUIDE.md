<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_MATCHING_GUIDE_EN.md">🇬🇧 English</a></div>

# Skill 能力匹配指南

## 目的

逐项匹配决定记录在 `governance/skill-governance-registry.yaml`，Matching Register 是生成视图；修改 registry 后必须重新生成并运行 `--check`。

所有候选能力在创建目录前必须完成能力匹配。结论只能是 `EXISTING`、`ENHANCE`、`MERGE`、`MATCH` 或 `NEW`。

## 六步核对

1. 名称：是否只是同义名称或工具名差异。
2. 目的：是否解决相同质量问题。
3. 输入：是否依赖同类证据、约束和上下文。
4. 输出：是否产生相同决策、建议或工件。
5. 决策逻辑：是否采用相同的判断规则与风险模型。
6. Workflow 角色：是否处在相同组合位置。

## 结论与动作

| 结论 | 动作 |
| --- | --- |
| EXISTING | 记录映射，不创建目录。 |
| MATCH | 记录同义映射，不创建目录。 |
| ENHANCE | 为既有 Skill 建卡，补齐边界、证据、输出或 Eval。 |
| MERGE | 将候选作为既有 Skill 的 mode、规则或子流程。 |
| NEW | 定义独立 Scope/Non-goals 后，创建中英双语独立 Skill。 |

`NEW` 必须证明输入、分析逻辑、输出和决策价值均不能由已有能力合理承担。匹配结论必须写入 Matrix 和 GitHub Project 卡；静态审查不能代替运行效果证明。

## 受限审查状态

`REVIEWED_WITH_LIMITATION` 表示六项证据已定位并完成结构化比较，但仍缺少项目上下文、语义等价、运行结果或 Eval 证据。它不是批准或可执行状态；其中的 `MATCH`、`MERGE`、`ENHANCE`、`NEW` 只能作为 Phase 1 复核前的候选结论，不能仅凭 Registry 创建、修改或删除 Skill。

## 典型映射

[20 条典型映射复核记录](./SKILL_MATCHING_REGISTER.md#mappings)由 Registry 生成，覆盖 13 条候选映射和 7 条 Existing 自映射。Matrix 的 `Related / Workflow` 列会展示目标 Skill 的关系摘要；候选的六项证据仍以 [Matching Register](./SKILL_MATCHING_REGISTER.md) 为准。

复核只固化导航和后续动作：`EXISTING` / `MATCH` 不创建重复目录，`MERGE` 进入 mode、规则或子流程评估，`ENHANCE` 进入既有 Skill 增强复核。所有结论仍是 `REVIEWED_WITH_LIMITATION`，不能替代项目语义复核、运行评测或人工审批。

复现：`python3 scripts/generate_skill_governance_matrix.py --check`，并运行 `python3 scripts/check_docs_bilingual.py --repo-root .`。

## 来源与证据

Registry 是候选映射的唯一事实源。早期 Prompt 取自 [awesome-qa-prompt 固定版本](https://github.com/naodeng/awesome-qa-prompt/tree/554178fe9b93d851ec01388597ceb7996d22bd1c)。从 README 和 Prompt 读取名称与目的，从必要输入、执行指令和分析方法核对输入、输出与决策逻辑，结合阶段边界确认 Workflow 角色。只引用来源，禁止把上游目录、变体或跨仓库相对路径作为安装依赖。

## 项目约束示例

`naodeng/dsh-qa@6d650cae72be8fc582bc4f47d6ba48e3fc28157d` 用于核对以下四项项目约束。目标 Skill 和双语用例见登记表。

- `requirement-change-impact-analysis` 核对面板迁移、iframe 和 API 边界。
- `workload-modeling` 核对单项目一个运行、全局两个运行、20 个预览及队列状态。
- `capacity-planning` 核对预留槽位和 `QUALITY_RUN_CAPACITY_EXCEEDED`。
- `quality-risk-identification` 核对生命周期、隔离和运行容量风险。

历史 32/32 在断言加固前通过。加固后首次回放达到 `720s` 并返回 `ERROR`，当前行为证据为 `INSUFFICIENT_EVIDENCE`，语义等价为 `UNASSESSED`。
