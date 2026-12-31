# Playwright UI 自动化测试安装与 CI 说明

## 本地设置

- 给出命令前先确认工具版本和运行时环境。
- 不要把密钥、token 或环境专属值写进已提交测试文件。
- 将生成报告放到 reports 或 build-artifacts 一类目录，并避免误提交。

## 建议执行命令

可设置 `PLAYWRIGHT_REPORT_DIR` 指定可写报告目录，相对路径以调用时的工作目录为准。默认 `reports/` 位置只读时，自动使用用户缓存中的 `awesome-qa-skills/ui-test-playwright/reports/`。

在项目根目录且本地已安装 Playwright 时执行，将 `SKILL_DIR` 设为本 Skill 的绝对路径。包装器直接调用 `./node_modules/.bin/playwright`，不会调用 `npx` 或安装依赖；找不到该可执行文件时以 127 退出并提示配置方式。额外参数会透传给 `playwright test`，并排在包装器的 reporter 参数之后。每次在 `reports/` 下新建目录保存 JSON 和 HTML，禁止自动打开报告。只有本次 JSON 报告含已执行测试且无意外失败和全局错误时才输出报告路径。保留 flaky 计数，按项目规则判断。

在项目配置中用 `testDir` 或 `testMatch` 限定业务测试，避免把安装包的 `evals/fixtures/` 当作项目测试执行。

```bash
bash "$SKILL_DIR/scripts/run-tests.sh"
```

## CI 建议

- Pull Request 阶段运行冒烟覆盖。
- 发布分支或定时任务运行更完整回归。
- 如果工具会产生日志、截图、trace 或结果文件，将它们保存为 CI artifact。
- Pipeline 应因明确断言失败而失败，不因可选产物缺失而失败。
