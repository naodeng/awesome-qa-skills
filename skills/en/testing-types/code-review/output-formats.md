# Output Formats

This skill defaults to **Markdown**. If you need **Excel**, **CSV**, or **JSON**, say so explicitly at the end of your request.

- **Excel**: ask for a tab-separated table you can paste into Excel.
- **CSV**: ask for comma-separated output with a header row.
- **JSON**: ask for JSON output.

Structured fields can follow templates under `output-templates/`.

## Batch conversion

Run the bundled converter from any working directory (replace the path with this installed Skill’s location):

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

By default, it reads `output-templates/` from this Skill package and saves artifacts in the user cache under `~/.cache/awesome-qa-skills/`. Use `--templates-dir` and `--artifacts-dir` to choose explicit paths; relative paths are resolved from the caller’s working directory. Existing outputs are preserved unless `--overwrite` is supplied, and bundled source templates are never replaced.
