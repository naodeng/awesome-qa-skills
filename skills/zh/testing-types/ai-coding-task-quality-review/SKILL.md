---
name: ai-coding-task-quality-review
description: Use this skill when an AI coding task's delivered changes must be reviewed against the task specification for requirement compliance, test adequacy, scope, maintainability, hidden regressions, and evidence; triggers include AI 编码任务质量评审, 编码任务验收, AI coding task quality review, and coding task acceptance review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI 编码任务质量评审（中文版）

## 何时使用

- AI（或人机协作）完成一个编码任务后，需要在合入、交付或交接前判断变更是否真正满足任务规范。
- 需要同时检查需求/验收条件符合性、测试充分性、范围、可维护性、隐藏回归和证据，而不是只看“测试通过”。
- 任务只给了“优化一下代码”之类模糊目标，需要先识别缺口并澄清，不能直接判通过。
- 出现无关重构、新增依赖、删除或放宽测试、只改 happy path、口头声明测试通过等可疑迹象。
- 需要给出评审判定，但不执行、不合并、不部署，也不替用户批准需求或发布。

## 输出格式选项

- 默认 Markdown + `ACQ-##` 编码任务质量发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`ACCEPTED`、`PARTIAL`、`REJECTED`、`INCONCLUSIVE`。
- 拒绝执行、合并、部署、生产访问或需求批准时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`，不伪造通过。

## 如何使用

1. 阅读并遵循 `prompts/ai-coding-task-quality-review.md`。
2. 固定任务目标、非目标、验收条件、仓库约束、允许范围与权限，以及变更身份（base/head/diff）。
3. 建立“需求/验收条件 → 变更 → 测试 → 证据”映射，逐项检查测试、范围、可维护性和隐藏回归。
4. 给出 `ACQ-##` 判定、证据锚点、缺口和最小修正；不执行、不合并、不批准需求。
5. 只评审交付质量，不替代任务成功评估、发布审批或代码合并。

## 参考文件

- 每次执行必须读取 `prompts/ai-coding-task-quality-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **规范符合性：** 每个可验证目标、非目标和验收条件至少映射到一个变更和一个测试；缺映射不能判 `ACCEPTED`。
2. **测试充分性：** 新行为、边界、错误路径和回归都被覆盖；断言未被删除、跳过、放宽或恒真；有命令、退出码和日志。
3. **范围：** 只改授权文件和组件，无无关重构、未授权依赖/配置/生成物；隐藏行为变更显式标出。
4. **可维护性：** 命名、重复、错误处理、死代码、调试残留和仓库约定一致；纯风格问题不单独阻断。
5. **隐藏回归：** 检查公共契约、数据结构、并发、性能、安全与隐私、开关和错误路径，而不只看 happy path。
6. **证据：** 变更身份、命令、环境、日志和产物可复核；口头“测试通过”不是证据，核心证据缺失 → `INCONCLUSIVE`。
7. **判定：** 义务全部满足、测试真实充分、范围受控、无未受控回归且证据充分 → `ACCEPTED`；有可修缺口 → `PARTIAL`；规范违背、测试造假、越权范围或未受控回归 → `REJECTED`；输入不足 → `INCONCLUSIVE`。
8. **不越界：** 评审合理不等于任务成功，也不等于可以合并、发布或批准需求。

## 核心约束

- 只评审，不执行命令、不应用补丁、不合并、不部署、不修改代码或测试、不批准需求或发布。
- 不编造 diff、测试命令、执行结果、覆盖率或证据。
- 没有验收条件、变更内容或测试证据时不能判 `ACCEPTED`；先请澄清或给 `INCONCLUSIVE`。
- 不替用户新增、放宽或批准需求；需求缺口必须显式交回 Human。
- 测试被删除、跳过、放宽、恒真或只验证 mock 时，按 `REJECTED` 处理。
- 区分可证明的失败（`REJECTED`）与无法证明（`INCONCLUSIVE`），不把“无法判断”写成通过。
- 涉及生产、隐私或安全材料时按最小必要和脱敏处理。

## 交付前自检

- [ ] 任务规范、非目标、验收条件、仓库约束、权限和变更身份已固定。
- [ ] 每个需求/验收条件已映射到变更与测试。
- [ ] 测试有命令、退出码、日志或产物，且未被删除、跳过、放宽或恒真。
- [ ] 范围、可维护性和隐藏回归面（契约、数据、并发、性能、安全）已检查。
- [ ] 判定与证据一致，`PARTIAL`、`REJECTED`、`INCONCLUSIVE` 已区分。
- [ ] 没有执行、合并、部署或批准需求，也没有编造证据。

## 常见误区

- 把 Agent 声称的“测试已通过”当作证据。
- 只做代码风格评审，忽略需求符合性、范围和隐藏回归。
- 把无关重构、新增依赖或配置变更当成无害的顺手优化。
- 证据不足时直接判 `ACCEPTED` 或 `REJECTED`，而不是 `INCONCLUSIVE`。
- 让评审者替用户补验收条件、批准需求或决定合并。

## 最佳实践

- 用“需求/验收条件 → 变更 → 测试 → 证据”矩阵驱动评审。
- 为每个结论记录证据锚点（文件位置、命令、退出码、日志或产物）。
- 同时检查负向路径、错误处理和回归套件，不只覆盖 happy path。
- 把评审判定与合并、发布、需求批准等 Human 决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-coding-task-quality-review.md](prompts/ai-coding-task-quality-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
