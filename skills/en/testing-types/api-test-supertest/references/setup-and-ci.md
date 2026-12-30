# Setup and CI Guide

## Local

```bash
cd scripts/templates/supertest
npm install
npm test
```

## One-Click Flow

From the Skill root, use an authorized target with GET `/health` returning 200. The default input is `examples/quick-start.json`. Supply a reviewed contract as the first argument to replace it. The bundled examples directory selects this sample only. Other directories must contain API inputs only. Incomplete contracts stop before execution. Only generated tests run in this flow.

```bash
cd scripts
export API_BASE_URL="${API_BASE_URL:?Set an authorized target}"
./run.sh
```

## CI Recommendation

- PR: run smoke/generated subset
- main/nightly: run full suite
- archive junit or test summary output

## CI Template

- `examples/ci/github-actions-supertest.yml`
- `examples/ci/Jenkinsfile.supertest`

## Report Schema

- `references/report-schema.md`
