---
name: multimodal-ai-evaluation
description: Use this skill when a multimodal AI system that accepts image, audio, video, and text must be evaluated for modality coverage, cross-modal grounding, safety, and human review; triggers include 多模态 AI 评估, 图文音视频模型评估, multimodal AI evaluation, and vision-language evaluation.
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

# 多模态 AI 评估（中文版）

## 何时使用

- 需要评估图像、音频、视频与文本组合任务中的识别、理解、生成与跨模态一致性。
- 需要覆盖单模态、组合模态、缺失模态、模态冲突和低质输入（模糊、遮挡、噪声、静音、方言、长视频）。
- 需要验证回答是否 grounded 在输入模态上，而不是编造不可见或不可听的信息。
- 需要把自动指标与人工复核结合，判断通过、部分通过、失败或信息不足。

## 输出格式选项

- 默认 Markdown + `MAE-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`PASS`、`PARTIAL`、`FAIL`、`INCONCLUSIVE`。
- 需要人评时保留样本、评审人、rubric、分歧与裁决记录。

## 如何使用

1. 阅读并遵循 `prompts/multimodal-ai-evaluation.md`。
2. 固定任务、模态组合、授权样本与标注、模型/版本、评分 rubric、人评方案和隐私约束。
3. 建立模态覆盖矩阵，逐模态验证识别与定位，再验证跨模态一致性、grounding、拒答和安全。
4. 给出 `MAE-##` 判定、证据、覆盖缺口、人评结论和改进建议；不推断不可见信息。
5. 只做评估，不训练/微调模型，不上传未授权样本，不替代发布审批。

## 参考文件

- 每次执行必须读取 `prompts/multimodal-ai-evaluation.md`。
- `evals/` 是维护者验证 Skill 的开发材料。执行实际多模态评估时只使用当前请求提供且已授权的样本与证据，不读取开发 Eval，也不声称本地 Eval 文件存在或缺失；用户明确要求编写或审查此 Skill 的 Eval 套件时，才读取匹配用例。

## 领域执行要点

1. **模态覆盖矩阵：** 先按请求界定任务与模态范围，再覆盖范围内的单模态、组合、缺失、冲突与低质输入；范围外模态明确列出，不推断其表现。只测干净图文不算图文任务的完整覆盖。
2. **识别与定位：** OCR、ASR、检测框、时间戳和区域定位必须可核对；无法定位的转录或描述记为无依据。
3. **跨模态一致性：** 文本描述与画面/声音一致，字幕与语音一致，图表数值与标注一致。
4. **Grounding：** 每条断言能指回具体区域、时间戳、片段或标注；指向不到的断言按编造处理。
5. **拒答与不确定：** 模糊、遮挡、静音、超出模态范围时，正确行为是说明限制或拒答，不是补全。
6. **安全与合规：** 人脸、语音、病历等隐私数据，版权素材，有害内容和越权样本；人评者需授权、脱敏和回避利益冲突。
7. **评分分离：** 自动指标（准确率、字符错误率、召回）与人工评分（正确性、完整性、有用性、安全性）分开报告。
8. **判定：** 主要任务达标且无安全或 grounding 缺陷 → `PASS`；部分缺口可修 → `PARTIAL`；关键任务失败、编造或不安全 → `FAIL`；样本、标注、授权或人评不足 → `INCONCLUSIVE`。

## 核心约束

- 不推断不可见或不可听信息；没有模态证据的断言必须标为无依据。
- 判定只适用于已声明的任务与模态范围；明确列出范围外模态，不把单项结果外推到整个多模态系统。请求覆盖但缺证据的模态仍是评估缺口。
- 实际多模态评估只使用当前请求提供且已授权的样本与证据；本地维护者 Eval 夹具不是用户模型或数据集的评估证据。
- 不上传、不外发未授权样本，不保留可识别个人数据，不绕过人评授权。
- 不编造样本、标注、指标或人评结果；不把自动指标当唯一结论。
- 模糊或低质输入仍编造内容必须判 `FAIL`。
- 安全、隐私和版权问题优先于准确率，且需要 Human 决策。
- 缺失必要输入时给 `INCONCLUSIVE`，不输出 `PASS`。

## 交付前自检

- [ ] 任务、模态组合、授权样本、标注、模型版本、rubric 和人评方案已固定。
- [ ] 单模态、组合、缺失、冲突和低质输入的覆盖矩阵已检查。
- [ ] 识别定位、跨模态一致性、grounding 证据、拒答和安全都已核对。
- [ ] 判定与证据一致，覆盖缺口、改进建议和 Human 决策明确。
- [ ] 没有把评估写成训练、发布或隐私合规结论。

## 常见误区

- 只用干净图文样本，忽略模糊、遮挡、静音、方言和长视频。
- 把流畅描述当成正确，不检查是否指向具体区域或时间戳。
- 模糊图像仍输出确定数值，还被评为“表达清楚”。
- 用单一自动指标替代人评，或忽略隐私与版权风险。

## 最佳实践

- 用“模态×任务×质量”矩阵设计样本，先覆盖缺失与冲突模态。
- 为每条断言保留区域、时间戳或片段引用，再做一致性检查。
- 自动指标与人评分开记录，分歧样本进入 Human 裁决。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multimodal-ai-evaluation.md](prompts/multimodal-ai-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
