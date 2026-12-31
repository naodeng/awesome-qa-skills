#!/usr/bin/env python3
"""Run a supplied Postman collection only after target and report checks."""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit


SCHEMAS = {
    "https://schema.getpostman.com/json/collection/v2.0.0/collection.json",
    "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
}
VARIABLE = re.compile(r"{{\s*([^{}]+?)\s*}}")
SEND_REQUEST = re.compile(r"\bpm\s*\.\s*sendRequest\s*\(", re.IGNORECASE)
VARIABLE_SET = re.compile(r"\bpm\s*\.\s*(?:environment|collectionVariables|globals|variables)\s*\.\s*set\s*\(\s*([^,]+)", re.IGNORECASE)
URL_ASSIGN = re.compile(r"\bpm\s*\.\s*request\s*\.\s*url(?:\s*\.\s*(?:host|protocol|port))?\s*=(?!=)", re.IGNORECASE)


class RunnerError(Exception):
    pass


def fail(message: str) -> None:
    raise RunnerError(message)


def load_json(path: Path, label: str) -> dict:
    if not path.is_file():
        fail(f"{label} file does not exist or is not a file: {path}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            value = json.load(handle)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        fail(f"{label} is not readable valid JSON: {error}")
    if not isinstance(value, dict):
        fail(f"{label} root must be a JSON object")
    return value


def read_variables(entries, label: str, *, environment: bool) -> dict[str, str]:
    if not isinstance(entries, list):
        fail(f"{label} variables must be a JSON array")
    values: dict[str, str] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            fail(f"{label} variable entries must be JSON objects")
        key = entry.get("key")
        if not isinstance(key, str) or not key.strip():
            fail(f"{label} variable entry is missing a non-empty key")
        if key in values:
            fail(f"{label} contains duplicate variable keys; target resolution would be ambiguous")
        if environment and "enabled" in entry and not isinstance(entry["enabled"], bool):
            fail(f"{label} variable {key!r} has a non-boolean enabled flag")
        if environment and entry.get("enabled") is False:
            continue
        value = entry.get("value", "")
        if value is None or isinstance(value, (str, int, float, bool)):
            values[key] = "" if value is None else str(value)
        else:
            fail(f"{label} variable {key!r} must have a scalar value")
    return values


def collection_requests(items, where: str = "collection"):
    if not isinstance(items, list):
        fail(f"Collection {where} items must be a JSON array")
    for index, item in enumerate(items):
        location = f"{where} item {index + 1}"
        if not isinstance(item, dict):
            fail(f"Collection {location} must be a JSON object")
        if not isinstance(item.get("name"), str) or not item["name"].strip():
            fail(f"Collection {location} must include a non-empty name")
        if "request" in item:
            if "item" in item:
                fail(f"Collection {location} cannot be both a request and a folder")
            request = item["request"]
            if not isinstance(request, dict):
                fail(f"Collection {location} request must be a JSON object")
            yield location, item, request
        elif "item" in item:
            yield from collection_requests(item["item"], f"{location} folder")
        else:
            fail(f"Collection {location} must contain a request or folder items")


def collection_containers(items, where: str = "collection"):
    for index, item in enumerate(items):
        location = f"{where} item {index + 1}"
        yield location, item
        if "item" in item:
            yield from collection_containers(item["item"], f"{location} folder")


def script_sources(container, where: str):
    events = container.get("event", [])
    if not isinstance(events, list):
        fail(f"Collection {where} events must be a JSON array")
    for event in events:
        if not isinstance(event, dict):
            fail(f"Collection {where} event must be a JSON object")
        script = event.get("script", {})
        if not isinstance(script, dict):
            fail(f"Collection {where} event script must be a JSON object")
        if script.get("src"):
            fail(f"Collection {where} external script sources cannot be preflighted")
        source = script.get("exec", [])
        if isinstance(source, str):
            source = [source]
        if not isinstance(source, list) or any(not isinstance(line, str) for line in source):
            fail(f"Collection {where} event script exec must be a string array")
        yield event.get("listen"), "\n".join(source)


def inspect_scripts(collection: dict, items, guarded_variables: set[str]) -> None:
    containers = [(collection, "root")]
    containers.extend((item, location) for location, item in collection_containers(items))
    for container, location in containers:
        for listen, source in script_sources(container, location):
            if SEND_REQUEST.search(source):
                fail(f"Collection script at {location} uses pm.sendRequest; its destination cannot be preflighted")
            if URL_ASSIGN.search(source):
                fail(f"Collection script at {location} rewrites pm.request.url; its destination cannot be preflighted")
            for match in VARIABLE_SET.finditer(source):
                key_expression = match.group(1).strip()
                quoted_key = re.fullmatch(r"(['\"])(.*?)\1", key_expression)
                if quoted_key is None:
                    fail(f"Collection script at {location} sets a variable with a dynamic name; target cannot be bounded")
                if quoted_key.group(2) in guarded_variables:
                    fail(f"Collection script at {location} can change a request host variable")

            # A pre-request handler can mutate the destination through SDK methods
            # or aliases. Only reviewed inline response tests are supported.
            if source.strip() and listen != "test":
                fail(f"Collection {location} has a non-empty pre-request or unknown event script")


def raw_request_url(value, location: str) -> str:
    if isinstance(value, str):
        raw = value
    elif isinstance(value, dict):
        raw = value.get("raw")
        if raw is None:
            protocol = value.get("protocol")
            host = value.get("host")
            port = value.get("port")
            path = value.get("path", [])
            if isinstance(host, list):
                host = ".".join(str(part) for part in host)
            if isinstance(path, list):
                path = "/".join(str(part) for part in path)
            if isinstance(protocol, str) and isinstance(host, str) and isinstance(path, str):
                if isinstance(port, (str, int)) and str(port):
                    host = f"{host}:{port}"
                raw = f"{protocol}://{host}/{path.lstrip('/')}"
        if raw is None:
            fail(f"Collection {location} request URL must include a raw URL")
    else:
        fail(f"Collection {location} request URL must be a string or object")
    if not isinstance(raw, str) or not raw.strip():
        fail(f"Collection {location} request URL must be a non-empty string")
    return raw.strip()


def expand_variables(raw: str, values: dict[str, str]) -> str:
    expanded = raw
    for _ in range(12):
        replaced = VARIABLE.sub(lambda match: values.get(match.group(1).strip(), match.group(0)), expanded)
        if replaced == expanded:
            break
        expanded = replaced
    return expanded


def canonical_target(parts) -> str:
    host = (parts.hostname or "").lower().rstrip(".")
    if not host:
        fail("Collection request URL has no verifiable host")
    try:
        port = parts.port
    except ValueError:
        fail("Collection request URL has an invalid port")
    default_port = (parts.scheme.lower() == "http" and port in (None, 80)) or (
        parts.scheme.lower() == "https" and port in (None, 443)
    )
    if port is not None and not default_port:
        return f"{host}:{port}"
    return host


def parse_allowlist(raw: str) -> set[str]:
    if not raw.strip():
        fail("POSTMAN_ALLOWED_HOSTS must explicitly list authorized request hosts")
    allowed = set()
    for entry in raw.split(","):
        token = entry.strip()
        if not token or "*" in token or "/" in token or "://" in token:
            fail("POSTMAN_ALLOWED_HOSTS must contain exact hosts, comma-separated, without wildcards or schemes")
        try:
            parts = urlsplit("//" + token)
        except ValueError:
            fail("POSTMAN_ALLOWED_HOSTS contains an invalid host entry")
        if parts.username or parts.password or parts.path or parts.query or parts.fragment or not parts.hostname:
            fail("POSTMAN_ALLOWED_HOSTS contains an invalid host entry")
        try:
            port = parts.port
        except ValueError:
            fail("POSTMAN_ALLOWED_HOSTS contains an invalid port")
        host = parts.hostname.lower().rstrip(".")
        allowed.add(f"{host}:{port}" if port is not None else host)
    return allowed


def validate_inputs(collection_path: Path, environment_path: Path, allowlist_raw: str):
    collection = load_json(collection_path, "Collection")
    info = collection.get("info")
    if not isinstance(info, dict) or not isinstance(info.get("name"), str) or not info["name"].strip():
        fail("Collection must include info.name")
    if info.get("schema") not in SCHEMAS:
        fail("Collection info.schema must identify Postman Collection v2.0 or v2.1")
    items = collection.get("item")
    requests = list(collection_requests(items))
    if not requests:
        fail("Collection must contain at least one request")

    environment = load_json(environment_path, "Environment")
    if environment.get("_postman_variable_scope") != "environment":
        fail("Environment _postman_variable_scope must be 'environment'")
    if not isinstance(environment.get("name"), str) or not environment["name"].strip():
        fail("Environment must include a non-empty name")
    env_values = read_variables(environment.get("values"), "Environment", environment=True)
    collection_values = read_variables(collection.get("variable", []), "Collection", environment=False)
    values = {**collection_values, **env_values}
    allowed = parse_allowlist(allowlist_raw)
    guarded_variables = set()
    for location, _item, request in requests:
        if not isinstance(request.get("method"), str) or not request["method"].strip():
            fail(f"Collection {location} request must include a method")
        raw = raw_request_url(request.get("url"), location)
        authority = raw.split("://", 1)[-1].split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]
        guarded_variables.update(match.group(1).strip() for match in VARIABLE.finditer(authority))
        url = expand_variables(raw, values)
        try:
            parts = urlsplit(url)
        except ValueError:
            fail(f"Collection {location} request URL is malformed")
        if parts.scheme.lower() not in {"http", "https"} or not parts.netloc:
            fail(f"Collection {location} request URL must resolve to an absolute HTTP(S) target")
        if "{{" in parts.netloc or "}}" in parts.netloc or parts.username or parts.password:
            fail(f"Collection {location} request URL has an unresolved host variable or embedded credentials")
        target = canonical_target(parts)
        # The SDK can use structured fields even when the export also has raw text.
        fields = request["url"]
        if isinstance(fields, dict) and "raw" in fields and "host" in fields:
            host = fields["host"]
            if isinstance(host, list):
                host = ".".join(str(segment) for segment in host)
            if not isinstance(host, str) or not host:
                fail(f"Collection {location} has an invalid structured host")
            guarded_variables.update(match.group(1).strip() for match in VARIABLE.finditer(host))
            endpoint = (str(fields["protocol"]) + "://" if fields.get("protocol") else "") + host
            if fields.get("port"):
                endpoint += ":" + str(fields["port"])
            endpoint = expand_variables(endpoint, values)
            if "://" not in endpoint:
                endpoint = parts.scheme + "://" + endpoint
            try:
                structured = urlsplit(endpoint)
            except ValueError:
                fail(f"Collection {location} has a malformed structured target")
            if (structured.scheme != parts.scheme or structured.username or structured.password
                    or canonical_target(structured) != target):
                fail(f"Collection {location} raw and structured targets disagree")
        if target not in allowed:
            fail(f"Collection {location} target {target!r} is not in POSTMAN_ALLOWED_HOSTS")
    inspect_scripts(collection, items, guarded_variables)
    return info["name"], environment["name"], allowed


