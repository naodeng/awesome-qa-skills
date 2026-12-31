# Postman API Testing Setup and CI Notes

## Prerequisites and Inputs

- Use Bash, Python 3, and an explicitly installed Newman executable available on `PATH`; record the installed Newman version with `newman --version`. The packaged runner uses only Python's standard library and does not install tools or packages.
- Provide a Postman Collection v2.0 or v2.1 JSON file and an exported Environment JSON file. The environment must have `_postman_variable_scope: "environment"`, a name, and a `values` array.
- Keep credentials in a controlled environment file or CI secret injection. Do not commit live credentials. Newman JSON reports can contain sensitive request, response, and environment data; review and redact them before uploading artifacts.
- Before execution, inspect the collection's pre-request and test scripts, especially any code that can rewrite request URLs. The runner checks declared request hosts after resolving environment and collection variables, and blocks `pm.sendRequest`, `pm.request.url` rewrites, and writes to host variables because their destinations cannot be preflighted. It also disables redirects so an approved server cannot send Newman to an unapproved host.

## Authorized Local Run

Set `POSTMAN_ALLOWED_HOSTS` to exact authorized hostnames, separated by commas. Wildcards and URL schemes are rejected. A non-default port must be included as `host:port`. The supplied `baseUrl` and every declared request must resolve to one of these targets.

```bash
COLLECTION=./postman/collection.json \
ENVIRONMENT=./postman/environment.staging.json \
POSTMAN_ALLOWED_HOSTS=api.example.test \
REPORT_DIR=./reports \
bash /path/to/api-test-postman/scripts/run-tests.sh
```

The example does not provide credentials or authorize a real target by itself. Only run it after the host is approved and the collection and environment are reviewed. Newman must already be installed and available on `PATH`.

Each invocation creates a private, unique report directory. The runner prints the report path only after checking that Newman exited successfully and that the JSON includes completed requests, assertion results, coherent statistics, and no failures or skipped assertions. Redirects are not followed; collections that depend on them need an explicit review and a separately authorized execution plan. A missing or invalid report fails the command. A non-zero Newman exit code is preserved.

## CI Guidance

- Run only a smoke collection against a specifically approved test environment on pull requests.
- Run broader regression on release branches or scheduled jobs only when its targets and test data have been authorized.
- Treat the validated JSON report as required run evidence, and preserve it only after reviewing sensitive content.
- Do not turn a missing report into a pass; the runner requires the Newman JSON report to confirm execution and assertion results.
