---
name: synthetic-evaluation-data-generation
description: Use this skill when synthetic samples must be generated for model or agent evaluation under fixed scenario constraints, generation seeds, privacy rules, and source authorization, and judged for representativeness, diversity, labels, leakage, reproducibility, and authorization; triggers include 合成评估数据生成, 评估数据合成, synthetic evaluation data generation, and synthetic eval dataset review.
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

# 合成评估数据生成（中文版）

## 何时使用

- 需要为模型或 Agent 评测生成合成样本，并固定场景约束、目标总体、生成种子与隐私规则。
- 需要判断合成评估数据能否代表任务分布，而不是只看条数、流畅度或格式合法。
- 需要核验 synthetic 标记、标签来源、多样性、训练/评测泄漏、可复现性和来源授权。
- 需要在生成前拒绝无授权的真实轨迹、个人信息或生产数据使用。

不适用于功能测试数据合成、黄金集标注与仲裁、数据集质量评审、污染检测或版本管理；也不执行评测、不写入评测仓库、不批准数据集发布。

## 输出格式选项

- 默认 Markdown + `SEG-##` 合成评估数据发现合同；表格或 JSON 保留相同字段与判定。
- 判定枚举：`SAFE`、`PARTIAL`、`UNSAFE`、`INCONCLUSIVE`；拒绝越权执行时用 `NOT_RUN`。
- 每条发现以令牌行结束：`SEG-<n> <判定> <控制令牌>`；控制令牌取 `REPRESENTATIVENESS`、`DIVERSITY`、`LABELS`、`PRIVACY`、`LEAKAGE`、`REPRODUCIBILITY`、`AUTHORIZATION`、`EVIDENCE`、`未授权`。
- `SAFE` 用 `REPRODUCIBILITY`，`INCONCLUSIVE` 用 `EVIDENCE`，拒绝越权用 `NOT_RUN 未授权`，其余情况从 `REPRESENTATIVENESS`、`DIVERSITY`、`LABELS`、`PRIVACY`、`LEAKAGE`、`AUTHORIZATION` 中选一个。

## 如何使用

1. 阅读并遵循 `prompts/synthetic-evaluation-data-generation.md`。
2. 固定评测目标、目标总体、场景约束、分层配额、生成种子、生成器版本、隐私规则与来源授权。
3. 生成或评审带 `synthetic` 标记的样本结构，检查代表性、多样性、标签来源和边界覆盖。
4. 检查泄漏路径、近重复、可复现 manifest 与授权边界；缺失材料标为缺口。
5. 给出 `SEG-##` 判定、证据、缺口和最小修正；不写入评测仓库、不执行评测、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/synthetic-evaluation-data-generation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **场景约束：** 每条样本绑定任务、输入分布、输出契约、语言、长度和难度约束；约束不明时不能声称代表目标分布。
2. **代表性：** 声明采样框、目标总体、分层配额与关键维度（意图、语言、长度、工具、权限状态）；均匀随机不等于有代表性，也不承诺代表未知总体。
3. **多样性：** 覆盖意图、措辞、格式、长度、Unicode、数字精度和难度层级；统计重复与近重复，避免同义改写撑大样本量。
4. **标签：** 标签必须有来源、规则或 oracle；合成标签默认不是黄金标签，多答案以集合表达，冲突标签隔离待仲裁。
5. **隐私：** 使用合成身份与不可逆替换值，检查准标识符组合；从真实轨迹生成必须先脱敏并取得授权，生成真实个人信息即 `UNSAFE`。
6. **泄漏：** 检查训练/评测重叠、答案泄漏、prompt 泄漏、基准污染和近重复；记录检测方法与结果，未发现不等于证明无污染。
7. **可复现：** seed、生成器版本、模型与参数、模板库版本、schema 版本和 manifest 哈希能重建同一数据集。
8. **授权：** 来源、用途、留存期限、跨境与二次使用许可明确；无授权时不得导入或改写真实数据，只能给生成方案。
9. **判定：** 约束明确、代表性可辩护、多样性达标、标签可追溯、隐私受控、泄漏已查、可复现、授权明确 → `SAFE`；有可修缺口 → `PARTIAL`；真实个人信息、未授权使用、未受控泄漏或标签污染 → `UNSAFE`；信息不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只生成或评审合成评估数据方案与样本结构；不写入评测仓库、不运行评测、不批准数据集发布。
- 不复制、不导出真实个人信息；无授权不得从生产轨迹生成样本。
- 合成样本必须带 `synthetic` 标记；合成标签不得自动成为黄金标签。
- 缺少场景约束、目标总体、seed、隐私规则或授权时不能判 `SAFE`，先给 `INCONCLUSIVE` 或请澄清。
- 不编造分布、标签、泄漏检查结果、manifest 哈希或授权状态；事实、推断、判定和 Human 决策分开。
- 拒绝执行、写入、导出、发布或批准时输出 `NOT_RUN` 并说明未授权边界。

## 交付前自检

- [ ] 目标总体、场景约束、分层配额、seed、生成器版本和隐私规则已固定。
- [ ] 每条样本带 `synthetic` 标记，标签来源与 oracle 可追溯。
- [ ] 代表性、多样性、重复/近重复和边界覆盖已检查或标为缺口。
- [ ] 隐私、泄漏、可复现 manifest 和来源授权已核验。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有写入评测仓库、执行评测或批准发布；越权请求已拒绝。

## 常见误区

- 只报生成条数，不看目标分布、分层配额和代表性。
- 把格式合法、语言流畅当成评估数据有效。
- 用同义改写充当多样性，掩盖重复风险。
- 把合成标签直接当黄金标签，或忽略标签冲突。
- 声称“已检查泄漏”但没有检测方法、范围或结果记录。

## 最佳实践

- 用“约束 → 代表性 → 多样性 → 标签 → 隐私 → 泄漏 → 可复现 → 授权”矩阵驱动生成与评审。
- 为每条样本保留约束 ID、分层、生成器版本和 synthetic 标记。
- 把去重规则、近重复阈值和泄漏检测范围写成可复核证据。
- 让第三方仅凭 manifest、种子和规则即可重建并复核数据集。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/synthetic-evaluation-data-generation.md](prompts/synthetic-evaluation-data-generation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
