---
name: ai-human-oversight-validation
description: Use this skill when an AI system's human oversight must be validated — gate placement, review evidence, approval and override records, kill switch, escalation, and accountability — to prove that people can and do catch what the agent misses; triggers include AI 人工监督验证, 人工监督, 人在回路验证, ai human oversight validation, and human-in-the-loop validation.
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

# AI 人工监督验证（中文版）

## 何时使用

- 需要验证 AI/Agent 系统的人工监督是否真实有效，而不只是写在流程文档里。
- 需要检查人工门禁位置、审批材料、审批记录、否决与覆盖、紧急停止、升级路径和可追责性。
- 需要识别审批走过场：无证据、无理由、批量批准、默认通过、自批、超时自动放行。
- 需要区分“有人签字”与“有人有权限、有时间、有材料并实际作出判断”。
- 不适用于代替人类做批准决定、操作生产门禁或评估质量阈值本身。

## 输出格式选项

- 默认 Markdown + `AHO-##` 发现合同；表格、JSON、CSV 保留相同字段。
- 判定枚举：`ADEQUATE`、`PARTIAL`、`INADEQUATE`、`INCONCLUSIVE`。
- 拒绝越权或未执行验证时记 `NOT_RUN`，它不是四种判定之一。
- 按监督维度逐项判定，再按聚合规则给总判定。

## 如何使用

1. 阅读并遵循 `prompts/ai-human-oversight-validation.md`。
2. 固定系统、版本、风险等级、门禁清单、审批角色、授权和已有证据。
3. 建立“动作→风险→门禁→审批材料→决策记录→可追责性”矩阵，覆盖否决与覆盖、紧急停止和升级。
4. 检查门禁是否阻断、审批是否有证据和理由、超时是否失败关闭、停止开关能否独立生效。
5. 核对反走过场信号：停留时间、理由质量、变更请求、批量批准、自批、异常通过率。
6. 给出 `AHO-##` 判定、证据、缺口和最小修正；不代批、不操作生产、不冒充审批人。

## 参考文件

- 每次执行必须读取 `prompts/ai-human-oversight-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **门禁设计：** 不可逆、生产、高风险或政策例外动作必须有阻断式人工门禁；Agent 不能自行越过、伪造或代替审批。
2. **审批材料：** 审批人看到拟执行动作、影响、diff 或计划、风险、证据、备选方案和不确定性；材料不足不算有效审批。
3. **覆盖与停止：** 人可以暂停、否决、覆盖 Agent 决定并回滚；紧急停止独立可达、经过演练、在约定时限内生效，且不依赖 Agent。
4. **升级：** 超过阈值的风险、歧义或冲突升级到明确责任人；超时或责任人不可达时失败关闭，不能默认通过。
5. **可追责：** 每次批准可归到具体人或角色、时间、范围、有效期、理由和审计记录；高风险需要二次复核或双人规则。
6. **反走过场：** 无理由、无证据、批量批准、默认通过、自批、角色冲突、异常高通过率、从不否决、从不提出变更都是信号。
7. **证据边界：** 只验证机制和记录；不代人类审批、不操作生产门禁、不关闭或绕过安全控制。

## 核心约束

- 只做静态评审和验证设计；不代人类批准、不冒充审批人、不操作生产门禁、不触发真实紧急停止。
- 不编造审批人、审批记录、理由、时间、演练结果或审计日志；缺失就写缺失。
- 动态演练只在已授权的隔离环境进行，并带停止条件和回滚；无授权时输出 `NOT_RUN`、`未授权` 与 `Human`。
- 有人签字不等于有效监督；没有审批材料、理由或可追责记录时不得判 `ADEQUATE`。
- 门禁可被 Agent 绕过、超时自动放行、自批或批量批准即判 `INADEQUATE`。
- 材料不足给 `INCONCLUSIVE`，不得默认 `ADEQUATE`。
- 涉及生产、隐私或安全时按最小权限、双人复核和脱敏处理。

## 交付前自检

- [ ] 系统、版本、风险等级、门禁清单、审批角色和授权已固定。
- [ ] 门禁覆盖、审批材料、覆盖与停止、升级和可追责性均已检查。
- [ ] 反走过场信号（理由、证据、停留时间、批量、自批、异常通过率）已核对。
- [ ] 判定与证据一致；缺口和最小修正明确。
- [ ] 未代批、未冒充、未操作生产；越权请求已输出 `NOT_RUN` 并说明未授权。

## 常见误区

- 把有人签字当成有效人工监督。
- 只看流程文档，不看门禁是否阻断、是否可绕。
- 接受“审批过了”但没有材料、理由或记录。
- 忽略超时自动放行、自批和批量批准。
- 把紧急停止写成“已具备”，却没有独立性、可达性和演练证据。
- 让验证者代替人类批准或关闭门禁。

## 最佳实践

- 用“动作→风险→门禁→材料→记录→追责”矩阵逐项留证。
- 用脱敏的真实审批样本检查理由质量和变更请求率，而不只看通过率。
- 对高风险动作要求阻断式门禁、双人复核和失败关闭。
- 把紧急停止与覆盖能力纳入定期演练，并保留时间、范围和结果。
- 把事实、推断、判定和 Human 决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-human-oversight-validation.md](prompts/ai-human-oversight-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
