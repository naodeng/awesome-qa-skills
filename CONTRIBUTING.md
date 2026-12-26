<div align="right"><strong>🇨🇳 中文</strong> | <a href="./CONTRIBUTING_EN.md">🇬🇧 English</a></div>

# 贡献指南

感谢您对 AI 测试辅助技能合集项目的关注！我们欢迎所有形式的贡献。

### 如何贡献

#### 1. 报告问题（Bug Report）

如果您发现了 bug 或有改进建议：

1. 先搜索 [Issues](https://github.com/naodeng/awesome-qa-skills/issues) 确认问题未被报告
2. 创建新的 Issue
3. 提供详细的问题描述、复现步骤和环境信息

#### 2. 提交功能请求（Feature Request）

如果您有新 Skill 的想法：

1. 先搜索现有的 Feature Requests
2. 创建新的 Issue，标签选择 `enhancement`
3. 详细描述 Skill 需求、使用场景和预期效果

#### 3. 贡献新 Skill

##### 3.1 Skill 目录结构

```
skills/zh/testing-types/your-skill/
├── SKILL.md              # Skill 元数据和说明
├── quick-start.md        # 快速开始指南
├── output-formats.md     # 输出格式说明
├── prompts/              # 提示词目录
│   └── your-skill.md     # 主提示词
├── agents/openai.yaml    # OpenAI / Codex 元数据
├── evals/                # skill-up 评测用例
└── references/           # 深度参考资料（可选）
```

##### 3.2 SKILL.md 元数据规范

```yaml
---
name: your-skill-name
description: Use this skill when ...; triggers include 中文触发词 and English triggers.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---
```

按实际语言和分类目录填写 `language`、`category`；版本、许可与兼容字段的维护规则见 [Skill Authoring Guide](skills/SKILL_AUTHORING.md)。

##### 3.3 提交规范

使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
<type>(<scope>): <subject>

<body>
```

**Type 类型**：
- `feat`: 新 Skill 或新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `refactor`: 重构

**示例**：
```
feat(functional-testing): 添加边界值测试提示词

- 添加边界值分析章节
- 更新 quick-start.md
- 优化输出格式

Closes #123
```

#### 4. 贡献文档

文档贡献同样重要！您可以：

- 修正拼写错误和语法问题
- 改进文档结构和可读性
- 添加使用示例
- 翻译文档到其他语言

### 第三方 Skill 收录

推荐上游维护的 Skill 到社区外部 Skills 表时，请使用[第三方收录指南](docs/contributing/EXTERNAL_SKILL_SUBMISSION.md)和[专用 PR 模板](.github/PULL_REQUEST_TEMPLATE/external-skill.md)。

### 质量检查清单

提交前请检查：

- [ ] 安装示例用 `npx skills add` 和实际 Skill 名。英文使用仓库入口，中文指定 `skills/zh` 来源。新增 Skill 无需生成安装脚本。详见[安装手册](scripts/INSTALL_SKILLS.md)。
- [ ] 按[编写指南](skills/SKILL_AUTHORING.md)检查元数据、许可、触发词、独立链接、示例脱敏与中英文同名目录。
- [ ] 仅改夹具也要同步升版，并更新双语[版本历史](docs/governance/SKILL_VERSION_HISTORY.md)。
- [ ] 对齐 [CI](.github/workflows/project-quality.yml) 的 Python 3.12、Node 22 和 skill-up 0.12.0。分发改动运行 CLI 检查。行为改动用 `bash scripts/run_skill_eval.sh <skill>/evals/eval.yaml` 运行授权用例，单列跳过或受阻项。

```bash
python3 -m pip install -r requirements-dev.txt
# 增删包时先重新生成库存并检查差异。
# python3 scripts/generate_skill_inventory.py
REQUIRE_SKILL_UP=1 bash scripts/check_skills_quality.sh
SKILLS_CLI_PACKAGE="$PWD" bash scripts/check_skills_cli_compatibility.sh
```

### 行为准则

- 尊重所有贡献者
- 保持友好和专业
- 接受建设性批评
- 关注项目目标：提供高质量的测试 Skills

### 许可证

贡献的内容将采用项目的许可证。

### 获取帮助

如有疑问，可以：

1. 查看 [FAQ.md](FAQ.md)
2. 在 Issue 中提问
3. 查看现有 Skills 作为参考

质量与评测入口先检查 Python >=3.12；旧版本以明确诊断退出。Eval YAML 校验固定 skill-up 0.12.0，其他版本拒绝运行。
