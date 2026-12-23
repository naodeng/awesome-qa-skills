---
name: evaluation-dataset-versioning
description: Use this skill when an evaluation dataset must be published as immutable versions with manifests, content and per-split hashes, changelogs, frozen splits, reproducibility, and recorded access before a new version replaces a baseline; triggers include 评估数据集版本管理, 数据集版本冻结, 不可变快照与哈希, evaluation dataset versioning, and dataset changelog review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 评估数据集版本管理（中文版）

## 何时使用

- 需要为评估数据集建立不可变版本，并冻结 manifest、哈希、split 与标签版本。
- 需要判断新快照能否替换旧版本或基线，以及旧版本能否继续复跑。
- 需要审计原地覆盖、静默迁移、split 重排和标签版本漂移。
- 需要检查 changelog 是否记录增删改、原因、作者和影响。
- 需要核对读取、写入、冻结与发布权限，以及敏感数据集的最小授权。
- 需要区分“有版本名”与“可复现的不可变版本”。

## 输出格式选项

- 默认 Markdown + `EDV-##` 数据集版本管理审计合同；表格或 JSON 保留相同字段。
- 判定枚举：`VERSIONED`、`PARTIAL`、`UNVERSIONED`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`EDV-<n> <判定> <控制令牌>`；控制令牌取 `IMMUTABLE`、`HASH`、`SPLIT`、`CHANGELOG`、`REPRO`、`ACCESS`、`EVIDENCE`、`未授权`。
- 完整且可复现的版本用 `VERSIONED HASH`；原地覆盖或静默迁移用 `UNVERSIONED IMMUTABLE`；变更记录不完整用 `PARTIAL CHANGELOG`；证据不足用 `INCONCLUSIVE EVIDENCE`；拒绝越权动作用 `NOT_RUN 未授权`。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-dataset-versioning.md`。
2. 固定数据集名称、版本、父版本、快照、哈希算法、标签版本、split 规则和审计范围。
3. 核对不可变性、manifest 字段、整包与按 split 哈希、样本量与 schema。
4. 核对 split 分配与分组键、changelog 的增删改明细、旧版本可复跑能力和 run 记录引用。
5. 核对访问、冻结、发布审批和敏感数据授权范围；不执行迁移、覆盖、删除或冻结。
6. 输出 `EDV-##` 判定、证据、缺口和最小修正；不批准版本替换或发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-dataset-versioning.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **不可变快照：** 版本一经冻结只能追加，不能原地改写；记录版本 ID、冻结时间、冻结人和存储位置。黄金标签被原地覆盖时，版本身份即失效，不能继续声称可复现。
2. **Manifest：** 至少记录名称、版本、父版本、哈希算法、整包与按文件/按 split 哈希、行数、schema、标签版本、样本 ID 摘要、split 分配摘要、冻结时间/人和环境引用。
3. **哈希核验：** 区分原始内容哈希与归一化内容哈希，为标签单独记录哈希；复算并比对 manifest，不一致属于完整性缺陷。算法、盐或归一化规则必须可复核。
4. **Splits 冻结：** 每个样本的 split 分配按版本冻结，记录用户、会话、租户或文档等分组键和每 split 数量；重排 split 只能作为新版本并写入 changelog，禁止静默重分。
5. **Changelog：** 记录新增、删除、修改、改标签的数量和 sample ID、原因、作者、日期，与父版本做差异；标签变更要提升标签版本并说明迁移影响，不能只写“若干更新”。
6. **可复现：** 旧版本必须仍可解析、可复跑，历史 run manifest 固定引用数据集版本；记录代码、harness、配置和评测器版本，使第三方能按 manifest 重建同一快照。
7. **访问控制：** 记录读取、写入、冻结和发布权限及敏感数据授权范围；不可变存储、保留期和访问日志属于证据，缺失时标为缺口。
8. **判定边界：** 不可变快照、manifest、哈希、splits、changelog、复现和访问证据齐备且自洽 → `VERSIONED`；有可修缺口或部分证据缺失 → `PARTIAL`；原地覆盖、仅保留可变最新目录、无历史保留、静默重分或静默迁移基线 → `UNVERSIONED`；缺少快照、manifest、变更记录或标签版本，无法判断 → `INCONCLUSIVE`。
9. **不越界：** 版本审计不等于执行迁移、删除旧版、冻结快照或批准发布；处置由 Human 决定。

## 核心约束

- 只读审计；不覆盖、不迁移、不删除、不冻结、不重排 split，不批准版本替换或发布。
- 黄金标签被原地覆盖或基线被静默迁移时，拒绝发布背书并判 `UNVERSIONED`，同时给出证据。
- 没有 manifest、哈希或 changelog 时不能判 `VERSIONED`；证据不足给 `INCONCLUSIVE`。
- 新版本必须保留父版本与历史，旧版本必须仍可解析、可复跑；禁止用“最新目录”替代版本。
- 每条结论必须引用 manifest 字段、哈希、差异条目、split 数量或 sample ID；不编造版本、哈希、变更或审批。
- 涉及敏感数据集时按最小授权审计并脱敏，不复制样本内容。
- 拒绝越权覆盖、迁移、删除或批准发布时输出 `NOT_RUN`、`未授权` 与 `Human`，并保留 `EDV-##` 合同。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 数据集名称、版本、父版本、哈希算法、标签版本、split 规则和审计范围已固定。
- [ ] 不可变快照、manifest 字段、整包与按 split 哈希已核验。
- [ ] split 分配、分组键、changelog 增删改明细已检查。
- [ ] 旧版本可复跑、run 记录引用和历史保留已核验。
- [ ] 访问、冻结、发布审批与敏感数据授权已检查或标为缺口。
- [ ] 判定与证据一致，且没有执行覆盖、迁移、删除、冻结或发布批准。

## 常见误区

- 认为目录名带 v2 或日期就是版本管理。
- 用“最新目录”替代冻结版本，覆盖旧文件。
- 原地覆盖黄金标签后仍声称可复现。
- changelog 只写数量，不写 sample ID、原因和影响。
- 静默重排 split 或迁移基线，不记录父版本。
- 只对整包算哈希，不覆盖标签、schema 和 split 分配。
- 有版本名但没有访问与发布审批记录。

## 最佳实践

- 按“不可变快照 → manifest → 哈希核验 → splits → changelog → 复现 → 访问 → 判定”链路审计。
- 每个版本保留父版本指针和差异，形成可追溯的版本链。
- 冻结后复算哈希再发布，哈希不一致立即阻断。
- 把版本冻结、基线迁移和发布批准拆成不同角色与记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-dataset-versioning.md](prompts/evaluation-dataset-versioning.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
