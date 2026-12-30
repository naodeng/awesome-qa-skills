# Setup and CI Guide

## Local

```bash
cd scripts/templates/pytest
pip install -r requirements.txt
pytest -q
```

## One-Click Flow

From the Skill root, use an authorized target with GET `/health` returning 200. The default input is `examples/quick-start.json`. Supply a reviewed contract as the first argument to replace it. The bundled examples directory selects this sample only. Other directories must contain API inputs only. Incomplete contracts stop before execution. Only generated tests run in this flow.

```bash
cd scripts
export BASE_URL="${BASE_URL:?Set an authorized target}"
./run.sh
```

## CI Recommendation

- PR: run smoke/generated subset
- main/nightly: run full suite
- export junit xml for trend tracking

## CI Template

- `examples/ci/github-actions-pytest.yml`
- `examples/ci/Jenkinsfile.pytest`

## Report Schema

- `references/report-schema.md`
