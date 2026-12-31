# Gatling 本地检查与 CI

## 启动器与报告契约

`scripts/run-tests.sh` 将 `GATLING_BIN`（默认 `gatling`）作为 JVM 命令行启动器，并传入 `--simulation`、`--sources-folder`、`--results-folder` 和 `--run-description`。它是直接调用 CLI 的包装脚本；不会调用 Maven、Gradle 或 sbt 插件，也不会调用 JavaScript/TypeScript 的 `gatling run`。

包内 Simulation 是 Scala 源码。运行前需确认所选启动器支持 Scala 和以上四个参数。Gatling 当前 standalone bundle 仅支持 Java；Scala 项目应使用 Maven、Gradle 或 sbt 集成。本包装脚本不会配置这些构建工具集成。参见 [Gatling 安装指南](https://docs.gatling.io/reference/deploy/install-local/) 和 [Java/JVM 安装指南](https://docs.gatling.io/tutorials/test-as-code/java-jvm/installation-guide/)。若现有发行版无法用这些 CLI 参数执行 Scala 源码，则此入口不适用于该环境，不能把它记作已运行。

每次调用都会创建全新的隔离结果根目录。默认放在本包 `reports/` 下；安装包只读时，可将 `GATLING_REPORT_DIR` 指向可写的产物目录。脚本通过 `--results-folder` 传入此目录，并要求其中恰好有一个非空 HTML `index.html`。脚本打印本次报告的确切路径；其他位置的旧报告不能满足检查。Gatling 静态报告的产物是 HTML（[报告说明](https://docs.gatling.io/reference/stats/reports/oss/)），此契约不依赖私有或已移除的 `stats.json` 文件。可选 JSON 摘要/比较脚本读取用户显式提供的 JSON，不由 runner 调用，也不是标准报告生成产物。

脚本保留 Gatling 的非零退出码。退出码为 0 且报告有效时，脚本输出 `RUN_COMPLETED`，仅表示命令和报告生成完成；CLI 退出为 0 但报告缺失或无效时返回 3（`INVALID_REPORT`）。这些状态都不能证明 SLO 达标；业务判断只能依据本次测试已提供或批准的门槛。

仅检查 Shell 语法时无需目标。

```bash
bash -n scripts/run-tests.sh
```

## 运行与验收

仅在获准的隔离环境中设置 `BASE_URL`，确认请求写入、负载与停止条件。可用 `GATLING_BIN` 指定兼容 CLI。先运行冒烟，按批准范围选择 load、stress、spike 或 soak。检查脚本输出的本次报告路径、实际吞吐、错误及已声明门槛，再判断业务结果。

```bash
export BASE_URL
bash scripts/run-tests.sh smoke
```

CI 模板 · [GitHub Actions](../examples/ci/github-actions-gatling.yml) · [Jenkins](../examples/ci/Jenkinsfile.gatling)

模板假设工作区根目录就是本包，执行节点已安装兼容的 Gatling CLI。嵌入其他仓库时调整工作目录，并按 `run-tests.sh` 打印的本次运行目录配置归档。

在 Skill 根目录运行 `bash scripts/run-local-smoke.sh` 需要 Python 3、curl 和已安装的测试工具。仅访问本机模拟服务，默认端口 18080，可用 `MOCK_PORT` 修改。端口被占用或服务校验失败时返回 2（`NOT_RUN`），不能计为通过。
