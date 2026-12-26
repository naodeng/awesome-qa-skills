# Gatling local checks and CI

From the Skill root, confirm the project JDK, Gatling CLI and Scala DSL versions. The CLI must support `--simulation` and `--sources-folder`. Shell syntax checks need no target.

```bash
bash -n scripts/run-tests.sh
```

## Execution and acceptance

Set `BASE_URL` only for an authorized isolated environment. Confirm writes, load limits and stop conditions. Select the CLI with `GATLING_BIN` if needed. Run smoke first and use load, stress, spike or soak only within the approved scope. Gatling controls its results directory. Inspect achieved throughput, errors, thresholds and reports before judging business results.

```bash
export BASE_URL
bash scripts/run-tests.sh smoke
```

CI templates · [GitHub Actions](../examples/ci/github-actions-gatling.yml) · [Jenkins](../examples/ci/Jenkinsfile.gatling)

The templates assume the package is the checkout root and a compatible Gatling CLI is installed on the runner. Adjust the working directory for a nested checkout and configure artifact collection for your actual results path.
