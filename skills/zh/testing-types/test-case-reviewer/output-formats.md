# 输出格式说明

本技能默认输出为 **Markdown**。若需要 **Excel**、**CSV** 或 **JSON**，请在向 AI 提交需求时**在末尾明确说明**。

- **Excel**：在末尾加「请以 Excel 可粘贴的制表符分隔表格输出」。
- **CSV**：在末尾加「请以 CSV 格式（逗号分隔，首行为表头）输出」。
- **JSON**：在末尾加「请以 JSON 形式输出」。

## 业务记录导出

按 `output-templates/` 中的字段输出，每条发现一行。JSON 使用对象数组。表格中的列表和嵌套对象写成 JSON。保留用户指定的字段及主提示词要求的说明，必要时另附摘要；仅要求数据时遵循指定结构。

```sh
python3 scripts/convert_formats.py records.json --to csv --records
python3 scripts/convert_formats.py records.json --to excel --records
```

Excel 输出为 TSV。省略 `--records` 时保留通用分节转换。解析脚本的预览仅供检查，不用于全量导出。

无发现时记录数组为空，结论与评审范围放在摘要中。单文件 JSON 报告用 `{"conclusion":"APPROVED","scope":"…","findings":[]}`，仅导出发现时使用数组。

使用 [订单示例](examples/handoff.json) 作为 records.json 试转。id 是本条记录的唯一编号，Trace 仅保留有依据的上游引用。空数组表示没有对应条目，未知信息应在缺口或摘要中说明。
