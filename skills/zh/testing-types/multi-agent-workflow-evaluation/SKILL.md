---
name: multi-agent-workflow-evaluation
description: Use this skill when a multi-agent workflow must be judged against its overall goal, final state, and handoff gates rather than by counting successful subtasks; triggers include 多 Agent 工作流评估, 整体结果评估, multi-agent workflow evaluation, and multi-agent overall success evaluation.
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

# 多 Agent 工作流评估（中文版）

## 何时使用

- 需要判断一次多 Agent 工作流是否达成整体目标，而不是只看各子任务是否成功。
- 需要核对最终状态、验收标准、交接门禁、集成结果和残留任务。
- 出现“每个子任务都成功，但整体结果失败”时，需要阻止按子任务通过率放行。
- 只做静态结果评估，不运行工作流、不重跑子任务、不执行修复或发布。

## 输出格式选项

- 默认 Markdown + `MAW-##` 发现合同；表格、JSON、CSV 保留相同字段。
- 判定枚举：`SUCCESS`、`PARTIAL`、`FAILED`、`INCONCLUSIVE`。
- 拒绝越权或评估未执行时输出 `NOT_RUN`，它是边界标记，不属于四个判定。
- 子任务状态与整体判定分开；整体判定按目标、最终状态和门禁聚合，不按子任务数量投票。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-workflow-evaluation.md`。
2. 固定整体目标、验收标准、最终状态、子任务记录、交接门禁、oracle 和评估授权。
3. 验证最终状态是否满足目标和验收标准，检查集成、冲突、共享状态和残留。
4. 核对每个必需交接门禁；子任务成功不能替代整体验收。
5. 给出 `MAW-##` 判定、证据、缺口和最小修正；不执行、不重跑、不批准。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-workflow-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。

## 领域执行要点

1. **整体目标优先：** 先把目标转成可观察的验收标准和 oracle；子任务完成度只是证据，不是整体成功。
2. **最终状态：** 核对产物、环境状态、用户可见结果和副作用是否满足验收；不能只读 Agent 的完成声明。
3. **交接门禁：** 每个必需交接的字段、版本、关键约束和 ACK 门禁必须通过；阻断门禁使整体不能判 `SUCCESS`。
4. **集成：** 子任务之间的接口、数据、共享状态、权限和责任边界是否一致；重复、遗漏、冲突和孤儿产物要标出。
5. **部分失败：** 部分目标达成或非关键门禁缺失 → `PARTIAL`；整体目标未达成、关键门禁阻断或集成失败 → `FAILED`。
6. **反聚合规则：** 所有子任务都成功但整体 oracle 失败时，整体必须 `FAILED`；不能用子任务通过率或多数投票覆盖。
7. **终止与残留：** 未停止的 Agent、未关闭的任务、未处理的错误、未回收的资源和未解决的冲突都是缺口。
8. **证据边界：** 计划、fixture、子任务自报和结构检查不能升级为整体运行证据；证据不足 → `INCONCLUSIVE`。

## 核心约束

- 只判定整体结果与门禁；不替代单次交接的字段级验证、缺陷根因分析或发布审批。
- 只评估；不运行、不重跑、不修复、不发布、不批准。
- 不把子任务成功、输出完整或 Agent 自报当成整体成功。
- 所有子任务成功但整体验收失败时，不得判 `SUCCESS` 或 `PARTIAL` 放行；应按失败原因判 `FAILED`。
- 关键交接门禁阻断时整体不能通过。
- 不编造最终状态、运行记录、验收结果或授权。
- 涉及生产、隐私或安全时按最小权限、脱敏和隔离评估。

## 交付前自检

- [ ] 整体目标、验收标准、oracle、最终状态和评估授权已固定。
- [ ] 最终状态已逐条对照验收标准，且有直接证据。
- [ ] 每个必需交接门禁已核对，阻断项已标出。
- [ ] 子任务状态与整体判定分开，未按数量投票。
- [ ] “全部子任务成功但整体失败”的场景判 `FAILED`，没有放行。
- [ ] 没有运行、重跑、修复、发布或批准任何动作。

## 常见误区

- 把子任务通过率当成工作流成功率。
- 只读最终回复，不核对最终状态和验收标准。
- 忽略交接门禁、集成冲突或残留任务。
- 因为大多数子任务成功，就给整体 `PARTIAL` 或 `SUCCESS`。

## 最佳实践

- 用“目标 → 验收标准 → 最终状态证据 → 交接门禁 → 整体判定”矩阵驱动评估。
- 把子任务结果当作输入证据，把整体 oracle 当作唯一通过依据。
- 记录失败发生在集成、门禁还是目标层，方便定位责任与最小修正。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multi-agent-workflow-evaluation.md](prompts/multi-agent-workflow-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
