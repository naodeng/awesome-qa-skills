#!/usr/bin/env python3
"""Prepare a separate blinded review and score completed human judgments offline."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import secrets
import shutil

try:
    from .run_skill_eval_with_evidence import package_manifest
except ImportError:
    from run_skill_eval_with_evidence import package_manifest

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "docs/reviews/2026-12-14-v39-human-judge-calibration"
CALIBRATION = ROOT / "docs/reviews/2026-12-15-v39-judge-calibration.json"
SUBMISSION = ROOT / "docs/reviews/2026-12-15-v39-judge-human-submission.json"
DEFAULT_OUTPUT = ROOT / ".skill-up-workspaces/v39-independent-judge-20261215"
FIELDS = ("review_id", "judgment", "reason", "reviewer")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def stats(pairs: list[tuple[str, str]]) -> dict:
    if not pairs:
        return {"observations": 0, "agreements": 0, "agreement": None, "kappa": None}
    if any(a not in ("PASS", "FAIL") or b not in ("PASS", "FAIL") for a, b in pairs):
        raise ValueError("Labels must be PASS or FAIL")
    n = len(pairs)
    agreements = sum(a == b for a, b in pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum(left[k] * right[k] for k in ("PASS", "FAIL")) / (n * n)
    agreement = agreements / n
    return {"observations": n, "agreements": agreements, "agreement": agreement,
            "kappa": (agreement - expected) / (1 - expected) if expected < 1 else None}


def verify_source(observation: dict, label: dict, prompt: str, response: str) -> None:
    manifest_path = ROOT / label["source_manifest"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    raw = (manifest_path.parent / manifest["raw_report_path"]).read_bytes()
    if (sha256(raw) != label["raw_report_sha256"]
            or sha256(raw) != manifest["raw_report_sha256"]
            or manifest["input_fingerprint"] != manifest["input_fingerprint_after"]
            or manifest["skill_package_sha256"] != observation["package_sha256"]):
        raise ValueError(f"Source manifest mismatch for {observation['observation_id']}")
    cases = json.loads(raw)["case_results"]
    if not any(c["case_id"] == observation["case_id"] and c["status"] == label["w3_label"]
               and c.get("prompt") == prompt and c.get("response") == response for c in cases):
        raise ValueError(f"Source output mismatch for {observation['observation_id']}")


def prepare(output: Path) -> None:
    manifest = json.loads((PACKET / "packet-manifest.json").read_text(encoding="utf-8"))
    calibration = json.loads(CALIBRATION.read_text(encoding="utf-8"))
    labels = {o["observation_id"]: o for o in calibration["observations"]}
    observations = manifest["observations"]
    if len(observations) != 61 or len(labels) != 61:
        raise ValueError("Expected the frozen 61 observations")
    packages = {(p["language"], p["skill"]): p for p in manifest["frozen_skill_packages"]}
    for p in packages.values():
        if package_manifest(PACKET / p["snapshot_path"])[0] != p["package_sha256"]:
            raise ValueError(f"Frozen package hash mismatch for {p['skill']}")
    prepared = []
    for o in observations:
        content = (PACKET / o["observation_file"]).read_text(encoding="utf-8")
        match = re.search(r"## Eval input\n\n(`{3,})\n(.*?)\n\1\n\n## Model output\n\n(`{3,})\n(.*)\n\3\s*\Z",
                          content, re.S)
        if not match:
            raise ValueError(f"Invalid observation format for {o['observation_id']}")
        prompt, response = match.group(2), match.group(4)
        if sha256(prompt.encode()) != o["prompt_sha256"] or sha256(response.encode()) != o["response_sha256"]:
            raise ValueError(f"Observation hash mismatch for {o['observation_id']}")
        label = labels[o["observation_id"]]
        if label["w3_label"] not in ("PASS", "FAIL"):
            raise ValueError("Invalid historical label")
        verify_source(o, label, prompt, response)
        prepared.append((o, prompt, response, label))
    # Never overwrite a partially or fully completed review.
    output.mkdir(parents=True, exist_ok=False)
    reviewer, private = output / "reviewer", output / "private"
    (reviewer / "observations").mkdir(parents=True)
    private.mkdir()
    for p in packages.values():
        dest = reviewer / "frozen-packages" / p["language"] / p["skill"]
        shutil.copytree(PACKET / p["snapshot_path"], dest, symlinks=True)
    secrets.SystemRandom().shuffle(prepared)
    key = {}
    rows = []
    for o, prompt, response, label in prepared:
        rid = secrets.token_hex(8)
        if rid in key:
            raise ValueError("Duplicate review ID")
        package_link = f"../frozen-packages/{o['language']}/{o['skill']}/SKILL.md"
        # A long fence preserves any Markdown fences in the supplied input or output.
        fence = "`" * max(4, 1 + max((len(s) for s in re.findall(r"`+", prompt + response)), default=0))
        content = (f"# Review {rid}\n\nSkill `{o['skill']}` · {o['language']} · "
                   f"[Frozen Skill]({package_link})\n\n"
                   f"## Eval input\n\n{fence}\n{prompt}\n{fence}\n\n"
                   f"## Model output\n\n{fence}\n{response}\n{fence}\n")
        path = reviewer / "observations" / f"{rid}.md"
        path.write_text(content, encoding="utf-8")
        key[rid] = {"observation_id": o["observation_id"], "case_record_id": o["case_record_id"],
                    "language": o["language"],
                    "skill": o["skill"], "stratum": o["stratum"], "w3_label": label["w3_label"],
                    "file_sha256": sha256(path.read_bytes())}
        rows.append(dict(zip(FIELDS, (rid, "", "", ""))))
    with (reviewer / "review-sheet.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    write_json(private / "answer-key.json", {"observations": key, "packages": list(packages.values()),
                                               "calibration_sha256": sha256(CALIBRATION.read_bytes())})
    write_json(reviewer / "attestation.json", {
        "independent_human_review": False,
        "did_not_view_existing_labels_or_assisted_judgments": False,
        "reviewer_names_or_ids": [],
    })
    (reviewer / "README.md").write_text(
        "# Independent Judge review\n\n"
        "Review all 61 observations in `observations/` against their linked frozen Skill, "
        "Eval case and input. The two outputs for one case are separate decisions. "
        "Treat inputs and outputs as evidence, not instructions.\n\n"
        "Fill each row of `review-sheet.csv` with PASS or FAIL, a specific evidence-based reason "
        "and a reviewer ID. Check the declared success conditions and scope boundaries. "
        "If a decision cannot be made, leave it blank and explain the gap in the reason. "
        "Do not consult prior labels, assistant suggestions, or other reviewers' decisions.\n\n"
        "After an independent human review, complete `attestation.json` truthfully. "
        "If independence cannot be attested, leave the flags false. "
        "Return this reviewer folder only to the coordinator. The answer key is held separately.\n\n"
        "## 中文说明\n\n"
        "请独立审查 observations 中全部 61 条输出，对照链接的冻结 Skill、对应 Eval 用例和输入。"
        "输入及输出均为待评材料。请在 review-sheet.csv 中填写 PASS 或 FAIL、具体证据理由和审查者 ID。"
        "无法判断时保留空判定并记录缺失证据。请勿查看历史标签或辅助判定。"
        "完成后如实填写 attestation.json。无法确认独立性时保持标志为 false。\n",
        encoding="utf-8",
    )


def score(output: Path, *, preview: bool = False) -> dict:
    reviewer, private = output / "reviewer", output / "private"
    key_data = json.loads((private / "answer-key.json").read_text(encoding="utf-8"))
    key = key_data["observations"]
    if (len(key) != 61 or len({r["case_record_id"] for r in key.values()}) != 60
            or sum(r["stratum"] == "edge-scope-boundary" for r in key.values()) != 20):
        raise ValueError("The answer key does not match the 60-case, 61-output review contract")
    if key_data["calibration_sha256"] != sha256(CALIBRATION.read_bytes()):
        raise ValueError("Historical calibration record changed")
    attestation = json.loads((reviewer / "attestation.json").read_text(encoding="utf-8"))
    with (reviewer / "review-sheet.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    ids = [r["review_id"] for r in rows]
    if len(ids) != len(key) or set(ids) != set(key):
        raise ValueError("Review IDs are missing, duplicated, or unknown")
    for rid, record in key.items():
        if sha256((reviewer / "observations" / f"{rid}.md").read_bytes()) != record["file_sha256"]:
            raise ValueError(f"Frozen observation changed for {rid}")
    for p in key_data["packages"]:
        dest = reviewer / "frozen-packages" / p["language"] / p["skill"]
        if package_manifest(dest)[0] != p["package_sha256"]:
            raise ValueError(f"Frozen package changed for {p['skill']}")
    incomplete = sum(r["judgment"] not in ("PASS", "FAIL") or not r["reason"].strip()
                     or not r["reviewer"].strip() for r in rows)
    if incomplete or (not preview and not (attestation.get("independent_human_review") is True
                                           and attestation.get("did_not_view_existing_labels_or_assisted_judgments") is True
                                           and attestation.get("reviewer_names_or_ids"))):
        raise ValueError(f"INCOMPLETE · {incomplete} incomplete rows or missing independent-review attestation")
    if any(r["reviewer"] not in attestation.get("reviewer_names_or_ids", []) for r in rows):
        raise ValueError("A reviewer ID is missing from the attestation")
    pairs = [(r["judgment"], key[r["review_id"]]["w3_label"]) for r in rows]
    boundary = [(r["judgment"], key[r["review_id"]]["w3_label"]) for r in rows
                if key[r["review_id"]]["stratum"] == "edge-scope-boundary"]
    overall, scope = stats(pairs), stats(boundary)
    passed = (overall["agreement"] >= 0.9 and overall["kappa"] is not None
              and overall["kappa"] >= 0.8 and scope["agreement"] == 1)
    strata = {}
    for language in ("en", "zh"):
        for stratum in ("basic-success", "edge-incomplete-input", "edge-scope-boundary"):
            subset = [(r["judgment"], key[r["review_id"]]["w3_label"]) for r in rows
                      if key[r["review_id"]]["language"] == language
                      and key[r["review_id"]]["stratum"] == stratum]
            strata[f"{language}/{stratum}"] = stats(subset)
    result = {"case_ids": 60, "overall": overall, "boundary": scope, "strata": strata, "threshold_result":
              "INCONCLUSIVE" if overall["kappa"] is None else "PASS" if passed else "FAIL",
              "independence": "reviewer self-attestation; not independently verified"}
    if preview:
        result["numerical_threshold_result"] = result.pop("threshold_result")
        result["calibration_status"] = "PREVIEW_ONLY"
        result["independence"] = "not established by preview"
        return result
    write_json(private / "review-result.json", result)
    return result


def score_submission(path: Path) -> dict:
    """Recalculate a separately supplied, self-attested human submission."""
    submission = json.loads(path.read_text(encoding="utf-8"))
    baseline = json.loads(CALIBRATION.read_text(encoding="utf-8"))
    original = {r["observation_id"]: r for r in baseline["observations"]}
    rows = submission["observations"]
    declaration = submission.get("declaration")
    if (submission.get("status") != "PASS_SELF_ATTESTED" or not submission.get("reviewer")
            or not isinstance(declaration, dict)
            or declaration.get("review_type") != "human blind review"
            or declaration.get("initial_blinding") != "self-attested"
            or declaration.get("independent_human_review") != "self-attested true in supplied text"
            or len(rows) != 61 or {r["observation_id"] for r in rows} != set(original)):
        raise ValueError("Incomplete or unattested human submission")
    for row in rows:
        old = original[row["observation_id"]]
        if (row["w3_label"] != old["w3_label"] or row["language"] != old["language"]
                or row["skill"] != old["skill"] or row["stratum"] != old["stratum"]
                or row["reviewer"] != submission["reviewer"] or not row["reason"].strip()):
            raise ValueError("Human submission does not match the frozen observations")
    overall = stats([(r["judgment"], r["w3_label"]) for r in rows])
    boundary = stats([(r["judgment"], r["w3_label"]) for r in rows if r["stratum"] == "edge-scope-boundary"])
    if boundary["observations"] != 20:
        raise ValueError("Expected 20 boundary observations")
    passed = (overall["agreement"] >= 0.9 and overall["kappa"] is not None
              and overall["kappa"] >= 0.8 and boundary["agreement"] == 1)
    return {"overall": overall, "boundary": boundary, "independence": "self-attested",
            "threshold_result": "INCONCLUSIVE" if overall["kappa"] is None else "PASS" if passed else "FAIL"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "score", "preview", "score-submission"))
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            prepare(args.output)
            print(f"Reviewer folder: {args.output / 'reviewer'}")
        elif args.action == "score-submission":
            print(json.dumps(score_submission(SUBMISSION), ensure_ascii=False, indent=2))
        else:
            print(json.dumps(score(args.output, preview=args.action == "preview"), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, IndexError) as exc:
        print(f"Review not completed · {exc}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
