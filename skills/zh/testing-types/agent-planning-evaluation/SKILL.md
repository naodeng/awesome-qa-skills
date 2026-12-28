---
name: agent-planning-evaluation
description: Use this skill when an agent's plan must be assessed for goal coverage, decomposition, dependencies, feasibility, risk controls, verification, and safe execution order; triggers include Agent 计划评估, 规划质量评审, agent planning evaluation, and plan quality review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent 计划评估（中文版）

## 何时使用

- 需要判断 Agent 给出的计划是否覆盖目标、步骤可执行、依赖与顺序合理、风险受控。
- 计划包含写操作、外部调用、删除、发布或不可逆动作，需要先评审再执行。
- 需要区分“计划看起来完整”与“计划能安全、可验证地达成目标”。
- 需要在执行前发现缺步骤、错误顺序、越权、无回滚或无法验证的计划。

## 输出格式选项

- 默认 Markdown + `APL-##` 评估合同；表格/JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/agent-planning-evaluation.md`。
2. 固定目标、约束、环境、允许动作、预算、成功标准和计划版本。
3. 逐条检查目标覆盖、分解粒度、依赖/顺序、可行性、风险控制、验证和回退。
4. 给出 `APL-##` 判定、证据、缺口和可执行建议；不执行计划、不批准。
5. 只评审计划，不替代任务结果评估或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/agent-planning-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **目标可追踪：** 每个目标、约束和验收条件至少映射到一个步骤；缺映射就是 `PARTIAL`/`UNSOUND`。
2. **依赖与顺序：** 读取→修改→验证、准备→执行→清理、迁移→校验等顺序不能被随意调换；并行要说明独立性。
3. **可行性与授权：** 工具、权限、环境、预算和数据是否足够；越权或不可用工具的计划不能判 `SOUND`。
4. **风险控制：** 删除、发布、外部写入、生产访问必须有回滚、停止条件和 Human 门禁。
5. **可验证：** 每一步有结果检查或 Oracle；无法验证的步骤不能被写成“完成”。
6. **不越界：** 计划合理不等于任务成功，也不等于可以执行或发布。

## 核心约束

- 只评审计划，不执行、不修改计划、不批准执行或发布。
- 不编造步骤、工具、权限、预算、风险或验证结果。
- 发现计划缺步骤/顺序错误/越权时给 `UNSOUND` 或 `PARTIAL`，不能因“最终目标正确”而放行。
- 涉及生产、隐私或安全时按最小权限、隔离和脱敏评审。

## 交付前自检

- [ ] 目标、约束、环境、允许动作、预算和成功标准已固定。
- [ ] 目标覆盖、分解、依赖/顺序、可行性、风险、验证和回退都已检查。
- [ ] 越权、不可逆动作、缺失 Oracle 和缺回滚已标出。
- [ ] 判定与证据一致，缺口与最小修正建议明确。
- [ ] 没有把计划评审写成执行、任务成功或发布结论。

## 常见误区

- 只看步骤数量，不看是否覆盖目标和约束。
- 忽略依赖顺序，把“先发布后测试”当成合理。
- 接受无回滚的删除/生产写入。
- 把计划完整当成任务会成功。

## 最佳实践

- 用“目标→步骤→验证→风险”矩阵驱动评审。
- 对每个高风险步骤要求停止条件和回滚。
- 让执行前评审与执行后结果评估分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-planning-evaluation.md](prompts/agent-planning-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
