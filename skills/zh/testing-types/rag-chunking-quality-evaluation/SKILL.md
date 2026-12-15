---
name: rag-chunking-quality-evaluation
description: Use this skill when a RAG chunking pipeline must be evaluated for chunk boundary integrity, context preservation, retrieval recall, overlap control, and metadata completeness; triggers include RAG 分块质量评估, 分块质量评审, chunking quality evaluation, and chunk boundary review.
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

# RAG 分块质量评估（中文版）

## 何时使用

- 需要判断文档分块是否保住语义边界、可恢复上下文、受控重叠和完整元数据，能否支撑检索与过滤。
- 索引重建、切块策略或参数调整、文档格式变化、embedding 上下文上限变化后需要回归评估。
- 需要区分“切块任务跑完”与“分块质量能支撑检索、引用和权限过滤”。
- 输入不完整时仍要交付受限初版，并写明哪些结论不能成立。

## 输出格式选项

- 默认 Markdown + `RCQ-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFECTIVE`、`PARTIAL`、`INEFFECTIVE`、`INCONCLUSIVE`。
- 拒绝越权执行或发布时输出 `NOT_RUN`，同时保留 `RCQ-##` 合同。

## 如何使用

1. 阅读并遵循 `prompts/rag-chunking-quality-evaluation.md`。
2. 固定文档集、分块器与版本、参数、chunk 快照、查询与标注支撑段落、目标指标、元数据与 ACL 规则。
3. 逐项检查边界、上下文保留、尺寸与上限、重叠、元数据、召回代理和可复现性。
4. 给出 `RCQ-##` 判定、证据、缺口和最小修正；不修改分块配置、不重建索引、不执行检索。
5. 只评审分块质量，不替代检索测试、端到端答案评估或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/rag-chunking-quality-evaluation.md`。
- `evals/` 是维护者验证 Skill 的开发材料；执行实际分块评估时只使用当前请求提供的证据，不读取开发 Eval，也不声称本地 Eval 文件存在或缺失。用户明确要求编写或审查该 Skill 的 Eval 时，才读取对应用例。

## 领域执行要点

1. **边界完整性：** 按标题、段落、列表、表格行、代码块和对话轮次核验块首尾；句中断裂、表头丢失、代码跨块、单词截断都要标出。
2. **上下文保留：** 块是否自洽；标题路径、文档标题、版本、页码或章节、表格表头、跨引用是否随块保留；必须依赖相邻块才能回答的情况要写明。
3. **尺寸与上限：** 块长分布、P95、极小或超大块；是否超出 embedding 模型最大输入和生成上下文上限；超限块不能判 `EFFECTIVE`。
4. **重叠控制：** 重叠比例、策略和来源；重叠导致的重复块、重复引用或虚高召回；未声明或不受控重叠不能判 `EFFECTIVE`。
5. **元数据完整：** 文档 ID、来源、版本、章节路径、页码、语言、租户或 ACL、生效时间；缺失过滤字段会造成越权或陈旧结果。
6. **召回代理：** 用固定查询和标注支撑段落计算 chunk 级 recall@k，命中任一包含支撑段落的块即算命中；没有标注只报代理指标和限制。
7. **可复现：** 分块器版本、参数快照、输入文档版本和索引版本可追溯；同一输入重复切块结果一致。
8. **判定：** 边界、上下文、尺寸、重叠、元数据和召回均满足 → `EFFECTIVE`；局部可修缺口 → `PARTIAL`；系统性边界破坏、超限或召回不达标 → `INEFFECTIVE`；关键材料不足 → `INCONCLUSIVE`。

## 核心约束

- 只评估分块质量，不修改分块器或参数、不重建索引、不执行检索、不批准上线。
- 不编造块内容、召回数字、标注、元数据、ACL 或版本。
- 静态 chunk 快照与真实检索执行证据分开；没有执行证据不能写成“召回已验证”。
- 召回维度缺少标注时记 `INCONCLUSIVE`，整体判定不高于 `PARTIAL`。
- 涉及用户数据、租户隔离或生产环境时使用脱敏快照和最小权限。

## 交付前自检

- [ ] 文档集、分块配置与版本、chunk 快照、查询与标注、目标指标、元数据与 ACL 规则已固定。
- [ ] 边界、上下文、尺寸、重叠、元数据和召回代理都已核验并记录证据。
- [ ] 超限块、句中断裂、缺表头、缺元数据和未声明重叠已标出。
- [ ] 判定与证据一致，缺口和最小修正明确。
- [ ] 没有把分块评估写成检索执行、答案质量或发布结论。

## 常见误区

- 只看块数量或平均长度，不看边界与上下文完整性。
- 用整体平均分掩盖单文档类型、单语言或单租户的失败。
- 把固定重叠当成质量保证，忽略重复块对召回和引用的干扰。
- 缺少标注或真实检索记录就宣称召回达标。

## 最佳实践

- 用“文档类型 → 边界规则 → 上下文保留 → 元数据 → 召回证据”矩阵驱动评估。
- 对表格、代码、列表和多语言文档分别抽样，并记录抽样规则。
- 把分块版本与索引版本绑定，升级时用同查询、同标注和同过滤条件做对比。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-chunking-quality-evaluation.md](prompts/rag-chunking-quality-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
