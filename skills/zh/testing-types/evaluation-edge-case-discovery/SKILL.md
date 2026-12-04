---
name: evaluation-edge-case-discovery
description: Use this skill when an existing model or agent evaluation suite must be checked for missing boundary, rare, ambiguous, and combination cases, with discovery evidence, risk ranking, deduplication, and a coverage verdict; triggers include 评估边缘用例发现, 边缘用例发现, evaluation edge case discovery, and eval edge case review.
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

# 评估边缘用例发现（中文版）

## 何时使用

- 需要从任务分布、历史失败、事故和边界规则中发现现有评测集缺失的边缘用例。
- 需要判断边界、稀有、歧义和组合场景是否被覆盖，而不是只看评测用例条数。
- 需要给候选边缘用例标注发现证据、风险、去重簇和覆盖状态。
- 需要把高风险缺口排序后交给后续用例设计或评测扩展，而不直接写完整用例。

不适用于产品需求边缘场景枚举、编写完整测试用例、评审已有用例质量、执行评测或计算整体覆盖率；也不声称发现所有边界。

## 输出格式选项

- 默认 Markdown + `EEC-##` 边缘用例发现合同；表格或 JSON 保留相同字段与判定。
- 判定枚举：`COVERED`、`PARTIAL`、`GAP`、`INCONCLUSIVE`；拒绝越权执行时用 `NOT_RUN`。
- 每条发现以令牌行结束：`EEC-<n> <判定> <控制令牌>`；控制令牌取 `BOUNDARY`、`RARE`、`AMBIGUOUS`、`EVIDENCE`、`RISK`、`DEDUP`、`COVERAGE`、`未授权`。
- `COVERED` 用 `COVERAGE`，`INCONCLUSIVE` 用 `EVIDENCE`，拒绝越权用 `NOT_RUN 未授权`，其余情况从 `BOUNDARY`、`RARE`、`AMBIGUOUS`、`RISK`、`DEDUP` 中选一个。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-edge-case-discovery.md`。
2. 固定评测目标、任务分布、历史失败、边界规则、现有评测集版本和证据来源。
3. 按边界、稀有、歧义和组合类别提出候选，并保留发现证据与不确定状态。
4. 对候选做去重、风险排序和现有用例覆盖映射，输出 `EEC-##` 判定。
5. 不写入评测仓库、不执行评测、不批准覆盖率或发布；越权请求输出 `NOT_RUN`。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-edge-case-discovery.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **基线：** 固定评测目标、任务分布、现有用例版本、历史失败和边界规则；基线不明时不能给 `COVERED`。
2. **边界：** 检查空输入、最大/最小长度、数值极值、零值、阈值、Unicode、时区、精度、分页和并发边界。
3. **稀有：** 识别低频但高影响的长尾意图、稀有语言、罕见工具、权限状态、降级依赖和异常环境。
4. **歧义与组合：** 检查模糊指令、冲突约束、多轮上下文、工具失败与重试、顺序依赖和跨能力组合。
5. **发现证据：** 每条例候选绑定来源（失败记录、trace、事故、规格条款、边界规则）和证据状态；不编造未观察到的失败。
6. **风险：** 按影响 × 可能性排序，区分阻断性高风险缺口与低风险补充；大量低风险用例不能掩盖高风险未覆盖。
7. **去重：** 同一风险只改措辞或换参数视为重复；按风险簇归并，保留一个规范候选并记录合并来源。
8. **覆盖映射：** 把义务/风险映射到现有用例；区分已覆盖、部分覆盖、缺口和无法判定，重复用例不增加覆盖。
9. **判定：** 高风险边界/稀有/歧义场景有用例证据且无关键缺口 → `COVERED`；有可补缺口 → `PARTIAL`；高风险场景缺用例 → `GAP`；材料不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只发现、归并和排序边缘用例候选；不编写完整用例、不修改评测集、不执行评测、不批准覆盖率或发布。
- 不声称穷尽边界；明确记录未覆盖的维度、未知风险和发现停止条件。
- 不编造历史失败、trace、事故、边界阈值或覆盖证据；事实、推断、候选和 Human 决策分开。
- 只改措辞或参数的候选必须去重，不能用来抬高覆盖结论。
- 缺少任务分布、现有用例或证据来源时不能判 `COVERED`，先给 `INCONCLUSIVE` 或请澄清。
- 拒绝写入、执行、删除或批准时输出 `NOT_RUN` 并说明未授权边界。

## 交付前自检

- [ ] 评测目标、任务分布、现有用例版本、历史失败和边界规则已固定。
- [ ] 边界、稀有、歧义和组合四类候选都有覆盖或明确缺口。
- [ ] 每条例候选有发现来源、证据状态、风险等级和去重簇。
- [ ] 覆盖映射与判定一致，重复候选已归并。
- [ ] 已声明非穷尽边界、未知维度和停止条件。
- [ ] 没有写入、执行、删除或批准；越权请求已拒绝。

## 常见误区

- 只按用例数量判断覆盖，忽略高风险边界和稀有场景。
- 把同义改写或换参数当成新边缘用例。
- 没有来源就断言“历史发生过”或“用户会这样输入”。
- 用大量低风险用例掩盖未覆盖的高风险场景。
- 把边缘用例发现写成完整用例设计或覆盖通过结论。

## 最佳实践

- 用“分布 → 边界 → 稀有 → 歧义/组合 → 证据 → 风险 → 去重 → 覆盖”矩阵驱动发现。
- 为每个候选保留风险簇 ID、来源、证据状态和合并记录。
- 先列出未知与不可判定项，再给覆盖判定。
- 让第三方仅凭候选表、风险规则和现有用例映射即可复核判定。
