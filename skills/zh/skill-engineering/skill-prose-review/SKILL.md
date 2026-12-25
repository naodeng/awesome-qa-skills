---
name: skill-prose-review
description: Use this skill when reviewing Skill、Prompt、元数据或 QA 文档的契约完整性；触发词包括 Skill 文案审查、Prompt review、契约检查。
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "skill-engineering"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Skill 文案契约审查

## 何时使用

- 需要审查 Skill、Prompt、元数据、示例或输出格式。
- 需要判断文案是否可执行、可独立安装、可验证。

## 执行流程

1. 确认审查范围和文档角色。
2. 建立“触发条件 → 输入 → 执行规则 → 输出 → 约束 → 验证”的契约链。
3. 按阻塞问题、重要建议、一般建议报告问题、位置、影响和证据。
4. 列出缺失信息，并说明哪些结论尚未得到验证。

## 核心约束

- 不凭空补充用户未提供的行为或工具能力。
- 不把静态阅读说成运行时验证。
- 不因风格偏好掩盖真实契约缺失。
- 除非用户明确要求，不直接改写文件。

## 按需加载

- 需要教程与排障模板示例或复核清单时，读取[场景指南](references/scenario-guide.md)。

- 产出前必须阅读 `prompts/skill-prose-review.md`。
- 需要评测时使用 `evals/`；静态验证与运行时验证分开报告。

## 交付前自检

- [ ] 范围和文档角色明确
- [ ] 输入、输出、约束和验证链完整
- [ ] 信息缺口和证据等级已标明
- [ ] 未越权修改文件

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/skill-prose-review.md](prompts/skill-prose-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
