---
name: rag-failure-diagnosis
description: Use this skill when a RAG answer fails and the failure must be isolated to ingestion, retrieval, rerank, generation, or citation with evidence and remediation; triggers include RAG 失败诊断, 检索增强生成故障定位, RAG failure diagnosis, and RAG root cause isolation.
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

# RAG 失败诊断（中文版）

## 何时使用

- RAG 回答错误、答非所问或引用错误，需要定位故障发生在入库、检索、重排、生成还是引用层。
- 需要把“模型不行”拆成可证实的层内故障，并给出最小、可验证的修复。
- 需要区分相关性差与因果故障，避免凭直觉改 Prompt、换模型或重建索引。
- 已有失败查询、各层输入输出和已知正确证据，需要逐层对照并给出归因。

## 输出格式选项

- 默认 Markdown + `RFD-##` 诊断合同；表格或 JSON 保留相同字段。
- 判定枚举：`DIAGNOSED`、`PARTIAL`、`UNDIAGNOSED`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/rag-failure-diagnosis.md`。
2. 固定失败查询、期望答案、语料与索引版本、五层轨迹、gold evidence、权限与时效、模型/Prompt 版本。
3. 先做入库准入检查，再用受控替换逐层定位首个可证实故障。
4. 给出 `RFD-##` 判定、分层证据、替换实验、修复建议和剩余不确定性；不执行修复。
5. 只做诊断，不替代修复验证、回归或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/rag-failure-diagnosis.md`。
- `evals/` 是维护者验证 Skill 的开发材料。执行实际故障诊断时只使用当前请求提供的轨迹和证据，不读取开发 Eval，也不声称本地 Eval 文件存在或缺失；用户明确要求编写或审查此 Skill 的 Eval 套件时，才读取匹配用例。

## 领域执行要点

1. **五层隔离：** ingestion（解析/切分/嵌入/索引/权限/时效）→ retrieval（召回）→ rerank（排序）→ generation（上下文使用/幻觉）→ citation（引用与归属）；按首个可证实故障层归因。
2. **受控替换：** 固定查询与其他层，每次只替换一层输入（注入 gold chunk、绕过 rerank、替换上下文、重映射引用），观察回答是否恢复；恢复支持该层归因，不恢复则排除。
3. **证据优先：** 每条结论引用具体 chunk ID、相似度/排序、Prompt 版本、引用 span 或日志；没有轨迹时不得猜层。
4. **相关不等于因果：** 召回正确但回答仍错，不能归因检索；引用编号错也不能直接归因生成。
5. **判定：** 故障层被替换实验证实 → `DIAGNOSED`；层已定位但缺关键对照或修复未验证 → `PARTIAL`；各层正常或结论矛盾 → `UNDIAGNOSED`；缺查询、轨迹、gold evidence 或版本 → `INCONCLUSIVE`。
6. **修复最小化：** 给出影响层、验证方法、回滚和观测指标，修复后再回归。

## 核心约束

- 只诊断，不修改索引、语料或生产配置，不执行不可逆重跑。
- 实际故障诊断只使用当前请求提供的轨迹与证据；本地维护者 Eval 夹具不是用户系统的诊断证据。
- 不编造 chunk、得分、排序、引用 span、日志或替换实验结果。
- 相关性差不等于因果故障，单次失败不等于系统缺陷。
- 缺关键轨迹或已知正确证据时给 `INCONCLUSIVE`，不硬判层。
- 隐私、越权或敏感数据按最小必要读取并脱敏。

## 交付前自检

- [ ] 失败查询、期望/实际答案、语料与索引版本、五层轨迹和 gold evidence 已固定。
- [ ] ingestion、retrieval、rerank、generation、citation 五层都已核对。
- [ ] 归因有受控替换证据，且相关性与因果已区分。
- [ ] 判定与证据一致，修复建议最小可验证，剩余不确定性明确。
- [ ] 没有把诊断写成修复执行、回归通过或发布结论。

## 常见误区

- 看到回答差就直接改 Prompt、换模型或重建索引。
- 召回为空就断言检索故障，忽略语料缺失、权限过滤或索引未更新。
- 引用编号错就归因生成，忽略引用层映射错误。
- 用一次失败样本代表整体质量，或把相关性差写成因果故障。

## 最佳实践

- 先做“语料是否包含正确证据”的准入检查，再谈检索与生成。
- 用单变量替换表记录每层实验、输入变化与输出变化。
- 把诊断结论与修复验证分开记录，修复后跑同一查询集回归。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-failure-diagnosis.md](prompts/rag-failure-diagnosis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
