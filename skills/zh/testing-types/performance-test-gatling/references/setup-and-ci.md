# Gatling 本地检查与 CI

从 Skill 根目录运行。先核对项目 JDK、Gatling CLI 及 Scala DSL 版本。命令行需支持 `--simulation` 和 `--sources-folder`。仅检查 Shell 语法时无需目标。

```bash
bash -n scripts/run-tests.sh
```

## 运行与验收

仅在获准的隔离环境中设置 `BASE_URL`，确认请求写入、负载与停止条件。可用 `GATLING_BIN` 指定 CLI。先运行冒烟，按批准范围选择 load、stress、spike 或 soak。结果目录由 Gatling 配置决定。核对实际吞吐、错误、阈值与报告，不能从脚本退出码推断业务通过。

```bash
export BASE_URL
bash scripts/run-tests.sh smoke
```

CI 模板 · [GitHub Actions](../examples/ci/github-actions-gatling.yml) · [Jenkins](../examples/ci/Jenkinsfile.gatling)

模板假设工作区根目录就是本包，执行节点已安装兼容的 Gatling CLI。嵌入其他仓库时调整工作目录，并按项目实际结果路径配置归档。

在 Skill 根目录运行 `bash scripts/run-local-smoke.sh` 需要 Python 3、curl 和已安装的测试工具。仅访问本机模拟服务，默认端口 18080，可用 `MOCK_PORT` 修改。端口被占用或服务校验失败时返回 2（`NOT_RUN`），不能计为通过。
