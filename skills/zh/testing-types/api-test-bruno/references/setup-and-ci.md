# 安装与 CI 指南

在 Skill 根目录运行。需要 Bash、Python 3 和 Node.js 22 + npm + Bruno CLI 4.2.1。

确认授权目标的 GET `/health` 返回 200。默认读取 `examples/quick-start.json`，也可将审定的合同路径作为第一个参数。指定自带示例目录时只读取该样例，其他目录应只含接口输入。合同不完整时停止，仅运行生成的测试。

```bash
npm install -g @usebruno/cli@4.2.1
export BASE_URL="${BASE_URL:?请指定已授权的测试目标}"
bash scripts/run.sh
```

直接运行内置集合也必须设置 `BASE_URL`。执行 `bash scripts/run-tests.sh` 时，CLI 用该值覆盖 `baseUrl`。仅允许已授权的 HTTP(S) 地址，不含凭据、查询或片段。每次运行使用独立的 `reports/run.*/bru-report.json`。一键入口在 `generated-bruno/` 下隔离集合；单独生成时使用空目录和 `--base-url`。

## CI

1. 将单个语言的完整包复制到项目的 `qa/api-test-bruno/`，或修改模板中唯一的 `SKILL_DIR`，相对检出根目录填写。提交前移除本地报告和生成物。
2. 将 `examples/ci/github-actions-bruno.yml` 复制到 `.github/workflows/`，配置 `API_BASE_URL` secret 后手动触发。Jenkins 使用 `examples/ci/Jenkinsfile.bruno`，配置 `api-base-url` 文本凭据，并预装上述工具。
3. 只在可信代码和干净的工作区运行。默认仅检查健康接口，无需令牌。使用自定义合同时显式传入文件路径，按合同配置凭据。检查退出码及本次测试输出。

[报告格式](report-schema.md)
