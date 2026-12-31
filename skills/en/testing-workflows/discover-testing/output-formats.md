# Output Format Guide (Workflow)

Default output: Markdown.

If you need another format, append one request sentence at the end of your input:

- Excel (tab-separated): Please output as tab-separated table for pasting into Excel.
- CSV: Please output as CSV.
- JSON: Please output as JSON.

Recommendations:

- Human-readable routing result: Markdown or Excel.
- System-automation routing result: JSON.

## Batch conversion

Run the bundled converter from any working directory (replace the path with this installed Skill’s location):

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

By default, it reads `output-templates/` from this Skill package and saves artifacts in the user cache under `~/.cache/awesome-qa-skills/`. Use `--templates-dir` and `--artifacts-dir` to choose explicit paths; relative paths are resolved from the caller’s working directory. Existing outputs are preserved unless `--overwrite` is supplied, and bundled source templates are never replaced.
