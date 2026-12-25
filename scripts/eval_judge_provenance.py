"""Record the pinned skill-up 0.12.0 singular-Judge configuration contract."""
import copy
import hashlib
import json
from pathlib import Path
import math
import yaml


def digest_value(value):
    # JSON 规范化指纹用于区分 rubric/context，不把模型名当校准配置。
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()


def resolve_judge(config, case):
    # 此仓库和固定版本使用单 judge；未知多 judge 语义不静默猜测。
    if "judges" in config or "judges" in case:
        raise ValueError("plural judges require a separately verified runner contract")
    global_judge = config.get("judge") or {}
    local = case.get("judge") or {}
    effective = copy.deepcopy(local if local.get("type") else global_judge)
    if local.get("type"):
        for key in ("model", "pass_threshold", "timeout_seconds"):
            if effective.get(key) is None or (key == "model" and not effective.get(key)):
                if key in global_judge: effective[key] = copy.deepcopy(global_judge[key])
        context = copy.deepcopy(global_judge.get("context") or {})
        for key, value in (local.get("context") or {}).items():
            if key == "limits": context[key] = {**context.get(key, {}), **value}
            elif value is not None and value != "": context[key] = copy.deepcopy(value)
        if context: effective["context"] = context
    source = "case" if local.get("type") and local.get("pass_threshold") is not None else "eval" if global_judge.get("pass_threshold") is not None else "skill-up-0.12.0-default"
    if effective.get("type") == "agent_judge":
        threshold = effective.get("pass_threshold")
        if threshold is None: threshold = 0.7
        if isinstance(threshold, bool) or not isinstance(threshold, (float, int)) or not math.isfinite(threshold) or not 0 <= threshold <= 1:
            raise ValueError("agent_judge pass_threshold must be finite and between 0 and 1")
        if not effective.get("model") or not effective.get("criteria"):
            raise ValueError("agent_judge requires an explicit model and nonempty criteria")
        effective["pass_threshold"] = threshold
    return effective, source


def judge_record(case_id, judge, threshold_source):
    # requested 只是配置；本地盘点不会伪造 observed 模型或校准结果。
    return {"case_id": case_id, "type": judge.get("type", "rule_based"),
        "requested_model": judge.get("model"), "observed_model": None,
        "pass_threshold": judge.get("pass_threshold"), "threshold_source": threshold_source,
        "criteria_sha256": digest_value(judge.get("criteria", [])),
        "context_sha256": digest_value(judge.get("context")),
        "configuration_sha256": digest_value(judge), "observation_status": "NOT_RUN"}


def suite_judge_records(skill_dir, config):
    records = []
    root = Path(skill_dir).resolve()
    for relative in config.get("cases", {}).get("files", []):
        path = (root / relative).resolve(strict=True)
        if not path.is_relative_to(root): raise ValueError("case path escapes Skill package")
        case = yaml.safe_load(path.read_text())
        judge, source = resolve_judge(config, case)
        records.append(judge_record(case["id"], judge, source))
    return records
