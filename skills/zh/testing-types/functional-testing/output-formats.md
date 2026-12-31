# 输出格式说明

本技能默认输出为 **Markdown**。若需要 **Excel**、**CSV** 或 **JSON** 格式，请在向 AI 提交需求时**在末尾明确说明**。

---

## 1. Markdown（默认）

不特别说明时，AI 按功能测试主提示词中的 Markdown 模板输出（功能测试方案、测试用例等），便于阅读与版本管理。

---

## 2. Excel 格式

**如何请求：** 在需求末尾加上一句，例如：

- 「请将上述测试用例/测试方案以 **Excel 可粘贴的制表符分隔表格** 形式再输出一遍。」
- 「请用**制表符分隔的表格**输出，便于我复制到 Excel。」

**输出约定：** 第一行为表头，列之间用 **Tab** 分隔，可直接粘贴到 Excel 分列。

---

## 3. CSV 格式

**如何请求：** 例如「请将结果以 **CSV 格式**（逗号分隔，首行为表头）输出。」

**输出约定：** 首行为列名，列之间用英文逗号 `,` 分隔；单元格含逗号或换行时用双引号 `"` 包裹。

---

## 4. JSON 格式

**如何请求：** 例如「请将上述测试用例/方案以 **JSON** 形式输出。」

**输出约定：** 使用标准 JSON；表格类内容为对象数组，字段与 Markdown 中的信息一致（如 id、Trace、priority、trigger、expected 等）。

---

## 业务记录导出

按 `output-templates/` 中的字段输出，每条场景一行。JSON 使用对象数组。表格中的列表和嵌套对象写成 JSON。保留用户指定的字段及主提示词要求的说明，必要时另附摘要；仅要求数据时遵循指定结构。

```sh
python3 scripts/convert_formats.py records.json --to csv --records
python3 scripts/convert_formats.py records.json --to excel --records
```

Excel 输出为 TSV。省略 `--records` 时保留通用分节转换。解析脚本的预览仅供检查，不用于全量导出。

使用 [订单示例](examples/handoff.json) 作为 records.json 试转。id 是本条记录的唯一编号，Trace 仅保留有依据的上游引用。空数组表示没有对应条目，未知信息应在缺口或摘要中说明。

## 批量格式转换

可在任意工作目录调用包内转换脚本（将路径替换为当前已安装 Skill 的位置）：

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

默认从本 Skill 包读取 `output-templates/`，并将产物写入用户缓存目录 `~/.cache/awesome-qa-skills/`。可用 `--templates-dir` 和 `--artifacts-dir` 指定路径；相对路径按调用者当前工作目录解析。默认保留已存在的输出文件；传入 `--overwrite` 才会替换，随包模板源文件始终受保护。
