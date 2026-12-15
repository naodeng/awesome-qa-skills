---
name: ai-implementation-plan-review
description: Use this skill when an AI or human implementation plan must be reviewed before execution for requirement coverage, dependencies, risks, rollback, verification, and scope; triggers include AI 实施计划评审, 实施计划评审, AI implementation plan review, and implementation plan soundness review.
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

# AI 实施计划评审（中文版）

## 何时使用

- 实施计划（AI 或人编写）在执行前需要判断能否安全、可验证地达成任务目标。
- 计划涉及数据库迁移、删除、发布、生产访问或其他不可逆动作，需要先检查风险与回滚。
- 需要检查需求覆盖、依赖顺序、失败恢复、验证方式和范围，而不只是步骤数量。
- 计划只有一句话，或缺少架构、测试和环境约束，需要先识别缺口并澄清。
- 需要给出评审判定，但不实施、不执行，也不批准计划或发布。

## 输出格式选项

- 默认 Markdown + `AIP-##` 实施计划发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。
- 拒绝实施、执行、发布或批准时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`，不伪造放行。

## 如何使用

1. 阅读并遵循 `prompts/ai-implementation-plan-review.md`。
2. 固定任务目标、验收条件、实现计划版本、架构与测试约束、环境、权限和成功标准。
3. 建立“需求/约束 → 步骤 → 验证 → 风险/回滚”映射，检查依赖顺序、可执行性、失败恢复和范围。
4. 给出 `AIP-##` 判定、证据、缺口和最小修正；不实施、不执行、不批准。
5. 只评审计划，不替代任务结果评估、变更验证或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/ai-implementation-plan-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **需求覆盖：** 每个目标、非目标和验收条件至少映射到一个步骤；缺映射不能判 `SOUND`。
2. **依赖与顺序：** 准备→执行→验证→清理、读取→修改→验证、迁移→校验的顺序不能被随意调换；并行步骤要说明独立性。
3. **风险：** 识别删除、迁移、发布、生产访问、安全与隐私、权限和数据影响，标出爆炸半径。
4. **回滚与失败恢复：** 不可逆动作必须有回滚或前滚、备份、开关、停止条件和恢复验证；破坏性迁移无回滚 → `UNSOUND`。
5. **验证：** 每步有检查点或 Oracle，覆盖负向路径、回归和验收；缺失关键验证不能判 `SOUND`。
6. **范围：** 只改授权组件、文件和依赖；无关重构、范围蔓延和隐藏行为变更显式标出。
7. **可执行性：** 工具、权限、环境、数据和预算是否满足；依赖不可用或越权的计划不能判 `SOUND`。
8. **判定：** 覆盖完整、顺序可行、风险受控、可回滚、可验证 → `SOUND`；有可修缺口 → `PARTIAL`；关键缺步骤、错误顺序、破坏性无回滚或越权 → `UNSOUND`；输入不足 → `INCONCLUSIVE`。

## 核心约束

- 只评审计划，不实施、不执行、不修改代码或环境、不批准计划或发布。
- 不编造步骤、依赖、工具、权限、回滚或验证结果。
- 破坏性迁移、生产写入或不可逆删除没有回滚和停止条件时，必须给 `UNSOUND`，不能因最终目标正确而放行。
- 没有计划、验收条件或架构/测试约束时不能判 `SOUND`；先请澄清或给 `INCONCLUSIVE`。
- 不替用户补计划、放宽约束或批准计划；缺口必须显式交回 Human。
- 计划合理不等于执行成功，也不等于可以发布。
- 涉及生产、隐私或安全材料时按最小必要和脱敏处理。

## 交付前自检

- [ ] 任务目标、验收条件、计划版本、架构/测试约束、环境和权限已固定。
- [ ] 需求/约束 → 步骤 → 验证 → 风险/回滚的映射完整。
- [ ] 依赖与顺序、可执行性、失败恢复和范围已逐项检查。
- [ ] 破坏性动作有回滚、停止条件和恢复验证。
- [ ] 判定与证据一致，`PARTIAL`、`UNSOUND`、`INCONCLUSIVE` 已区分。
- [ ] 没有实施、执行或批准计划，也没有编造步骤和验证结果。

## 常见误区

- 把步骤写得多当成计划可靠。
- 忽略依赖顺序，接受“先发布后测试”或“先删除后备份”。
- 接受破坏性迁移没有回滚、备份或停止条件。
- 把计划评审当成执行结果或发布批准。
- 证据不足时直接判 `SOUND`，而不是 `INCONCLUSIVE`。

## 最佳实践

- 用“需求/约束 → 步骤 → 验证 → 风险/回滚”矩阵驱动评审。
- 对每个高风险步骤要求停止条件、回滚或前滚方案和恢复验证。
- 固定计划版本与证据边界，便于第三方复核。
- 把计划评审与执行后结果评估、变更验证和发布审批分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-implementation-plan-review.md](prompts/ai-implementation-plan-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
