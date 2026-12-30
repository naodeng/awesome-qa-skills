# 安装与 CI 指南（中文）

## 本地执行

1. 安装依赖
2. 在 Skill 根目录运行下方命令
3. 查看结果与报告

## CI 建议

- PR：执行 smoke 子集
- 主干或夜间：执行全量
- 对 P0 失败设置阻断

## 模板

- 参考 examples/ci 目录下 GitHub Actions 与 Jenkins 模板

## 一键运行

确认授权目标的 GET `/health` 返回 200。默认读取 `examples/quick-start.json`，也可将审定的合同路径作为第一个参数。指定自带示例目录时只读取该样例，其他目录应只含接口输入。合同不完整时停止，仅运行生成的测试。

```bash
cd scripts
export BASE_URL="${BASE_URL:?请指定已授权的测试目标}"
./run.sh
```

每次在 `generated-bruno/` 中创建独立集合，直接生成时要求目标目录为空。执行前通过 `--base-url` 指定地址，禁止在 URL 中嵌入凭据。
