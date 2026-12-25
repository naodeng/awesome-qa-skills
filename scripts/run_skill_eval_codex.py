#!/usr/bin/env python3
"""Run selected cases with a matching Codex/OpenAI agent and Judge profile."""
from __future__ import annotations

import argparse
from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
import fnmatch
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

import yaml

from eval_judge_provenance import resolve_judge, judge_record

from run_skill_eval_with_evidence import main as run_evidence, package_manifest


def write_profile_yaml(package: Path, relative: str, value: dict) -> None:
    # 先确认父目录位于派生包内，再将叶链接替换为独立文件。
    relative_path = Path(relative)
    if relative_path.anchor or ".." in relative_path.parts:
        raise ValueError("derived path must be relative to the Skill package")
    path = package / relative_path
    if not path.parent.resolve(strict=True).is_relative_to(package.resolve(strict=True)):
        raise ValueError("derived path escapes the Skill package")
    if path.is_symlink():
        path.unlink()
    path.write_text(yaml.safe_dump(value, allow_unicode=True, sort_keys=False))


def prepare_profile(source: Path, output: Path, patterns: list[str], model: str, reasoning_effort=None) -> dict:
    # 先验证来源和选例，再创建派生副本；绝不改原包或旧运行目录。
    source = source.resolve(strict=True)
    output = output.resolve()
    if not (source / "SKILL.md").is_file():
        raise ValueError("--skill-dir must identify a Skill package")
    if output.is_relative_to(source):
        raise ValueError("output must be outside the Skill package")
    if output.exists():
        raise ValueError("output already exists; preserve previous evidence")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", model):
        raise ValueError("--model must be a native OpenAI model ID, without a provider prefix")
    config_path = (source / "evals/eval.yaml").resolve(strict=True)
    if not config_path.is_relative_to(source):
        raise ValueError("configuration path escapes the Skill package")
    config = yaml.safe_load(config_path.read_text())
    selected = []
    for relative in config["cases"]["files"]:
        relative_path = Path(relative)
        if relative_path.anchor or ".." in relative_path.parts:
            raise ValueError("case path must be relative to the Skill package")
        path = (source / relative_path).resolve(strict=True)
        if not path.is_relative_to(source):
            raise ValueError("case path escapes the Skill package")
        case = yaml.safe_load(path.read_text())
        if any(fnmatch.fnmatchcase(case["id"], pattern) for pattern in patterns):
            selected.append((relative, case))
    if not selected:
        raise ValueError("no case IDs matched; no output written")
    before, entries = package_manifest(source)
    output.mkdir(parents=True)
    package = output / "input" / source.name
    shutil.copytree(source, package, symlinks=True,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    config["engine"] = {"name": "codex"}
    config["cases"]["files"] = [relative for relative, _ in selected]
    config["benchmark"] = {"enabled": False}
    write_profile_yaml(package, "evals/eval.yaml", config)
    judge_configurations = []
    for relative, case in selected:
        # 按固定版本解析套件继承，再显式冻结派生连接与有效阈值。
        judge, threshold_source = resolve_judge(config, case)
        if judge.get("type") == "agent_judge":
            judge.pop("engine", None)
            judge["model"] = "openai/" + model
            case["judge"] = judge
        judge_configurations.append(judge_record(case["id"], judge, threshold_source))
        write_profile_yaml(package, relative, case)
    profile = {
        "schema": "codex-eval-profile/v1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "source_package_sha256": before,
        "execution_package_sha256": package_manifest(package)[0],
        "source_file_manifest": entries,
        "input_directory": package.relative_to(output).as_posix(),
        "selected_case_ids": [case["id"] for _, case in selected],
        "judge_configurations": judge_configurations,
        "engine": "codex", "agent_model": model, "judge_model": "openai/" + model,
        "benchmark_enabled": False, "bypass_sandbox": False,
        "scope": "Selected derived configuration only; not a full original-suite or independent-model claim",
    }
    if reasoning_effort:
        profile["reasoning_effort"] = reasoning_effort
        profile["sandbox_mode"] = "workspace-write"
        profile["invocation_log"] = "codex-invocations.jsonl"
        profile["expected_codex_invocations"] = len(selected) + sum(
            sum(j.get("type") == "agent_judge" for j in case.get("judges", [case.get("judge", config.get("judge", {}))]))
            for _, case in selected)
    (output / "profile.json").write_text(json.dumps(profile, ensure_ascii=False, indent=2) + "\n")
    return profile


def observed_codex_contexts(run_dir: Path) -> list[dict]:
    # 只记录 Codex 运行轨迹中的模型、推理档位和沙箱，不保存对话内容。
    contexts = []
    for path in sorted(run_dir.rglob("rollout-*.jsonl")):
        with path.open(encoding="utf-8") as stream:
            for line in stream:
                event = json.loads(line)
                if event.get("type") == "turn_context":
                    payload = event.get("payload", {})
                    contexts.append({"model": payload.get("model"), "effort": payload.get("effort"),
                        "sandbox_mode": (payload.get("sandbox_policy") or {}).get("type")})
    return contexts


@contextmanager
def codex_effort_environment(output: Path, effort: str):
    # skill-up 通过 Bash 启动 Codex，在本次子进程内传递明确的模型档位。
    executable = shutil.which("codex")
    if not executable or not shutil.which("bash"):
        raise ValueError("Codex and Bash are required for an explicit reasoning effort")
    keys = ("BASH_ENV", "QA_CODEX_PYTHON", "QA_CODEX_SHIM", "QA_CODEX_EXECUTABLE",
            "QA_CODEX_EFFORT", "QA_CODEX_INVOCATION_LOG")
    previous = {key: os.environ.get(key) for key in keys}
    with tempfile.TemporaryDirectory(prefix="qa-codex-effort-") as temporary:
        startup = Path(temporary) / "bash-env"
        startup.write_text('codex() { "$QA_CODEX_PYTHON" "$QA_CODEX_SHIM" "$@"; }\n')
        os.environ.update({"BASH_ENV": str(startup), "QA_CODEX_PYTHON": sys.executable,
            "QA_CODEX_SHIM": str(Path(__file__).with_name("codex_eval_shim.py")),
            "QA_CODEX_EXECUTABLE": str(Path(executable).resolve()), "QA_CODEX_EFFORT": effort,
            "QA_CODEX_INVOCATION_LOG": str((output / "codex-invocations.jsonl").resolve())})
        try:
            yield
        finally:
            for key, value in previous.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value


def main(argv=None):
    # 模型由调用者显式指定，避免硬编码宿主默认模型或改全局配置。
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--case", required=True, action="append", dest="patterns")
    parser.add_argument("--model", required=True)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--reasoning-effort", choices=("low", "medium", "high", "xhigh", "max"))
    args = parser.parse_args(argv)
    try:
        profile = prepare_profile(args.skill_dir, args.output_dir, args.patterns, args.model, args.reasoning_effort)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print("Selected case IDs: " + ", ".join(profile["selected_case_ids"]), flush=True)
    if args.prepare_only:
        return 0
    package = args.output_dir / profile["input_directory"]
    environment = codex_effort_environment(args.output_dir, args.reasoning_effort) if args.reasoning_effort else nullcontext()
    try:
        with environment:
            code = run_evidence([
                "--skill-dir", str(package), "--eval-file", "evals/eval.yaml",
                "--output-dir", str(args.output_dir / "run"), "--engine", "codex", "--",
                "--parallelism", "1", "--model", args.model,
                "--engine-kwarg", "bypass_sandbox=false",
            ])
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if args.reasoning_effort:
        log = args.output_dir / "codex-invocations.jsonl"
        calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
        contexts = observed_codex_contexts(args.output_dir / "run")
        profile["observed_codex_contexts"] = contexts
        verified = len(calls) >= profile["expected_codex_invocations"] and all(c["model"] == args.model and c["reasoning_effort"] == args.reasoning_effort
            and c["sandbox_mode"] == "workspace-write" for c in calls) and len(contexts) >= profile["expected_codex_invocations"] and all(
                c["model"] == args.model and c["effort"] == args.reasoning_effort and c["sandbox_mode"] == "workspace-write" for c in contexts)
        profile["execution_configuration_status"] = "VERIFIED" if verified else "UNVERIFIED"
        if not verified:
            code = 2
    # 原包若被其他进程改变，保留结果并标记来源漂移，不能继续算当前输入通过。
    profile["source_package_sha256_after"] = package_manifest(args.skill_dir)[0]
    if profile["source_package_sha256_after"] != profile["source_package_sha256"]:
        profile["source_status"] = "STALE"
        code = 2
    else:
        profile["source_status"] = "UNCHANGED"
    (args.output_dir / "profile.json").write_text(json.dumps(profile, ensure_ascii=False, indent=2) + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
