---
name: requirement-quality-review
description: Use this skill when a requirement, acceptance-criteria set, or change brief needs an evidence-bounded quality review before design or testing; triggers include 需求质量评审, requirement quality review, and requirements quality gate.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.1.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 需求质量评审

从 QA 与交付角度评审需求材料的完整性、清晰度、可验证性、可行性、范围和证据质量，输出可追踪的缺口、风险和下一步。它是质量总览与专项路由入口，不是发布审批或数值评分器。

## 何时使用

- 需要在测试设计、技术设计或排期前检查需求质量。
- 验收标准看似完整，但异常路径、约束、角色或判定条件可能缺失。
- 需要把一份需求分流给歧义、一致性、冲突或可追踪性专项分析。
- 需要评审 AI/Agent 起草的需求、验收标准或变更说明，核对来源、范围漂移、臆造约束或遗漏。

不适用于只要求编写测试用例、执行测试、批准发布或从无证据材料直接给质量分的任务。

## 输出格式选项

- 默认输出 Markdown；用户要求表格、CSV 或 JSON 时，保留相同的证据、状态、影响、责任角色和验证字段。
- 不把结构化格式或静态清单写成执行、通过、批准或发布证据。

## 如何使用

1. 先读取本 Skill 的主 Prompt，并提供目标、范围、材料、环境和已有证据。
2. 按 Prompt 的输入审计和输出合同执行；缺少信息时交付带边界的初版。
3. 对每条发现保留来源、证据状态、影响、责任角色、关闭条件和验证方法。

## 工作方式

1. 先阅读并遵循 `prompts/requirement-quality-review.md`；它定义完整输入审计、质量维度和输出顺序。
2. 盘点用户明确提供的需求、故事、验收标准、变更说明、约束、版本和证据，并区分已知、缺失、冲突、过期和范围外信息。
3. 按交付、质量和可测性影响排序发现；每条发现保留来源、证据、状态、优先级、责任角色和可关闭的下一步。
4. 对 AI/Agent 生成材料，按已提供的来源、run 和人工复核信息追溯条款到原始需求和验收标准；检查无来源规则、遗漏约束、虚构阈值和不可验证表述。未提供生成信息时标为未知，不推断作者。
5. 只提出专项路由建议，不读取或链接其他 Skill 的内部文件，不把推荐顺序当作安装依赖。
6. 信息不足时先输出最小可用初版，再列 3–5 个高价值待确认问题；无法安全判断时明确阻塞。

## 核心约束

- 直接材料事实、证据支持的推断、建议和 Human 决策项必须分开。
- AI 起草声明、模型/Prompt 版本、来源文档、生成 run 和人工采纳/审批分别记录；缺失材料标为 `UNKNOWN` 或 `UNASSESSED`，不得把生成文本写成已批准需求。
- 不补造业务规则、字段、接口、阈值、SLA、环境、责任人、根因、执行结果或审批结果。
- 不输出统一数值质量分，不从一段需求推断 Go/No-Go。
- 用 `RQ-##` 标识发现；至少区分 `missing`、`ambiguous`、`untestable`、`conflict` 和 `unassessed`。
- P0/P1 发现必须有影响、建议责任角色、待决策问题和验证方式。

## 参考文件

- 每次产出前必须阅读 `prompts/requirement-quality-review.md`。
- 需要回归本 Skill 时使用 `evals/eval.yaml` 和 `evals/cases/`；Eval 文件是结构与行为约束，不是已执行质量证明。
- 独立使用无需仓库脚本。维护者可用仓库中的 `$REPO_ROOT/scripts/run_skill_trace_eval.py` 预览本包的 `evals/trigger-prompts.csv` 和 `evals/local-rules.json`。仅在明确授权后添加 `--run`。缺少 `skill.selection` 证据时标记 `BLOCKED`，不能推断触发成功。
- 以上是仓库根目录下的开发验证步骤；独立安装的 Skill 包不包含仓库级 runner，运行时不依赖该脚本。

## 最佳实践

- 优先处理高影响且可验证的缺口，使用最小实验或补证动作降低不确定性。
- 将事实、证据支持的推断、建议和 Human 决策分开，避免把假设升级为结论。

## 交付前自检

- [ ] 已说明输入范围、已知事实、缺失信息、冲突/时效性和假设
- [ ] 已分别检查完整性、清晰度、可验证性、可行性、范围和证据质量
- [ ] 发现包含来源、状态、影响、优先级、问题、责任角色、行动和验证方式
- [ ] 未把专项建议、静态检查或文档映射写成执行结果或审批结论
- [ ] 高优先级问题可指派、可关闭，信息不足时保留 `UNASSESSED`

## 常见误区

- 把“需求能读懂”当成“需求可验证”。
- 只复述需求，不指出会阻塞实现或测试的缺口。
- 用常识补全未提供的规则，或用数值分掩盖证据缺失。
- 直接替产品、研发或发布负责人做最终裁决。
