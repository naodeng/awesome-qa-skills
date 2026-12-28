---
name: ai-e2e-test-generation
description: Use this skill when end-to-end test cases must be generated from a user journey and self-assessed for journey scope, preconditions and state, selector strategy, wait strategy, flake control, assertions, and evidence; triggers include AI 端到端测试生成, E2E 测试生成, 用户旅程测试生成, AI E2E test generation, and end-to-end test case generation.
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

# AI 端到端测试生成（中文版）

## 何时使用

- 需要从用户旅程或需求生成可执行的端到端（浏览器 / UI 全链路）测试用例，而不是零散断言。
- 需要批量生成 E2E 用例，但必须先判断每条生成结果是否可接受、可维护。
- 需要检查生成用例的前置状态、选择器、等待、断言、证据方案与稳定性。
- 需要区分“生成出了看起来能跑的脚本”与“生成出可复现、能定位失败、可长期维护的 E2E 测试”。

## 输出格式选项

- 默认 Markdown + `AEG-##` 生成合同；表格或 JSON 保留相同字段。
- 判定枚举：`ACCEPTED`、`PARTIAL`、`REJECTED`、`INCONCLUSIVE`。
- 每条 `AEG-##` 对应一条用例候选；同一旅程的多条候选并列，但各自独立判定。

## 如何使用

1. 阅读并遵循 `prompts/ai-e2e-test-generation.md`。
2. 固定旅程目标、环境与入口、账号与前置数据、允许动作、验收条件和目标框架。
3. 按旅程拆步骤，为每步给出选择器、等待、隔离与清理、断言和证据方案。
4. 用 `ACCEPTED`、`PARTIAL`、`REJECTED`、`INCONCLUSIVE` 自评每条候选，列出缺口与最小修正。
5. 只生成并静态评审用例；不执行浏览器、不提交代码、不改 CI 门禁。

## 参考文件

- 每次执行必须读取 `prompts/ai-e2e-test-generation.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下的用例。

## 领域执行要点

1. **旅程而非页面零件：** 一条用例对应一个可判定的用户目标（登录→下单→支付），步骤从用户视角出发，不按页面控件切碎。
2. **前置状态：** 账号权限、种子数据、开关、时区、语言环境与登录态必须显式声明；缺失前置是 `PARTIAL`。
3. **选择器：** 优先 role / 可访问名称与稳定 test id；nth-child、随机 class、绝对 XPath 属于脆弱选择器，不得 `ACCEPTED`。
4. **等待：** 用可观测条件等待（元素可交互、响应返回、URL 变化、网络空闲）；固定 sleep 只能作为显式标记的临时手段。
5. **稳定性：** 用例相互隔离（独立数据与登录态）、可重复执行、失败可重跑；依赖共享数据或执行顺序的用例是 `PARTIAL`。
6. **断言：** 断言用户可见结果（文案、URL、状态、落库副作用、错误提示），而非内部方法调用或 DOM 结构细节。
7. **证据：** 每条用例带 trace、截图、日志、网络记录和复现命令；没有证据链的失败无法归因。
8. **判定：** 旅程闭环、前置可复现、选择器稳定、等待正确、断言有效、证据齐全 → `ACCEPTED`；有可修缺口 → `PARTIAL`；脆弱选择器、假断言、不可复现 → `REJECTED`；信息不足 → `INCONCLUSIVE`。

## 核心约束

- 只生成与评审用例；不运行浏览器、不写仓库、不改 CI 或发布门禁、不宣称测试通过。
- 不编造选择器、接口、账号、数据、既有约定或运行证据。
- 不得把固定 sleep、任意选择器、只断言“页面已打开”的用例判为 `ACCEPTED`。
- 涉及生产环境、真实用户数据或支付动作时，要求隔离环境、脱敏数据与人工确认。

## 交付前自检

- [ ] 旅程目标、环境、入口、前置状态、数据和验收条件已固定。
- [ ] 每条候选都有选择器策略、等待条件、隔离与清理、断言和证据方案。
- [ ] 脆弱选择器、固定等待、弱断言和共享状态已显式标出。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 输出没有被写成“测试通过”“已提交代码”或“已接入门禁”。

## 常见误区

- 用页面对象数量衡量覆盖，不看旅程是否闭环。
- 用固定 sleep 或重试把不稳定用例变绿。
- 断言实现细节（内部调用次数、DOM 结构）而不是用户可见结果。
- 生成的用例共享登录态和订单数据，执行顺序一变就失败。
- 把 AI 生成的脚本能跑一次当成 `ACCEPTED`。

## 最佳实践

- 用“旅程→步骤→断言→证据”四列驱动生成与自评。
- 每条用例声明前置数据与清理方式，保证可重复执行。
- 先评审选择器与等待策略，再评审断言强度。
- 让生成、静态评审与真实执行三段证据分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-e2e-test-generation.md](prompts/ai-e2e-test-generation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
