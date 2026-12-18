# Output Format Options

This skill **defaults to Markdown**. To get **Excel**, **CSV**, or **JSON**, add a short instruction at the **end of your request**.

---

## 1. Markdown (default)

The AI follows the functional-testing main prompt (test plan, test cases, etc.).

---

## 2. Excel format

**How to request:** e.g. “Please also output the test cases / test plan as **tab-separated values** so I can paste them into Excel.”

**Conventions:** First row = header; columns separated by **Tab**; paste into Excel to split columns.

---

## 3. CSV format

**How to request:** e.g. “Please output the result as **CSV** (comma-separated, header row first).”

**Conventions:** Header row first; comma `,` between columns; wrap cells containing comma or newline in `"`.

---

## 4. JSON format

**How to request:** e.g. “Please output the test cases / plan as **JSON**.”

**Conventions:** Valid JSON; table-like content as array of objects with fields consistent with the Markdown (e.g. id, Trace, priority, trigger, expected).

---

## Record export

Use the fields under `output-templates/`. Emit one row per scenario. Use a JSON array of objects. Encode lists and nested objects as JSON in cells. Preserve requested fields and prompt notes in a companion summary when needed. For data-only requests honor the requested schema.

```sh
python3 scripts/convert_formats.py records.json --to csv --records
python3 scripts/convert_formats.py records.json --to excel --records
```

Excel output is TSV. Omit `--records` for generic section conversion. Parser previews are samples only.

Use the [order example](examples/handoff.json) as records.json. Each id identifies one record. Keep only supported upstream references in Trace. An empty array means no entries. State unknowns in gaps or the summary.
