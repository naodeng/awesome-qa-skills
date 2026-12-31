# Gatling local checks and CI

## Launcher and report contract

`scripts/run-tests.sh` invokes `GATLING_BIN` (default: `gatling`) with `--simulation`, `--sources-folder`, `--results-folder` and `--run-description`. It is a direct JVM CLI wrapper; it does not invoke Maven, Gradle or sbt plugins, or the JavaScript/TypeScript `gatling run` command.

The included simulations are Scala sources. Verify that the selected launcher supports Scala and all four options before running it. Gatling's current standalone bundle supports Java only; Scala projects use a Maven, Gradle or sbt integration. This wrapper does not configure those build-tool integrations. See the [Gatling installation guide](https://docs.gatling.io/reference/deploy/install-local/) and [Java/JVM installation guide](https://docs.gatling.io/tutorials/test-as-code/java-jvm/installation-guide/). If the available distribution cannot run these Scala sources with the stated CLI options, this entry point is unsupported for that setup; do not treat it as a run.

Each invocation gets a new, isolated results root. By default it is created under this package's `reports/` directory; set `GATLING_REPORT_DIR` to a writable artifact directory when the installed package is read-only. The runner passes that root through `--results-folder` and requires exactly one non-empty HTML `index.html` below it. The printed path identifies the current run; older reports elsewhere do not satisfy this check. Gatling's static reports are HTML artifacts ([report reference](https://docs.gatling.io/reference/stats/reports/oss/)); this contract does not depend on private or removed `stats.json` files. The optional JSON summary/comparison helpers consume explicitly supplied JSON and are not invoked by the runner or standard report generation.

The runner preserves Gatling's non-zero exit code. A zero exit plus a fresh HTML report is reported as `RUN_COMPLETED`, meaning the command and report generation completed. Missing or malformed report output with a zero CLI exit returns 3 (`INVALID_REPORT`). Neither status establishes SLO acceptance; judge results only against gates supplied or approved for the test.

Shell syntax checks need no target.

```bash
bash -n scripts/run-tests.sh
```

## Execution and acceptance

Set `BASE_URL` only for an authorized isolated environment. Confirm writes, load limits and stop conditions. Select the compatible CLI with `GATLING_BIN` if needed. Run smoke first and use load, stress, spike or soak only within the approved scope. Inspect the exact report path printed by the runner, achieved throughput, errors, and declared thresholds before judging business results.

```bash
export BASE_URL
bash scripts/run-tests.sh smoke
```

CI templates · [GitHub Actions](../examples/ci/github-actions-gatling.yml) · [Jenkins](../examples/ci/Jenkinsfile.gatling)

The templates assume the package is the checkout root and a compatible Gatling CLI is installed on the runner. Adjust the working directory for a nested checkout and configure artifact collection for the per-run directory printed by `run-tests.sh`.

From the Skill root, `bash scripts/run-local-smoke.sh` requires Python 3, curl and the installed test tool. It targets only the local mock on port 18080 (override with `MOCK_PORT`). A busy port or failed service check returns 2 (`NOT_RUN`), never a pass.
