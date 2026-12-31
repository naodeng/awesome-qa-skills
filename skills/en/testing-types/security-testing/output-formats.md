# Output Format Options

This skill **defaults to Markdown**. To get **Excel**, **CSV**, or **JSON**, add at the **end** of your request:

- **Excel:** "Please output as tab-separated table for pasting into Excel."
- **CSV:** "Please output as CSV (comma-separated, header row first)."
- **JSON:** "Please output as JSON."

Bundled templates · [Markdown](output-templates/template-markdown.md) · [Excel](output-templates/template-excel.tsv) · [CSV](output-templates/template-csv.csv) · [JSON](output-templates/template-json.json)

## Batch conversion

Run the bundled converter from any working directory (replace the path with this installed Skill’s location):

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

By default, it reads `output-templates/` from this Skill package and saves artifacts in the user cache under `~/.cache/awesome-qa-skills/`. Use `--templates-dir` and `--artifacts-dir` to choose explicit paths; relative paths are resolved from the caller’s working directory. Existing outputs are preserved unless `--overwrite` is supplied, and bundled source templates are never replaced.
