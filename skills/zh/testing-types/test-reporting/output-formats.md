# 输出格式说明

本技能默认输出为 **Markdown**。若需要 **Excel**、**CSV** 或 **JSON**，请在向 AI 提交需求时**在末尾明确说明**。

- **Excel**：在末尾加「请以 Excel 可粘贴的制表符分隔表格输出」。
- **CSV**：在末尾加「请以 CSV 格式（逗号分隔，首行为表头）输出」。
- **JSON**：在末尾加「请以 JSON 形式输出」。

本包模板 · [Markdown](output-templates/template-markdown.md) · [Excel](output-templates/template-excel.tsv) · [CSV](output-templates/template-csv.csv) · [JSON](output-templates/template-json.json)

## 批量格式转换

可在任意工作目录调用包内转换脚本（将路径替换为当前已安装 Skill 的位置）：

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

默认从本 Skill 包读取 `output-templates/`，并将产物写入用户缓存目录 `~/.cache/awesome-qa-skills/`。可用 `--templates-dir` 和 `--artifacts-dir` 指定路径；相对路径按调用者当前工作目录解析。默认保留已存在的输出文件；传入 `--overwrite` 才会替换，随包模板源文件始终受保护。
