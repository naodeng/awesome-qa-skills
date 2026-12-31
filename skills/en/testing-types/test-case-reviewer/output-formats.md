# Output Format Options

This skill **defaults to Markdown**. To get **Excel**, **CSV**, or **JSON**, add at the **end** of your request:

- **Excel:** "Please output as tab-separated table for pasting into Excel."
- **CSV:** "Please output as CSV (comma-separated, header row first)."
- **JSON:** "Please output as JSON."

## Record export

Use the fields under `output-templates/`. Emit one row per finding. Use a JSON array of objects. Encode lists and nested objects as JSON in cells. Preserve requested fields and prompt notes in a companion summary when needed. For data-only requests honor the requested schema.

```sh
python3 scripts/convert_formats.py records.json --to csv --records
python3 scripts/convert_formats.py records.json --to excel --records
```

Excel output is TSV. Omit `--records` for generic section conversion. Parser previews are samples only.

For no findings use an empty array and give conclusion and scope in the summary. For a single JSON report use `{"conclusion":"APPROVED","scope":"…","findings":[]}`. Use an array for findings alone.

Use the [order example](examples/handoff.json) as records.json. Each id identifies one record. Keep only supported upstream references in Trace. An empty array means no entries. State unknowns in gaps or the summary.

## Batch conversion

Run the bundled converter from any working directory (replace the path with this installed Skill’s location):

```sh
python3 /path/to/<skill>/scripts/batch_convert_templates.py --targets json,csv --skip-same
```

By default, it reads `output-templates/` from this Skill package and saves artifacts in the user cache under `~/.cache/awesome-qa-skills/`. Use `--templates-dir` and `--artifacts-dir` to choose explicit paths; relative paths are resolved from the caller’s working directory. Existing outputs are preserved unless `--overwrite` is supplied, and bundled source templates are never replaced.