def count_field(value, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        fail(f"Newman report {label} must be a non-negative integer")
    return value


def validate_report(path: Path, expected_collection: str, expected_environment: str, allowed: set[str]) -> None:
    if not path.is_file() or path.stat().st_size == 0:
        fail("Newman exited without producing a non-empty JSON report")
    try:
        with path.open("r", encoding="utf-8") as handle:
            report = json.load(handle)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        fail(f"Newman JSON report is unreadable or invalid: {error}")
    if not isinstance(report, dict) or not isinstance(report.get("run"), dict):
        fail("Newman JSON report is missing the run object")
    if report.get("error"):
        fail("Newman report contains a fatal run error")
    collection = report.get("collection")
    environment = report.get("environment")
    if not isinstance(collection, dict) or not isinstance(collection.get("info"), dict):
        fail("Newman JSON report is missing its Collection information")
    if collection["info"].get("name") != expected_collection:
        fail("Newman JSON report Collection does not match the supplied Collection")
    if not isinstance(environment, dict) or not isinstance(environment.get("name"), str) or not environment["name"].strip():
        fail("Newman JSON report is missing its Environment information")
    if environment["name"] != expected_environment:
        fail("Newman JSON report Environment does not match the supplied Environment")
    run = report["run"]
    stats = run.get("stats")
    if not isinstance(stats, dict):
        fail("Newman report run.stats is missing")
    requests = stats.get("requests")
    assertions = stats.get("assertions")
    if not isinstance(requests, dict) or not isinstance(assertions, dict):
        fail("Newman report request and assertion statistics are required")
    request_total = count_field(requests.get("total"), "stats.requests.total")
    request_pending = count_field(requests.get("pending", 0), "stats.requests.pending")
    request_failed = count_field(requests.get("failed", 0), "stats.requests.failed")
    assertion_total = count_field(assertions.get("total"), "stats.assertions.total")
    assertion_failed = count_field(assertions.get("failed"), "stats.assertions.failed")
    assertion_pending = count_field(assertions.get("pending"), "stats.assertions.pending")
    if request_total == 0 or request_pending != 0 or request_failed != 0:
        fail("Newman report has no completed requests or contains failed or skipped requests")
    if assertion_total == 0:
        fail("Newman report has no assertion evidence")
    assertion_passed = count_field(assertions.get("passed", assertion_total - assertion_failed - assertion_pending), "stats.assertions.passed")
    if assertion_passed + assertion_failed + assertion_pending != assertion_total:
        fail("Newman assertion totals do not reconcile")
    if assertion_failed or assertion_pending:
        fail("Newman report contains failed or skipped assertions")
    executions = run.get("executions")
    if not isinstance(executions, list) or not executions:
        fail("Newman report has no execution records")
    response_count = 0
    assertion_record_count = 0
    for index, execution in enumerate(executions):
        if not isinstance(execution, dict) or not isinstance(execution.get("item"), dict):
            fail(f"Newman execution {index + 1} is malformed")
        response = execution.get("response")
        request = execution.get("request")
        url = request.get("url") if isinstance(request, dict) else None
        if not isinstance(request, dict) or not isinstance(request.get("method"), str) or not request["method"].strip():
            fail(f"Newman execution {index + 1} has no valid request evidence")
        reported_url = raw_request_url(url, f"Newman execution {index + 1}")
        try:
            reported_parts = urlsplit(reported_url)
        except ValueError:
            fail(f"Newman execution {index + 1} reported a malformed request URL")
        if reported_parts.scheme.lower() not in {"http", "https"} or not reported_parts.netloc or reported_parts.username or reported_parts.password:
            fail(f"Newman execution {index + 1} reported an unverifiable request URL")
        if canonical_target(reported_parts) not in allowed:
            fail(f"Newman execution {index + 1} reached a target outside POSTMAN_ALLOWED_HOSTS")
        if not isinstance(response, dict):
            fail(f"Newman execution {index + 1} has no response evidence")
        code = response.get("code")
        if not isinstance(code, int) or isinstance(code, bool) or not 100 <= code <= 599:
            fail(f"Newman execution {index + 1} has no valid HTTP response status")
        response_count += 1
        result_assertions = execution.get("assertions", [])
        if not isinstance(result_assertions, list):
            fail(f"Newman execution {index + 1} assertions must be an array")
        for assertion in result_assertions:
            if not isinstance(assertion, dict) or not isinstance(assertion.get("assertion"), str):
                fail(f"Newman execution {index + 1} contains a malformed assertion result")
            assertion_record_count += 1
            if assertion.get("error") or assertion.get("skipped") or assertion.get("pending"):
                fail("Newman execution records contain a failed or skipped assertion")
    if response_count != request_total:
        fail("Newman report request statistics do not match completed request/response evidence")
    if assertion_record_count != assertion_total:
        fail("Newman report assertion statistics do not match execution assertion records")
    failures = run.get("failures")
    if not isinstance(failures, list):
        fail("Newman report run.failures must be an array")
    if failures:
        fail("Newman report contains one or more failures")


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    collection = Path(os.environ.get("COLLECTION", "collection.json")).expanduser()
    environment = Path(os.environ.get("ENVIRONMENT", "environment.json")).expanduser()
    try:
        expected_collection, expected_environment, allowed = validate_inputs(
            collection, environment, os.environ.get("POSTMAN_ALLOWED_HOSTS", "")
        )
    except RunnerError as error:
        print(f"Preflight failed: {error}", file=sys.stderr)
        return 2

    newman = shutil.which("newman")
    if newman is None:
        print("Newman is not on PATH; install or activate it explicitly. This runner does not install tools.", file=sys.stderr)
        return 127
    report_root = Path(os.environ.get("REPORT_DIR", str(script_dir.parent / "reports"))).expanduser()
    try:
        report_root.mkdir(mode=0o700, parents=True, exist_ok=True)
        report_dir = Path(tempfile.mkdtemp(prefix="run.api-test-postman-", dir=report_root))
    except OSError as error:
        print(f"Cannot create an isolated report directory: {error}", file=sys.stderr)
        return 2
    report_path = report_dir / "newman.json"
    os.umask(0o077)
    command = [
        newman,
        "run",
        str(collection.resolve()),
        "-e",
        str(environment.resolve()),
        "--ignore-redirects",
        "--reporters",
        "cli,json",
        "--reporter-json-export",
        str(report_path),
    ]
    try:
        completed = subprocess.run(command, check=False)
    except OSError as error:
        print(f"Could not start Newman: {error}", file=sys.stderr)
        return 127
    if completed.returncode != 0:
        print(f"Newman exited with status {completed.returncode}; successful completion was not validated.", file=sys.stderr)
        return completed.returncode if completed.returncode > 0 else 128 - completed.returncode
    try:
        validate_report(report_path, expected_collection, expected_environment, allowed)
    except (RunnerError, OSError) as error:
        print(f"Newman report validation failed: {error}", file=sys.stderr)
        return 1
    print(f"Validated Newman report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
