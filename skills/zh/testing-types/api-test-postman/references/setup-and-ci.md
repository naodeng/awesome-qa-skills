# Postman API 测试安装与 CI 说明

## 前置条件与输入

- 使用 Bash、Python 3，并显式安装 Newman，确保 `newman` 可从 `PATH` 找到；用 `newman --version` 记录已安装版本。包内 runner 只使用 Python 标准库，不会安装工具或依赖。
- 提供 Postman Collection v2.0 或 v2.1 JSON 文件，以及导出的 Environment JSON 文件。环境文件必须包含 `_postman_variable_scope: "environment"`、名称和 `values` 数组。
- 凭证放在受控环境文件或 CI secret 注入中，不要提交真实凭证。Newman JSON 报告可能包含敏感请求、响应和环境数据；上传 artifact 前先检查并脱敏。
- 启动 Newman 前，入口拒绝集合、文件夹和请求上的非空请求前脚本，不支持外部脚本源。请通过环境提供已确定的输入。仅运行经过审查且可信的内联 `test` 脚本，静态检查无法隔离任意 JavaScript。入口使用 `POSTMAN_ALLOWED_HOSTS` 核对声明主机并禁用重定向。

## 授权后的本地执行

将 `POSTMAN_ALLOWED_HOSTS` 设置为已授权的精确主机名，多个值用逗号分隔。不接受通配符或 URL scheme。非默认端口须写为 `host:port`。集合中的 `baseUrl` 和所有声明请求都必须解析到允许列表中的目标。

```bash
COLLECTION=./postman/collection.json \
ENVIRONMENT=./postman/environment.staging.json \
POSTMAN_ALLOWED_HOSTS=api.example.test \
REPORT_DIR=./reports \
bash /path/to/api-test-postman/scripts/run-tests.sh
```

示例本身不提供凭证，也不会自动授权真实目标。只有在主机已获批准且集合、环境都已审查后才执行。Newman 必须已安装并可从 `PATH` 找到。

每次调用都会建立私有且独立的报告目录。只有 Newman 成功退出，并且 JSON 报告含有已完成请求、断言结果、一致统计且没有失败或跳过断言时，runner 才打印报告路径。runner 不跟随重定向；依赖重定向的集合需先单独审查并制定授权执行计划。缺失或无效报告会导致命令失败；Newman 的非零退出码会原样保留。

## CI 建议

- Pull Request 阶段只对明确授权的测试环境运行冒烟集合。
- 只有在目标和测试数据均获授权时，才在发布分支或定时任务运行更完整回归。
- 将通过校验的 JSON 报告视为必需执行证据；检查敏感内容后再保存。
- 报告缺失不能算通过；runner 需要 Newman JSON 报告来确认执行和断言结果。
