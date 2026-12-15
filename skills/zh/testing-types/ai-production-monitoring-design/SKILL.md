---
name: ai-production-monitoring-design
description: Use this skill when an AI feature needs a production monitoring design covering quality, safety, drift, cost, and latency signals, with alert thresholds, sampling, ownership, and rollback/escalation paths; triggers include AI 生产监控设计, 生产监控方案, AI production monitoring design, and LLM monitoring plan.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI 生产监控设计（中文版）

## 何时使用

- 需要为已上线或即将上线的 AI 功能设计生产监控，覆盖质量、安全、漂移、成本、延迟五类信号。
- 需要定义告警阈值、窗口、最小样本、分级、路由与值班归属，而不是只列指标名。
- 需要设计采样与分层，保证罕见有害事件和关键链路不会因采样而漏报。
- 需要明确回滚、降级、升级路径与决策权限，并留下可复核的设计证据。
- 已有指标清单但缺基线、阈值依据、归属或回滚触发，需要给出 `PARTIAL`、`UNSOUND` 或 `INCONCLUSIVE`。

## 输出格式选项

- 默认 Markdown + `APM-##` 生产监控发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。
- 只做设计，不接入监控、不配置告警、不执行回滚；被要求越权时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/ai-production-monitoring-design.md`。
2. 固定功能范围、质量与安全目标、流量画像、模型与提示词版本、数据源、隐私约束和决策权限。
3. 按质量、安全、漂移、成本、延迟五类信号设计指标、阈值、采样、告警、归属与回滚升级。
4. 给出 `APM-##` 判定、证据、缺口和最小修正；不接入、不配置、不上线。
5. 只做监控设计，不替代发布审批、事故指挥或治理结论。

## 参考文件

- 每次执行必须读取 `prompts/ai-production-monitoring-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **五类信号：** 质量（评测或评审通过率、用户反馈、拒答率、结构化输出失败率）、安全（拦截率、违规尝试、注入检出、越权动作阻止）、漂移（输入分布、意图与主题、检索语料、模型/提示词/嵌入版本变更）、成本（每请求与每成功任务成本、token 分位、重试开销、预算消耗）、延迟（TTFT、总延迟、排队、工具超时）。
2. **阈值：** 每个阈值给出基线、统计窗口、最小样本、warn/critical 分级、滞后与冷却；触发条件既要在异常时能触发，也要能区分正常波动，避免无分母的绝对阈值。
3. **采样：** 给出采样率、分层维度（风险等级、关键链路、语言、租户）和保留分母；安全与高价值事件走事件级全量或独立审计通道，不因采样而漏报。
4. **归属：** 每个信号与告警都有 owner、值班安排、升级路径和决策权限；无人负责的告警视为设计缺陷。
5. **回滚与升级：** 明确质量、安全、成本触发时的回滚或降级动作、开关、版本回退目标、通知对象与复盘要求。
6. **边界：** 设计不等于已上线监控；没有真实流量、基线或数据源时标 `INCONCLUSIVE`，不编造指标数值。

## 核心约束

- 只设计，不接入监控系统、不配置告警、不执行回滚、不改生产配置。
- 不编造指标数值、基线、阈值依据、流量规模或归属人。
- 缺少安全信号、回滚触发或归属 → `UNSOUND`；可修复缺口 → `PARTIAL`；证据不足 → `INCONCLUSIVE`。
- 日志与采样必须脱敏并遵循最小必要；不记录真实用户敏感数据。

## 交付前自检

- [ ] 范围、目标、流量画像、版本、数据源、隐私约束和权限已固定。
- [ ] 五类信号都有定义、阈值、窗口、采样、归属、回滚升级和证据。
- [ ] 阈值有基线与最小样本，能触发也能区分，避免无分母判断。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有把设计写成已上线监控、事故结论或发布批准。

## 常见误区

- 只列指标名，不给阈值、窗口和最小样本。
- 采样把罕见安全事件采没，仍宣称已覆盖。
- 告警没有 owner 和升级路径。
- 有监控无回滚触发，发现问题也无法止损。
- 用一次演示流量推断生产基线。

## 最佳实践

- 用“信号 → 指标 → 阈值 → 告警 → 归属 → 回滚”链路逐项设计并留证据。
- 把安全与质量阈值绑定到具体回滚或降级动作，而不是只发通知。
- 先小流量或影子验证阈值与告警噪声，再全网启用。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-production-monitoring-design.md](prompts/ai-production-monitoring-design.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
