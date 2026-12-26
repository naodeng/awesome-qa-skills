#!/usr/bin/env python3
"""Score completed historical human judgments offline."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

try:
    from .run_skill_eval_with_evidence import package_manifest
except ImportError:
    from run_skill_eval_with_evidence import package_manifest

ROOT = Path(__file__).resolve().parents[1]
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
    parser.add_argument("action", choices=("score", "preview", "score-submission"))
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    try:
        if args.action == "score-submission":
            print(json.dumps(score_submission(SUBMISSION), ensure_ascii=False, indent=2))
        else:
            print(json.dumps(score(args.output, preview=args.action == "preview"), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, IndexError) as exc:
        print(f"Review not completed · {exc}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
