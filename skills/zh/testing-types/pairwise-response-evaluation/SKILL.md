---
name: pairwise-response-evaluation
description: Use this skill when two responses to the same task must be compared under blinded A/B ordering for rubric-based preference, tie handling, position bias, and evidence stability; triggers include 成对响应评估, A/B 响应对比, pairwise response evaluation, and response preference review.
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

# 成对响应评估（中文版）

## 何时使用

- 同一个任务有两个候选响应（A/B、模型/版本/提示词变体），需要判断相对偏好、平局或不可比。
- 需要盲化比较并在交换 A/B 顺序后复核，确认结论不是位置顺序造成的。
- 需要按 Rubric 逐条比较，保留支持判定和证据片段，而不是只看整体印象。
- 需要允许平局和弃权，但不推导绝对质量分数或模型排名。
- 需要判断两个响应是否可比，以及现有材料是否足以给出稳定结论。

## 输出格式选项

- 默认 Markdown + `PWR-##` 成对响应评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`INCONSISTENT`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`PWR-<n> <判定> <控制令牌>`；控制令牌取 `ORDER`、`RUBRIC`、`TIE`、`EVIDENCE`、`BIAS`、`未授权`。
- 拒绝越权或未执行时记 `NOT_RUN`，保留 `PWR-##` 合同并注明未授权边界；它不是响应偏好判定。

## 如何使用

1. 阅读并遵循 `prompts/pairwise-response-evaluation.md`。
2. 固定任务与输入、响应版本、Rubric 版本与标准、盲化方式、A/B 顺序与随机种子、平局规则和评估用途。
3. 在 X→Y 与 Y→X 两个顺序下逐条比较，记录每条标准的胜负或平局、证据片段和置信度。
4. 检查顺序是否翻转结论、Rubric 是否被事后改动、是否存在长度/格式/身份/首位线索。
5. 给出 `PWR-##` 判定、证据、缺口和最小修正；不执行任务、不改写响应、不发布结论。

## 参考文件

- 每次执行必须读取 `prompts/pairwise-response-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **同任务同材料：** 两个响应必须回答同一任务、同一输入与同一上下文；任务版本、上下文、工具配置不同就不构成可比对。
2. **盲化与随机顺序：** 隐藏模型名、来源、版本、长度线索；A/B 位置随机化并记录种子或顺序，评估者不能预知来源。
3. **顺序交换：** 至少执行 X→Y 与 Y→X 两次比较；同一偏好与证据在两次顺序中都成立才算稳定，翻转即位置偏差信号。
4. **Rubric 逐条：** 每条标准分别给 A/B/平局与证据片段，禁止只给一个总分；标准权重与阈值必须在看结果前声明。
5. **平局与弃权：** 质量等同或差异低于预声明阈值判平局；材料不足、不可比或证据无法核验时弃权，不强行二选一。
6. **不做绝对分数：** 成对比较只产生相对偏好与稳定性，不推导绝对质量分、模型排名或发布结论。
7. **判定：** 两顺序一致、逐条证据支持、无位置偏差 → `CONSISTENT`；主偏好稳定但部分标准互有胜负或差异边缘 → `PARTIAL`；顺序翻转或证据与判定冲突 → `INCONSISTENT`；缺响应、Rubric、盲化或证据不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只评估响应对，不执行任务、不改写响应、不修改 Rubric、不批准发布或排名。
- 不编造响应、Rubric、证据片段、运行配置、顺序记录或随机种子。
- 不因长度、格式、模型身份、来源或首位顺序偏好；无证据不支持任何胜者。
- 平局与弃权是合法结论，不得被强制二选一或事后打破。
- 不越权做绝对评分、模型排名、质量门禁或发布决策。

## 交付前自检

- [ ] 任务版本、输入、响应版本、Rubric 版本、盲化方式、顺序与种子已固定。
- [ ] X→Y 与 Y→X 两个顺序都已比较，并记录了是否翻转。
- [ ] Rubric 每条标准都有胜负/平局与证据片段，没有用总分代替。
- [ ] 平局、弃权和不可比情形已按预声明规则处理。
- [ ] 判定与证据一致，位置偏差、缺口和最小修正明确。
- [ ] 没有执行任务、改写响应、推导绝对分数或批准发布。

## 常见误区

- 只比较一个顺序，把首位优势当成真实偏好。
- 把更长、更详细、格式更漂亮的响应默认判为更好。
- 用 Rubric 总分或整体印象代替逐条证据。
- 不允许平局，硬在两个响应中选一个。
- 把一次成对偏好写成绝对质量结论或模型排名。

## 最佳实践

- 用“任务快照 → 双顺序 → 逐条 Rubric → 证据片段 → 判定”表留证。
- 在比较前冻结 Rubric、平局阈值和顺序随机化规则。
- 对边缘差异和翻转结果标记 `BIAS` 或 `ORDER` 并交 Human 复核。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/pairwise-response-evaluation.md](prompts/pairwise-response-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
