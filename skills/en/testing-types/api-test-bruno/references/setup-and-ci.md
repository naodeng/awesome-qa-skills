# Setup and CI Guide

## Local

```bash
npm i -g @usebruno/cli
cd scripts
./run-tests.sh ./templates/bruno staging
```

## One-Click Flow

From the Skill root, use an authorized target with GET `/health` returning 200. The default input is `examples/quick-start.json`. Supply a reviewed contract as the first argument to replace it. The bundled examples directory selects this sample only. Other directories must contain API inputs only. Incomplete contracts stop before execution. Only generated tests run in this flow.

```bash
cd scripts
export BASE_URL="${BASE_URL:?Set an authorized target}"
./run.sh
```

## CI Recommendation

- PR: run smoke subset
- main/nightly: run full generated collection
- archive json report output

## CI Template

- `examples/ci/github-actions-bruno.yml`
- `examples/ci/Jenkinsfile.bruno`

## Report Schema

- `references/report-schema.md`

Each run uses a fresh collection under `generated-bruno/`. Direct generation requires an empty destination. Supply `--base-url` for execution. Never embed credentials in the URL.
