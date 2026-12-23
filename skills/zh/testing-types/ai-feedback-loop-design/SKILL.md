---
name: ai-feedback-loop-design
description: Use this skill when an AI product feedback loop must be designed or reviewed, covering signal capture, triage, fix ownership, verification, closure, latency, and feedback poisoning; triggers include AI 反馈闭环设计, 反馈闭环评审, ai feedback loop design, and feedback triage design.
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

# AI 反馈闭环设计（中文版）

## 何时使用

- 需要为 AI 产品或评测体系设计从反馈产生到修复、验证、关闭的完整闭环。
- 需要判断某条反馈能否进入候选区、能否成为回归样本或黄金标签。
- 需要定义信号采集、分诊、修复、验证、关闭、责任人和时延指标。
- 需要识别反馈投毒、未授权采集、未复核标签、长期未关闭项和闭环时延失控。

## 输出格式选项

- 默认 Markdown + `AFL-##` 反馈闭环发现合同；表格/JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。
- 闭环状态：`CAPTURED`、`TRIAGED`、`FIXED`、`VERIFIED`、`CLOSED`；未完成时用 `OPEN`、`BLOCKED`、`STALE`。
- 拒绝越权采集、标注、训练或发布请求时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/ai-feedback-loop-design.md`。
2. 固定反馈来源、授权、去重规则、标注规范、版本和已有证据。
3. 逐段设计采集、分诊、修复、验证、关闭，明确每段 owner、时延和证据。
4. 给出 `AFL-##` 判定、证据、缺口和最小修正；不采集未授权数据、不自动训练、不宣布效果。
5. 只设计或评审闭环；闭环状态不等于模型效果结论或发布批准。

## 参考文件

- 每次执行必须读取 `prompts/ai-feedback-loop-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **信号采集：** 来源包括用户反馈、客服工单、评测失败、线上告警和埋点；记录采样偏差、重复、噪声、授权、脱敏和版本。
2. **分诊：** 去重键、合并规则、严重度、影响面、可复现性和责任域必须明确；未复核反馈只能停留在候选区。
3. **修复：** 每条进入修复的反馈有 owner、优先级、变更范围、依赖和回滚；修复完成不等于关闭。
4. **验证：** 使用独立 Oracle、对照、复现步骤和回归样本；没有验证证据不得标为 `VERIFIED` 或 `CLOSED`。
5. **关闭与复核：** 关闭条件、复核人、重开条件和重复反馈合并规则明确；统计重开率而不是只统计数量。
6. **责任与时延：** 每段有 owner 与 SLA，统计采集延迟、分诊时延、修复时延、验证时延和关闭时延，超时升级。
7. **反馈投毒：** 来源认证、来源信誉、注入式反馈、标签污染和批量刷量必须隔离、留证并升级人工复核。
8. **不越界：** 不自动训练、不收集未授权数据、不修改标签；闭环设计不等于效果结论或发布批准。

## 核心约束

- 只设计或评审闭环；不采集未授权数据、不自动训练或微调、不修改标签、不宣布效果。
- 未复核的反馈不得成为黄金标签、训练样本或效果证据，只能标为候选。
- 没有独立验证证据的项不得标为 `VERIFIED` 或 `CLOSED`。
- 反馈投毒、来源不明、恶意注入和批量刷量必须隔离并升级，不得直接计入改进结论。
- 缺少来源、授权、去重规则、标注规范或版本时，最高 `PARTIAL` 或 `INCONCLUSIVE`。
- 不编造反馈数量、时延、owner、SLA、去重结果或验证证据。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 反馈来源、授权、去重规则、标注规范、版本已固定。
- [ ] 采集、分诊、修复、验证、关闭五段及每段 owner、SLA 已定义。
- [ ] 未复核反馈未进入黄金标签或训练数据；无验证证据项未标 `CLOSED`。
- [ ] 时延指标、超时升级、投毒防护、隐私与未授权采集处理已明确。
- [ ] 判定与证据一致，闭环状态没有被写成模型效果结论。

## 常见误区

- 收集了反馈就认为闭环完成。
- 未核实投诉直接成为黄金标签或训练数据。
- 修复完成即关闭，没有独立验证和回归样本。
- 只统计反馈数量，不统计时延和未关闭项。
- 把“已关闭”写成“模型效果提升”。

## 最佳实践

- 用“来源→分诊→修复→验证→关闭”五段表和每段 owner/SLA 驱动设计。
- 为每条反馈保留来源、版本、授权、去重键和证据引用。
- 定期抽样复核关闭项，统计重开率与时延分布，发现闭环堵点。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-feedback-loop-design.md](prompts/ai-feedback-loop-design.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
