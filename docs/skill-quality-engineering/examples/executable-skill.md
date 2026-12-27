<div align="right"><strong>🇨🇳 中文</strong> | <a href="./executable-skill_EN.md">🇬🇧 English</a></div>

# 执行型 Skill 案例

范围为 `ui-test-playwright` 的工件生成评审。目标浏览器执行需要授权测试应用。

| 行为 ID | 用例 | 判定 | 证据边界 |
|---|---|---|---|
| E01 | basic-script-artifact | 提取 JavaScript，检查 test、导航、断言与语法 | 工件检查不证明浏览器执行 |
| E02 | edge-incomplete-input | 审查缺失输入和假设 | 需检查是否编造页面或数据 |
| E03 | domain-method-regression | 核对领域约束及断言 | 运行失败需区分脚本、环境与 Skill |

[主用例](../../../skills/zh/testing-types/ui-test-playwright/evals/cases/basic-script-artifact.yaml)使用[脚本 grader](../../../skills/zh/testing-types/ui-test-playwright/evals/fixtures/scripts/check_playwright_output.sh)。先执行配置校验，再在授权环境运行 Eval。保存提取工件、语法结果、退出码和限制。

[既有 Pilot](../../governance/SKILL_EVALUATION_CONTRACT.md#pilot-contracts)说明静态工件检查的范围。当前 Runtime、浏览器和业务结果为 NOT_RUN。真实执行需记录目标、状态前后与清理结果。
