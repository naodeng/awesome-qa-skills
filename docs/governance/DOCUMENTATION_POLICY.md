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

- `docs/archive/` 中的归档记录
- `docs/superpowers/plans/` 与 `specs/` 中明确作为历史追溯的设计和实施记录；仍在执行或影响当前决策的方案必须提供双语镜像
- 不同语言共用的机器可读 Schema 与合成数据
- examples、references、output templates、评测 fixtures 等语言专属辅助材料
- `docs/generated/` 下的关系图、metadata 报告和评测运行产物
- `docs/archive/internal/` 下的内部草稿、Agent 交接上下文和第三方许可文本

这些文件可以保留单语或自身已包含的双语内容，但不得成为当前用户文档的唯一正式入口。

## 自动校验

```bash
python3 scripts/check_docs_bilingual.py --repo-root .
bash scripts/check_skills_quality.sh
```

校验覆盖项目级文档镜像、双向切换、Skill 维护文档路径对齐、README 分类完整性，以及中英文 testing-type 目录一致性。

当前版本的可执行字段和验收项见[中英文一致性质量契约](./BILINGUAL_CONSISTENCY_CONTRACT.md)。

## 维护责任和退役

- README 和[目录](../catalog/skills-index.md)负责发现。包文件和 Registry 驱动生成视图。CI 与脚本定义可执行门禁。[GitHub Releases](https://github.com/naodeng/awesome-qa-skills/releases) 是仓库变更记录，包级变动单独写入[版本历史](SKILL_VERSION_HISTORY.md)。
- 优先级与收尾条件维护在[路线图](SKILL_GOVERNANCE_ROADMAP.md)，详细任务沿用原 ID。当前文档对登记到 scripts/check_docs_bilingual.py 的 PROJECT_PAIRS，同步修改双语导航。
- 审查按 YYYY-MM-DD-topic.md 命名并配英文镜像。结束后原位标记快照，链接后继结论，保留证据和未决项。删除前核对链接、脚本消费者与替代来源，存疑保留。
