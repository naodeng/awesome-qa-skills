#!/usr/bin/env python3
"""Run pinned NVIDIA static quality checks without changing Skill-local evals."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


VERSION = "1.5.0"
DEFAULT_WORKERS = 4
MAX_WORKERS = 8
ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {"testing-types", "testing-workflows", "skill-engineering"}
SHARED_INPUTS = {
    "scripts/run_skillevaluator.py", "requirements-skillevaluator.txt",
    ".github/workflows/skillevaluator.yml",
}


def discover(root: Path) -> list[str]:
    # 使用完整路径区分中英文同名 Skill，仅扫描正式的 leaf 包。
    return sorted(
        p.parent.relative_to(root).as_posix()
        for p in (root / "skills").glob("*/*/*/SKILL.md")
        if p.parts[-4] in {"zh", "en"} and p.parts[-3] in CATEGORIES
        and not any(part.is_symlink() for part in (p, *p.parents) if part != root.parent)
    )


def select(root: Path, skills: list[str], base: str | None) -> list[str]:
    # 显式路径必须对应正式包；差异模式包含重命名的旧路径和新路径。
    available = discover(root)
    if skills:
        selected = set()
        for raw in skills:
            path = Path(raw)
            path = path if path.is_absolute() else root / path
            rel = path.resolve().relative_to(root.resolve()).as_posix()
            if rel not in available:
                raise ValueError(f"Not a canonical Skill directory: {raw}")
            selected.add(rel)
        return sorted(selected)
    if base:
        changed = subprocess.run(
            ["git", "diff", "--name-only", "--no-renames", "-z", f"{base}...HEAD", "--"],
            cwd=root, check=True, capture_output=True,
        ).stdout.decode("utf-8").split("\0")
        if SHARED_INPUTS.intersection(changed):
            return available
        return [s for s in available if any(p.startswith(s + "/") for p in changed if p)]
    return available


def run_quality(root: Path, skill: str, output: Path, min_score: int) -> dict:
    # 每包独立保存原生报告；超时、缺失或矛盾的证据不得算作通过。
    destination = output / skill
    destination.mkdir(parents=True)
    command = [
        sys.executable, "-c", "from skillevaluator.cli import cli; cli()", "quality-check", str(root / skill),
        "--min-score", str(min_score), "--report", "json,markdown",
        "--output-dir", str(destination),
    ]
    row = {"skill": skill, "status": "BLOCKED", "score": None, "grade": None,
           "command": command, "report": None}
    try:
        row["package_sha256"] = package_hash(root / skill)
        with (destination / "runner.log").open("w", encoding="utf-8") as log:
            completed = subprocess.run(command, cwd=root, stdout=log, stderr=subprocess.STDOUT, timeout=120)
        row["exit_code"] = completed.returncode
        report = destination / "skillevaluator-quality.json"
        data = json.loads(report.read_text(encoding="utf-8"))
        if data.get("version") != VERSION or type(data.get("overall_passed")) is not bool:
            raise ValueError("Missing or unsupported report identity/verdict")
        results = data.get("results", [])
        if len(results) != 1 or not isinstance(results[0].get("quality"), dict):
            raise ValueError("Missing quality evidence")
        result = results[0]
        if package_hash(root / skill) != row["package_sha256"]:
            raise ValueError("Skill package changed during evaluation")
        row["report"] = report.relative_to(output).as_posix()
        row["score"] = result["quality"].get("overall_score")
        row["grade"] = result["quality"].get("grade")
        if data["overall_passed"] and completed.returncode == 0 and result.get("status") == "passed":
            row["status"] = "PASS"
        elif not data["overall_passed"] and completed.returncode == 1 and result.get("status") == "failed":
            row["status"] = "FAIL"
        else:
            row["reason"] = "Incomplete or contradictory CLI/report verdict"
    except (OSError, ValueError, TypeError, KeyError, subprocess.TimeoutExpired) as exc:
        row["reason"] = str(exc)
    return row


def package_hash(package: Path) -> str:
    # 将报告绑定到实际包内容；不跟随包内链接，也不读取本地 Python 缓存。
    digest = hashlib.sha256()
    for path in sorted(package.rglob("*")):
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if path.is_symlink():
            raise ValueError(f"Linked package resource is unsupported: {path.relative_to(package)}")
        if path.is_file():
            digest.update(path.relative_to(package).as_posix().encode() + b"\0")
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    # 默认全量检查；差异模式不把零命中伪装成质量通过。
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--skill", action="append", default=[], help="Repository-relative Skill directory; repeatable")
    scope.add_argument("--base", help="Compare committed changes against BASE...HEAD (requires Git history)")
    scope.add_argument("--all", action="store_true", help="Check all canonical bilingual Skill packages (default)")
    parser.add_argument("--min-score", type=int, default=70)
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS,
                        help=f"Concurrent package checks (1-{MAX_WORKERS}; default: {DEFAULT_WORKERS})")
    parser.add_argument("--advisory", action="store_true", help="Keep score failures non-blocking; evidence/runtime failures still block")
    parser.add_argument("--output-dir", type=Path, help="New report directory, outside skills/ (default: temporary directory)")
    args = parser.parse_args(argv)
    if not 0 <= args.min_score <= 100:
        parser.error("--min-score must be between 0 and 100")
    if not 1 <= args.workers <= MAX_WORKERS:
        parser.error(f"--workers must be between 1 and {MAX_WORKERS}")
    output = args.output_dir.resolve() if args.output_dir else Path(tempfile.mkdtemp(prefix="qa-skillevaluator-"))
    if output == ROOT or output.is_relative_to(ROOT / "skills"):
        parser.error("Reports must be outside Skill packages")
    if output.exists() and any(output.iterdir()):
        parser.error("--output-dir must be new or empty; previous evidence is never reused")
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    status = "BLOCKED"
    reason = None
    try:
        selected = select(ROOT, args.skill, args.base)
        if not selected:
            status, reason = "SKIPPED", "No canonical Skill packages selected; no quality checks ran"
        elif version("skillevaluator") != VERSION:
            reason = f"Install requirements-skillevaluator.txt; expected skillevaluator=={VERSION}"
        else:
            print(f"Running {len(selected)} Skill package(s) with up to {args.workers} workers.", flush=True)
            completed_rows: dict[str, dict] = {}
            with ThreadPoolExecutor(max_workers=args.workers) as executor:
                futures = {
                    executor.submit(run_quality, ROOT, skill, output, args.min_score): skill
                    for skill in selected
                }
                for completed_count, future in enumerate(as_completed(futures), start=1):
                    skill = futures[future]
                    try:
                        row = future.result()
                    except Exception as exc:  # Worker failures are retained as per-package BLOCKED results.
                        row = {"skill": skill, "status": "BLOCKED", "score": None, "grade": None,
                               "report": None, "reason": f"Worker error: {exc}"}
                    completed_rows[skill] = row
                    print(f"[{completed_count}/{len(selected)}] {row['status']} {skill}", flush=True)
            rows = [completed_rows[skill] for skill in selected]
            status = "BLOCKED" if any(r["status"] == "BLOCKED" for r in rows) else (
                "FAIL" if any(r["status"] == "FAIL" for r in rows) else "PASS")
    except (OSError, ValueError, PackageNotFoundError, subprocess.CalledProcessError) as exc:
        reason = str(exc)
    summary = {
        "tool": "NVIDIA/SkillEvaluator", "version": VERSION, "check": "quality-check",
        "scope": {"base": args.base} if args.base else args.skill or "all",
        "timestamp": datetime.now(timezone.utc).isoformat(), "min_score": args.min_score,
        "workers": args.workers,
        "enforcement": "advisory" if args.advisory else "strict",
        "status": status, "reason": reason, "results": rows,
        "security": "NOT_RUN", "tier2": "NOT_RUN", "tier3": "NOT_RUN",
        "publication_evidence": "INCOMPLETE",
    }
    (output / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# NVIDIA SkillEvaluator — static quality", "", f"Status: **{status}**; version: {VERSION}; threshold: {args.min_score}.",
             "", "Scope: quality-check only. Security, Tier 2 and Tier 3: NOT_RUN. Publication evidence: INCOMPLETE.", ""]
    if reason:
        lines.extend([reason, ""])
    lines.extend(["| Skill | Status | Score | Grade |", "| --- | --- | ---: | --- |"])
    lines.extend(f"| {r['skill']} | {r['status']} | {r['score']} | {r['grade']} |" for r in rows)
    (output / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{status}: {len(rows)} Skill package(s); reports: {output}")
    return 0 if status in {"PASS", "SKIPPED"} or (status == "FAIL" and args.advisory) else 1 if status == "FAIL" else 2


if __name__ == "__main__":
    raise SystemExit(main())
