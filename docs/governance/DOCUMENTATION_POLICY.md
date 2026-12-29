<div align="right"><strong>🇨🇳 中文</strong> | <a href="./DOCUMENTATION_POLICY_EN.md">🇬🇧 English</a></div>

# 双语文档维护策略

## 默认语言

中文是项目默认语言。GitHub 默认入口为根目录 `README.md`；英文用户通过页面顶部链接切换到 `README_EN.md`。

## 必须双语镜像的文档

- 根 README、贡献指南、FAQ 和 `docs/catalog/` 下的全量 Skill 索引
- `docs/governance/` 下的当前能力演进路线图与文档治理策略
- 当前有效的设计文档、实施计划和审计报告
- `skills/` 下的目录、编写、风格和外部快照治理规范
- `skills/zh` 与 `skills/en` 的语言入口 README
- Skill 内的 `SKILL.md`、主 Prompt、README、quick-start、tutorial、输出格式和工作流 reference

项目级文档使用 `NAME.md`（中文）和 `NAME_EN.md`（英文），并在顶部提供双向切换。

Skill 内部文档不使用 `_EN` 文件，也不增加逐文件语言切换；它们通过 `skills/zh` 和 `skills/en` 相同相对路径形成语言镜像。

## 不要求逐文件翻译的内容

- 不同语言共用的机器可读 Schema 与合成数据
- examples、references、output templates、评测 fixtures 等语言专属辅助材料
- `docs/generated/` 下的关系图、metadata 报告和评测运行产物

这些文件可以保留单语或自身已包含的双语内容，但不得成为当前用户文档的唯一正式入口。

## 自动校验

```bash
python3 scripts/check_docs_bilingual.py --repo-root .
bash scripts/check_skills_quality.sh
```

门禁自动发现 docs/ 下的双语 Markdown，排除 generated/。它检查中英文文件、实际切换链接、本地 Markdown 链接、图片和 HTML 锚点链接，拒绝指向本地 Markdown 行号的引用。使用稳定的章节链接。现有模板的 `_ZH` 配对由 `PROJECT_PAIRS` 显式声明。

门禁拦截 `docs/archive/` 中的文件、评审和质量证据目录中的 `frozen-packages` 副本及 `transcript.json`、`events.jsonl`、`console.log`，以及质量证据中的 `artifacts/` 和 `reproduction/` 运行目录。临时计划、草稿和原始运行输出放在仓库外或 CI 产物中。

门禁校验本地 Markdown 章节与 Registry 的文档来源。Skill、工作流及目录检查见[双语一致性契约](BILINGUAL_CONSISTENCY_CONTRACT.md)。

总索引按中英文包路径、顺序和数量核对，README 分类表按真实目录计数。FAQ 引用索引。包内参考不得使用本机路径命名或重复副本。可选示例按需保留，入口要求读取时须提供可用文件。

## 维护责任和退役

- README 和[目录](../catalog/skills-index.md)负责发现。包文件和 Registry 驱动生成视图。CI 与脚本定义可执行门禁。[GitHub Releases](https://github.com/naodeng/awesome-qa-skills/releases) 是仓库变更记录，包级变动单独写入[版本历史](SKILL_VERSION_HISTORY.md)。
- [路线图](SKILL_GOVERNANCE_ROADMAP.md)维护优先级与验收条件。核心入口登记到 `PROJECT_PAIRS`，确保双端同时缺失也能被发现。
- 审查按 YYYY-MM-DD-topic.md 命名并配英文镜像。结束后原位标记快照，链接后继结论，保留证据和未决项。删除前核对链接、脚本消费者与替代来源，存疑保留。

<a id="cleanup-ledger"></a>

## 清理追溯

当前状态与后续任务统一维护在[治理路线图](SKILL_GOVERNANCE_ROADMAP.md)。以下仅保留退役依据和证据去向。

| 内容 | 保留方式与依据 |
| --- | --- |
| 九份未跟踪原审计 | 原始问题、矩阵、日志与源哈希合并到[审计基线](data/2026-12-18-audit-baseline.json)；26 个原 ID 在现有审计对照中保留。原文件未入 Git，不声称能从 Git 恢复全文。 |
| legacy-prompts 与 resources | [迁移清单](data/2026-12-22-content-migration.json)记录100份合并退役文件与7份脚本/测试依赖保留资源。原稿按 ec0ba6d8 追溯。 |
| 已替代过程计划 | 7份计划和1份交接副本共66,940字节已退役；更早4份计划分别为工具专属、角色阶段及两份旧 CLI 计划。旧版本仅从 Git 追溯，不能当现行验收。 |
| 分发实验 | 15份测量文件合并至 [measurements.json](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-baseline/measurements.json)；运行、失败、trace及完整性证据保留，不从清理推断 clone 性能提升。 |
| 当前清理报告 | 本对过程报告的唯一规则与证据索引已合并至本策略，当前任务归入路线图，确认重复正文退役。历史细节见[保留的 Git 版本](https://github.com/naodeng/awesome-qa-skills/blob/ca23ecbe/docs/reviews/2026-12-19-process-document-cleanup.md)。 |
| 历史计划与评测 | [清理前快照](https://github.com/naodeng/awesome-qa-skills/tree/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs)保留已替代的计划、批次报告和已揭盲的 W3 审查包。Registry 依赖的来源、评分维度和校准 JSON 继续保留。可用 `python3 scripts/v39_independent_judge_review.py score-submission` 离线复算原提交，历史盲审包准备命令随旧快照退役。 |
| 原始运行目录 | [证据索引](../skill-quality-engineering/README.md#证据与适用范围)说明十月实验的适用范围及历史位置。后续保留必要结论、哈希、失败和未决项。 |

历史版本计划、阶段验收、Project #4 卡片与旧版 DoD 可查[固定版本](https://github.com/naodeng/awesome-qa-skills/tree/29e76dae3549909298907a1a17a9a6eedfd77a1f/docs/governance)。[设计来源](https://github.com/naodeng/awesome-qa-skills/tree/29e76dae3549909298907a1a17a9a6eedfd77a1f/docs/superpowers)仅作溯源。现行映射通过 Registry 生成，文档门禁拦截退役目录和旧版收尾页。
