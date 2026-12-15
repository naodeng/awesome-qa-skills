#!/usr/bin/env python3
"""Import the external v3.9-RC review package into a vendored candidate ledger.

The import is read-only for the source package. It preserves the 341-candidate
ledger, the review audit counters, source-file hashes, and the repository
baseline used by ``scripts/reconcile_v39_candidates.py``.

The import does not approve, reject, or implement any candidate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "docs/governance/data/v39-candidates.json"
PACKAGE_NAME = "awesome-qa-skills-global-review-v3.9-RC"
LEDGER_REL = "baseline-review/CANDIDATE_LEDGER.md"
AUDIT_REL = "baseline-review/AUDIT.json"
REQUIRED_OVERLAY = (
    "README.md",
    "REVIEW.md",
    "baseline-review/START_HERE.md",
    "baseline-review/GLOBAL_REVIEW.md",
    "baseline-review/DECISION_RULES.md",
    "baseline-review/M0_BACKLOG.md",
    "baseline-review/QD_DEPENDENCY_CHECK.md",
    LEDGER_REL,
    AUDIT_REL,
)

LEDGER_ROW = re.compile(
    r"^\|\s*(QA-\d{3})\s*\|\s*([a-z0-9-]+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$"
)
PRIORITIES = ("P0", "P1", "P2", "Unassigned")


def parse_ledger(text: str) -> list[dict[str, str]]:
    """Parse the markdown candidate ledger and reject ambiguous duplicate IDs."""
    candidates: list[dict[str, str]] = []
    for line in text.splitlines():
        match = LEDGER_ROW.match(line.strip())
        if not match:
            continue
        candidate_id, slug, priority, design_source, approval = (group.strip() for group in match.groups())
        candidates.append(
            {
                "id": candidate_id,
                "slug": slug,
                "source_priority": priority,
                "design_source": design_source,
                "approval": approval,
            }
        )
    ids = [candidate["id"] for candidate in candidates]
    if len(ids) != len(set(ids)):
        raise ValueError("candidate ledger contains duplicate candidate IDs")
    slugs = [candidate["slug"] for candidate in candidates]
    if len(slugs) != len(set(slugs)):
        duplicate_slugs = sorted({slug for slug in slugs if slugs.count(slug) > 1})
        raise ValueError(f"candidate ledger contains duplicate slugs: {', '.join(duplicate_slugs)}")
    unknown_priorities = sorted({candidate["source_priority"] for candidate in candidates} - set(PRIORITIES))
    if unknown_priorities:
        raise ValueError(f"candidate ledger contains unknown priorities: {', '.join(unknown_priorities)}")
    return candidates


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_files(package_dir: Path) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for path in sorted(package_dir.rglob("*")):
        if not path.is_file() or path.name == ".DS_Store":
            continue
        if path.suffix.lower() not in {".md", ".json"}:
            continue
        records.append(
            {
                "path": path.relative_to(package_dir).as_posix(),
                "sha256": sha256_file(path),
            }
        )
    return records


def git_value(repo_root: Path, *args: str) -> str | None:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return completed.stdout.strip() or None


def repository_baseline(repo_root: Path) -> dict[str, object]:
    """Record the commits and tree used as the reconciliation baseline."""
    ahead_behind = git_value(repo_root, "rev-list", "--left-right", "--count", "main...develop")
    changed_files = git_value(repo_root, "diff", "--name-only", "main..develop")
    changed = changed_files.splitlines() if changed_files else []
    return {
        "branch": git_value(repo_root, "rev-parse", "--abbrev-ref", "HEAD"),
        "commit": git_value(repo_root, "rev-parse", "HEAD"),
        "tree": git_value(repo_root, "rev-parse", "HEAD^{tree}"),
        "main_commit": git_value(repo_root, "rev-parse", "main"),
        "develop_commit": git_value(repo_root, "rev-parse", "develop"),
        "main_develop_ahead_behind": ahead_behind,
        "main_develop_changed_files": len(changed),
    }


def build_payload(package_dir: Path, repo_root: Path) -> dict[str, object]:
    missing = [rel for rel in REQUIRED_OVERLAY if not (package_dir / rel).is_file()]
    if missing:
        raise ValueError("review package is missing required overlay files: " + ", ".join(missing))
    candidates = parse_ledger((package_dir / LEDGER_REL).read_text(encoding="utf-8"))
    audit = json.loads((package_dir / AUDIT_REL).read_text(encoding="utf-8"))
    if not isinstance(audit, dict):
        raise ValueError("review package audit must be a JSON object")
    expected_count = audit.get("candidate_count")
    if expected_count is not None and expected_count != len(candidates):
        raise ValueError(
            f"candidate ledger count {len(candidates)} does not match audit candidate_count {expected_count}"
        )
    priority_counts = {priority: 0 for priority in PRIORITIES}
    for candidate in candidates:
        priority_counts[candidate["source_priority"]] += 1
    files = source_files(package_dir)
    return {
        "schema_version": 1,
        "package": {
            "name": PACKAGE_NAME,
            "audit": audit,
            "priority_counts": priority_counts,
            "file_count": len(files),
            "files": files,
            "overlay_status": "NOT_APPROVED / proposals only; the package does not replace repository rules",
        },
        "baseline": repository_baseline(repo_root),
        "candidates": candidates,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package-dir", required=True, type=Path, help="v3.9-RC review package directory")
    parser.add_argument("--repo-root", default=ROOT, type=Path)
    parser.add_argument("--output", default=DEFAULT_OUTPUT, type=Path)
    parser.add_argument("--check", action="store_true", help="fail instead of writing when the output differs")
    args = parser.parse_args()

    payload = build_payload(args.package_dir.resolve(), args.repo_root.resolve())
    rendered = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    output = args.output.resolve()
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != rendered:
            print(f"stale candidate ledger: {output}")
            return 1
        print(f"candidate ledger up-to-date: {output}")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    print(f"candidates={len(payload['candidates'])} files={payload['package']['file_count']} output={output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
