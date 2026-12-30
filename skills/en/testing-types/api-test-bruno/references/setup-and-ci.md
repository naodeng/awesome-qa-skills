# Setup and CI guide

Run from the Skill root with Bash, Python 3 and Node.js 22 + npm + Bruno CLI 4.2.1.

From the Skill root, use an authorized target with GET `/health` returning 200. The default input is `examples/quick-start.json`. Supply a reviewed contract as the first argument to replace it. The bundled examples directory selects this sample only. Other directories must contain API inputs only. Incomplete contracts stop before execution. Only generated tests run in this flow.

```bash
npm install -g @usebruno/cli@4.2.1
export BASE_URL="${BASE_URL:?Set an authorized target}"
bash scripts/run.sh
```

The bundled collection also requires `BASE_URL`. Run `bash scripts/run-tests.sh` to override `baseUrl` via the CLI. Use an authorized HTTP(S) URL without credentials, query or fragment. Each run writes a separate `reports/run.*/bru-report.json`. The one-click flow isolates collections in `generated-bruno/`. Use an empty directory and `--base-url` for direct generation.

## CI

1. Copy one complete language package to `qa/api-test-bruno/` in your project, or change the single `SKILL_DIR` relative to the checkout root. Exclude local reports and generated files before committing.
2. Copy `examples/ci/github-actions-bruno.yml` to `.github/workflows/`, configure the `API_BASE_URL` secret and dispatch manually. For Jenkins, use `examples/ci/Jenkinsfile.bruno` with an `api-base-url` secret text credential and the tools listed above preinstalled.
3. Run trusted code in a clean workspace. The default health check needs no token. For a custom contract, pass its path explicitly and configure credentials as required. Check the exit status and current test output.

[Report format](report-schema.md)
