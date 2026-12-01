---
name: business-workflow-testing
description: Use this skill when an end-to-end business workflow must be tested across roles, states, approvals, exceptions, and evidence, with step-level traceability and a blocking verdict; triggers include 业务工作流测试, 端到端业务流程验证, 角色与审批链路测试, business workflow testing, and end-to-end workflow testing.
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

# 业务工作流测试（中文版）

## 何时使用

- 需要验证一条端到端业务路径从触发到终态：谁在什么状态下做什么、经过哪些审批、异常如何处理。
- 需要判断角色权限、状态机、审批链、异常与补偿是否真被覆盖，而不只是页面能点通。
- 需要对多角色、多步骤、跨天或异步的工作流给出可追溯证据与阻断性判定。
- 需要区分“happy path 演示通过”与“业务工作流已被证明可安全完成”。

## 输出格式选项

- 默认 Markdown + `BWT-##` 业务工作流发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`PASS`、`PARTIAL`、`FAIL`、`INCONCLUSIVE`。
- 拒绝越权执行、修改生产业务数据或批准发布时输出 `NOT_RUN` 与 `未授权`，并保留 `BWT-##` 合同。
- 每个步骤写明执行角色、状态前后、输入/输出、证据引用和时间。

## 如何使用

1. 阅读并遵循 `prompts/business-workflow-testing.md`。
2. 固定业务路径、参与角色、状态机、审批规则、异常策略、环境和已有证据。
3. 按步骤核对入口条件、角色权限、状态迁移、审批、异常处理和证据。
4. 给出 `BWT-##` 判定、缺口与最小修正；不执行未授权操作、不改生产数据、不批准发布。
5. 只做工作流测试设计与证据评审，不替代安全测试、性能测试或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/business-workflow-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下匹配的用例。
- 仅当 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不假设缺失资源可用。

## 领域执行要点

1. **路径覆盖：** happy path 与至少一条拒绝、异常或回退分支都要走到终态；只走正向演示不算通过。
2. **角色与权限：** 每个步骤写明执行角色、资源归属和职责分离；越权角色能完成步骤即阻断。
3. **状态机：** 列出合法与非法迁移、终态和幂等；重复提交、并发提交、超时重试不得制造重复业务单。
4. **审批：** 审批人、阈值、会签或签、委托、升级、超时默认值和审计留痕必须验证。
5. **异常与补偿：** 拒绝、取消、部分完成、失败重试、人工干预和回滚或补偿分支要有可执行证据。
6. **证据：** 每步保留业务单号、状态快照、审批记录、时间戳和日志引用；演示截图不能替代状态证据。
7. **判定：** 全路径通过、角色、状态、审批与异常均已验证且证据充分 → `PASS`；存在可修缺口 → `PARTIAL`；核心路径中断、越权审批、状态损坏或无回滚 → `FAIL`；缺路径、角色或证据 → `INCONCLUSIVE`。

## 核心约束

- 只做工作流测试设计、步骤评审和证据核对；不执行未授权操作、不修改生产业务数据、不批准发布。
- 不把页面可点击、接口返回 200 或 happy path 演示当成业务工作流已验证。
- 缺角色定义、状态机、审批规则或步骤证据时不得判 `PASS`，最高 `PARTIAL` 或 `INCONCLUSIVE`。
- 不编造步骤、状态、审批记录、异常结果或证据。
- 涉及生产、隐私或资金时按最小权限、只读和脱敏处理。

## 交付前自检

- [ ] 业务路径、角色、状态机、审批规则、异常策略和环境已固定。
- [ ] 正向路径与拒绝、异常、回退分支都走到终态并留有证据。
- [ ] 角色权限、职责分离和越权尝试已核对。
- [ ] 状态迁移、幂等和并发、重试行为已验证。
- [ ] 审批阈值、超时、升级和审计留痕已核对。
- [ ] 判定与证据一致，且没有把测试写成执行或发布批准。

## 常见误区

- 只看 happy path，忽略拒绝、取消和超时分支。
- 用接口 200 或页面跳转代替状态证据。
- 忽略同一用户多角色或职责分离缺失。
- 审批只看能否点“同意”，不看阈值、委托和超时默认值。
- 失败后没有回滚或补偿仍判通过。

## 最佳实践

- 用“路径 → 步骤 → 角色 → 状态 → 审批 → 证据 → 判定”矩阵驱动测试。
- 每个步骤固定前置状态和成功后状态，失败用例从状态差异反推。
- 为审批和异常分支设计负向用例，并保留审计记录。
- 报告按路径汇总，并保留步骤级证据引用。
