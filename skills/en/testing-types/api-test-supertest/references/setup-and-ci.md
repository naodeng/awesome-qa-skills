# Setup and CI guide

Run from the Skill root with Bash, Python 3 and Node.js 22 + npm.

From the Skill root, install dependencies, then use an authorized target with GET `/health` returning 200. The default input is `examples/quick-start.json`. Supply a reviewed contract as the first argument to replace it. The bundled examples directory selects this sample only. Other directories must contain API inputs only. Incomplete contracts stop before execution. Only generated tests run in this flow. The runner reports missing dependencies and does not install packages itself.

```bash
npm install --prefix scripts/templates/supertest
export API_BASE_URL="${API_BASE_URL:?Set an authorized target}"
bash scripts/run.sh
```

## CI

1. Copy one complete language package to `qa/api-test-supertest/` in your project, or change the single `SKILL_DIR` relative to the checkout root. Exclude local reports and generated files before committing.
2. Copy `examples/ci/github-actions-supertest.yml` to `.github/workflows/`, configure the `API_BASE_URL` secret and dispatch manually. For Jenkins, use `examples/ci/Jenkinsfile.supertest` with an `api-base-url` secret text credential and the tools listed above preinstalled.
3. Run trusted code in a clean workspace. The default health check needs no token. For a custom contract, pass its path explicitly and configure credentials as required. Check the exit status and current test output.

[Report format](report-schema.md)
