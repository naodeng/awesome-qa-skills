---
name: api-test-postman
description: Use this skill when you need to design Postman collections, environments, scripts, and Newman-ready API regression plans; triggers include Postman API testing, API testing, and api-test-postman.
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

# Postman API 测试

**English version:** see the matching English skill.

## 何时使用

- 需要输出面向 Postman API 测试工作流的测试方案或自动化设计。
- 项目已经使用相关工具，或希望得到可直接落地的工具专项方案。

## 输出格式选项

默认使用 Markdown。除非请求明确要求其他格式，不额外扩展输出格式。

## 如何使用

1. 打开 `prompts/api-test-postman.md`，将其作为主提示词。
2. 补充真实项目上下文：范围、环境、约束、风险、依赖和期望交付物。
3. 如果输入不完整，先返回可用的第一版，并标出缺失信息和假设。

## 参考文件

- `prompts/api-test-postman.md`：本技能主提示词。
- `references/framework-spec.md`：工具专项结构和覆盖说明。
- `references/setup-and-ci.md`：安装、执行和 CI 说明。
- `examples/sample-context.md`：示例请求上下文。
- `scripts/run-tests.sh`：需先授权目标的 Newman 执行入口，会校验 Collection、Environment 和执行报告。

## 常见误区

- 不要在范围模糊且缺少上下文时直接给泛泛方案。
- 不要把所有模块和场景视为同等重要。
- 不要跳过假设和缺失信息说明。
- 不能只凭 Newman 返回码为 0 就认定执行成功；还要确认 JSON 报告含有请求和断言证据。

## 最佳实践

- 从 prompt 文件开始，只补充真正影响结果的上下文。
- 输出保持风险驱动，并能直接用于执行或评审。
- 信息不完整时，先给可用版本，再标清缺口。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/api-test-postman.md](prompts/api-test-postman.md)，遵循其中的范围和输出约定。
- 任务涉及“Postman API 测试框架说明”时，再读取 [references/framework-spec.md](references/framework-spec.md)；其他任务无需加载。
- 任务涉及“Postman API 测试安装与 CI 说明”时，再读取 [references/setup-and-ci.md](references/setup-and-ci.md)；其他任务无需加载。
- 需要核对示例格式或领域样例时，读取 `examples/sample-context.md`。
- 只有执行已获授权时才使用包内脚本。运行 Newman 时提供有效的 Collection、Environment JSON 和精确的 `POSTMAN_ALLOWED_HOSTS` 允许列表；runner 不会安装工具，只有校验 JSON 执行证据后才报告成功。 仅使用已审查的内联响应测试。运行 Newman 前移除非空请求前脚本和外部脚本源。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
