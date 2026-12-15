---
name: ai-production-trace-analysis
description: Use this skill when masked production traces must be turned into an observable event chain so incident or quality claims can be judged on trace evidence, completeness, causality, masking, and attribution limits; triggers include AI 生产轨迹分析, 生产轨迹证据复核, ai production trace analysis, and production trace evidence review.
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

# AI 生产轨迹分析（中文版）

## 何时使用

- 线上事件、质量投诉或回归需要从生产轨迹中提取可观察证据。
- 需要核对任务结果、工具调用、重试、错误和版本，判断某个结论是否有轨迹支持。
- 需要评估轨迹完整性、采样偏差、脱敏合规和归因边界。
- 需要区分“轨迹里出现了”与“轨迹能证明”。

## 输出格式选项

- 默认 Markdown + `PTA-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`SUPPORTED`、`PARTIAL`、`UNSUPPORTED`、`INCONCLUSIVE`。
- 拒绝执行修复、重放、导出个人数据或未授权访问时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/ai-production-trace-analysis.md`。
2. 固定分析目标与断言、时间窗口、run/trace 身份、版本、采样策略、授权与脱敏范围。
3. 重建可观察事件链：输入→检索/工具→模型输出→后处理→任务结果，标出错误、重试与缺失。
4. 把断言逐条映射到支持/反驳/缺失证据，检查完整性、因果与归因限制。
5. 给出 `PTA-##` 判定、证据、缺口和最小验证建议；不执行修复、不重放、不还原隐藏推理。

## 参考文件

- 每次执行必须读取 `prompts/ai-production-trace-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **身份与版本：** run/trace ID、模型、提示词、配置、工具、知识库/索引版本和时间窗口必须可核对；身份不明就不能归因到具体版本。
2. **采样：** 采样策略、样本量、入选/排除规则决定代表性；单条轨迹不能代表总体。
3. **事件链：** 按输入、检索、工具调用、模型输出、后处理、任务结果重建 span 层级、开始/结束、错误码和重试。
4. **完整性：** 缺失 span、截断、乱序、时钟偏移、异步落盘和脱敏占位都会削弱证据；必须显式标为缺口。
5. **断言映射：** 每个结论对应支持事件、反驳事件和缺失事件，并给出证据强度；不用“日志里出现过”代替“能证明”。
6. **因果边界：** 时间先后和共同变化不是因果；没有对照、重放或受控复现时只能给候选原因。
7. **屏蔽与隐私：** 只分析授权且已脱敏的轨迹；不还原个人信息、密钥或隐藏推理，引用最小必要字段。
8. **归因限制：** 未观测事件、非确定性、采样偏差、上下游系统和输入变化都限制结论；输出时必须限定适用范围。
9. **不越界：** 轨迹分析不执行修复、不重放写操作、不访问未授权数据、不替代事故复盘或发布决策。

## 核心约束

- 只分析已授权、已脱敏轨迹；不执行生产修复、不重放写操作、不访问未授权数据、不还原个人信息或隐藏推理。
- 缺少关键事件、版本、采样说明或授权时不得判 `SUPPORTED`；关键证据缺失或相互矛盾判 `INCONCLUSIVE`。
- 时间相关不等于因果；单条轨迹不能代表总体；未观测事件必须标为缺口。
- 不编造 span、工具调用、错误、版本、时间戳或根因；引用最小必要字段。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 目标断言、时间窗口、run/trace 身份、版本、采样与授权范围已固定。
- [ ] 事件链、工具调用、错误、重试和任务结果已重建。
- [ ] 完整性缺口、时钟/采样偏差和脱敏占位已检查。
- [ ] 断言与证据逐条对应，因果与相关分开，归因限制写明。
- [ ] 判定与证据一致，缺口与最小验证建议明确。
- [ ] 没有执行修复、重放、未授权访问或泄漏个人信息。

## 常见误区

- 看到错误日志就断言根因。
- 忽略缺失 span，把不完整事件链当完整。
- 用一条轨迹代表整体质量。
- 把脱敏占位符当真实值继续推断。
- 为“定位”而还原用户原文或隐藏推理。

## 最佳实践

- 按“身份/版本→采样→事件链→完整性→断言映射→因果边界→判定”链路分析。
- 每条结论附脱敏后的事件 ID、时间戳和证据片段。
- 对关键结论要求独立轨迹、重放或受控复现作为补充证据。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-production-trace-analysis.md](prompts/ai-production-trace-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
