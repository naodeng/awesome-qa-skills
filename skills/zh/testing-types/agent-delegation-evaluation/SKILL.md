---
name: agent-delegation-evaluation
description: Use this skill when a delegation from one agent to a subagent or downstream agent must be assessed for task fit, authority, context, accountability, subagent contract, and result acceptance; triggers include Agent 委派评估, 子任务委派评审, agent delegation evaluation, and delegation quality review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent 委派评估（中文版）

## 何时使用

- 需要判断一次委派是否把合适的任务、权限和上下文交给了合适的接收方。
- 委派涉及写操作、删除、发布、外部调用或跨团队交接，需要先评审再执行。
- 需要区分“已把任务发出去”与“接收方能安全、可验收地完成”。
- 需要在执行前发现越权、上下文缺失、责任真空、契约不可验收或结果无法核对。

## 输出格式选项

- 默认 Markdown + `ADE-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`APPROPRIATE`、`PARTIAL`、`INAPPROPRIATE`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/agent-delegation-evaluation.md`。
2. 固定委派方、接收方、任务、目标、验收标准、授权来源/范围/期限、上下文、预算和结果证据。
3. 按任务适配、授权、上下文、责任、子任务契约、结果六维检查。
4. 给出 `ADE-##` 判定、证据、缺口和最小修正；不执行委派、不重派、不批准结果。
5. 只评估委派，不替代任务结果评估、测试执行或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/agent-delegation-evaluation.md`。

## 领域执行要点

1. **任务适配：** 任务边界清晰、可独立交付、与接收方能力匹配；需要共享敏感上下文、需要 Human 判断或不可分割的任务不应委派。
2. **授权：** 授权来源、范围、期限、撤销和子委派规则明确，且不超过委派方原有权限。
3. **上下文：** 目标、约束、输入、依赖、未知项、验收标准和禁止动作完整；敏感数据最小化。
4. **责任：** 结果有唯一负责人、升级路径和审批链，失败时责任不悬空。
5. **子任务契约：** 输入/输出、完成定义、接口、预算、停止条件、报告格式、失败与重试边界、幂等性明确。
6. **结果：** 按契约逐项核对结果与证据，检查副作用、重复执行、部分完成和超范围动作。
7. **不越界：** 委派合理不等于任务成功，也不等于可以批准执行或发布。

## 核心约束

- 只评估委派，不执行、不重派、不修改任务、不批准结果或发布。
- 委派授权不得超过委派方原有权限；接收方有能力不代表可以扩大范围。
- 无验收标准或无结果证据的委派不能判 `APPROPRIATE`。
- 高风险动作必须有 Human 门禁、回滚和停止条件。
- 不编造接收方能力、授权、上下文、契约字段或结果证据。
- 涉及生产、隐私或安全时按最小权限、隔离和脱敏评估。

## 交付前自检

- [ ] 委派方、接收方、任务、目标、验收标准、授权和结果证据已固定。
- [ ] 六维（任务适配、授权、上下文、责任、子任务契约、结果）都已检查。
- [ ] 越权、上下文缺失、责任真空、不可验收契约和缺失结果证据已标出。
- [ ] 判定与证据一致，缺口与最小修正建议明确。
- [ ] 没有把委派评估写成执行、任务成功或发布结论。

## 常见误区

- 只看任务是否发出去，不看接收方能力和授权边界。
- 把“接收方能做”当成“应该交给它做”。
- 接受没有验收标准和结果证据的“已完成”。
- 把委派结果摘要当成任务成功。

## 最佳实践

- 用“任务→接收方→授权→契约→结果”矩阵驱动评估。
- 对每次高风险委派固定回滚、停止条件和 Human 门禁。
- 让委派评估与执行后结果验收分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-delegation-evaluation.md](prompts/agent-delegation-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
