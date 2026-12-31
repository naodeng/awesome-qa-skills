# 输出格式说明（Workflow）

默认输出：Markdown。

如需其他格式，请在需求末尾追加：

- Excel（制表符分隔）：请以 Excel 可粘贴的制表符分隔表格输出。
- CSV：请以 CSV 格式输出。
- JSON：请以 JSON 形式输出。

建议：

- 路由结论给人看：Markdown 或 Excel。
- 路由结论给系统用：JSON。

## 批量格式转换

可在任意工作目录调用包内转换脚本（将路径替换为当前已安装 Skill 的位置）：

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

默认从本 Skill 包读取 `output-templates/`，并将产物写入用户缓存目录 `~/.cache/awesome-qa-skills/`。可用 `--templates-dir` 和 `--artifacts-dir` 指定路径；相对路径按调用者当前工作目录解析。默认保留已存在的输出文件；传入 `--overwrite` 才会替换，随包模板源文件始终受保护。
