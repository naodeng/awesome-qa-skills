<div align="right"><strong>🇨🇳 中文</strong> | <a href="./EXTERNAL_SKILL_SUBMISSION_EN.md">🇬🇧 English</a></div>

# 第三方 Skill 收录指南

本指南适用于将上游维护的 Skill 推荐到本仓库的社区外部 Skills 表。条目仅用于发现与参考，不加入本仓库的 Skill 目录、安装清单或数量统计。若要将 Skill 文件纳入本仓库，请参阅 [贡献指南](../../CONTRIBUTING.md) 和 [Skill 编写规范](../../skills/SKILL_AUTHORING.md)。

## 提交前

1. 搜索现有 Issue、PR 和两个 README 表，避免重复。可先开 Issue 讨论，附上来源和 QA 使用场景。
2. 说明具体 QA 场景、输入、输出和限制。根据所链接版本的 Skill 和脚本描述能力，避免把未实现的检查写成已支持。
3. 提供上游仓库、`SKILL.md`、目录和适用的插件或包清单。优先使用已核验的 release tag 或 commit；核对许可证、版本、发布渠道和核验日期。未公开的信息标为未知。
4. 说明运行环境和依赖，包括 CLI、MCP、账号、API key、费用及免费与付费功能的区别。披露插件钩子、遥测及关闭方式、外部请求、权限、文件写入和测试执行边界。区分单独使用 Skill 与安装整个插件的行为。
5. 披露与上游项目的关系，包括作者、维护者或商业产品代表身份。不要在示例中提交真实密钥或个人数据。

## 修改与验证

- 在 [中文表](../../README.md#community-recommended-external-skills)和[英文表](../../README_EN.md#community-recommended-external-skills)各添加一行，保持 Skill、类型、提交人、来源、版本、限制和核验日期一致。按表格现有格式填写。
- 外部收录通常只修改两个 README。需要复制上游文件或修改本仓库 Skill 时，请说明理由并遵循仓库内 Skill 的规范。
- 在 PR 描述中记录核验范围。只核对源码和元数据时标注未做运行时评测。实跑时提供环境、命令、结果和脱敏证据。
- 在仓库根目录运行 `bash scripts/check_skills_quality.sh`。涉及分发兼容性时运行 `SKILLS_CLI_PACKAGE="$PWD" bash scripts/check_skills_cli_compatibility.sh`。记录 PASS、FAIL、SKIPPED 或 NOT_RUN，并说明跳过或未运行的原因。质量脚本跳过的检查不能写成已通过。
- 检查与最新 `main` 的差异和冲突，保留已有条目。CI 等待维护者批准时如实说明，待当前提交的检查完成后更新 PR 描述。

## PR 模板

使用 [第三方 Skill PR 模板](../../.github/PULL_REQUEST_TEMPLATE/external-skill.md)。在 GitHub 新建 PR 时可通过 URL 参数 `?template=external-skill.md` 选择模板。建议标题为 `docs(readme): add <skill-name> to community external Skills`。
