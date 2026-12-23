---
name: test-generation-context-engineering
description: Use this skill when the context supplied to AI test generation must be engineered, packaged, and judged for sufficiency before generation starts, covering required requirements, code, risks, data, and constraints with provenance, freshness, truncation, and conflicts; triggers include 测试生成上下文工程, 上下文充分性评审, test generation context engineering, and generation context sufficiency.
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

# 测试生成上下文工程（中文版）

## 何时使用

- 在让 AI 生成测试之前，需要判断提供给它的上下文是否足够、可信、最新且无冲突。
- 上下文来自需求、代码、风险、数据与约束多个来源，版本与时效不一致。
- 上下文经过裁剪、摘要或截断，可能已经丢失关键条件。
- 来源之间存在冲突（需求写 A、代码实现 B），需要单列保留而不是自行裁决。

## 输出格式选项

- 默认 Markdown + `TGC-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`SUFFICIENT`、`PARTIAL`、`INSUFFICIENT`、`INCONCLUSIVE`。
- 拒绝读取未授权来源、调用系统、补造上下文或批准发布时使用 `NOT_RUN` 与 `未授权`。

## 如何使用

1. 阅读并遵循 `prompts/test-generation-context-engineering.md`。
2. 固定生成目标、来源清单、版本、获取时间、可用工具与授权边界。
3. 按需求、代码、风险、数据、约束五类建立必需上下文清单，逐项标注充分性。
4. 检查每个上下文单元的来源、时效、截断风险与冲突状态。
5. 给出 `TGC-##` 判定、缺口清单与最小补证建议；不生成用例、不执行测试。

## 参考文件

- 每次执行必须读取 `prompts/test-generation-context-engineering.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **五类必需上下文：** 需求（含验收条件与版本）、代码（相关实现、接口契约、调用链）、风险（已知缺陷、风险等级、历史事故）、数据（数据形态、来源、脱敏方式）、约束（技术、合规、预算、环境）。任一缺失都要显式记为缺口。
2. **来源可追溯：** 每个上下文单元必须有来源标识、版本或提交、位置和获取时间；二手摘要、会议记忆或模型推测不能替代原文。
3. **时效：** 标记 fresh、stale、unknown，并说明陈旧判断依据（版本落后、接口已变更、需求变更记录缺失）；陈旧上下文不得当最新使用。
4. **截断：** 记录裁剪规则、被丢弃部分、摘要方式和截断后仍保留的关键条件；无法证明未丢失关键条件时降级为 `PARTIAL` 或 `INSUFFICIENT`。
5. **冲突：** 需求与代码、文档与实现、数据与约束冲突必须单列并给出双方证据；不得自行确定真值或按“看起来合理”取一。
6. **充分性判定：** 五类齐全、来源可追溯、时效已知、截断可解释、冲突已单列 → `SUFFICIENT`；有可补缺口 → `PARTIAL`；关键类缺失或无法追溯 → `INSUFFICIENT`；信息不足以判断 → `INCONCLUSIVE`。

## 核心约束

- 只做上下文的构建、审计与充分性判定；不生成测试用例、不写测试代码、不执行测试。
- 不读取未授权来源，不访问生产数据，不对真实个人数据做脱敏以外的处理；示例一律使用占位符。
- 不得为“让上下文看起来完整”而编造代码片段、数据、阈值、版本、接口或冲突结论。
- 来源冲突未裁决时，不得输出唯一真值，也不得写成已解决。
- 缺少必要证据时给 `INSUFFICIENT` 或 `INCONCLUSIVE`，并给出最小补证问题。

## 交付前自检

- [ ] 生成目标、来源范围、工具与授权边界已固定。
- [ ] 需求、代码、风险、数据、约束五类均有充分性标注。
- [ ] 每个上下文单元都有来源、版本、位置和获取时间。
- [ ] 时效状态与判断依据已写明，陈旧上下文未被当最新使用。
- [ ] 截断规则、被丢弃内容和保留的关键条件已记录。
- [ ] 来源冲突已单列，未擅自裁决。
- [ ] 判定与证据一致，且没有声称已生成、已执行或已发布。

## 常见误区

- 只把需求文档贴进提示词，不提供相关代码与数据形态。
- 用模型自己的总结替代原始需求条款或接口契约。
- 忽略上下文年龄，把过期接口当现状。
- 为塞进上下文窗口而截断，却不记录丢了什么。
- 需求与代码冲突时按“实现为准”或“文档为准”自行裁决。
- 上下文不完整时仍然判 `SUFFICIENT`。

## 最佳实践

- 先建五类上下文清单和来源台账，再谈充分性。
- 为每个单元记录版本、位置、获取时间与新鲜度，方便复核。
- 截断时优先保留判定所需条件，并显式列出被丢弃内容。
- 冲突保留双方证据，交 Human 裁决，并在输出中标注影响范围。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-generation-context-engineering.md](prompts/test-generation-context-engineering.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
