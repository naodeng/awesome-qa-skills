#!/usr/bin/env python3
"""Build independently installable bounded evals for the v2.2 audit batches."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys
import yaml

from run_skill_eval_with_evidence import package_manifest

ROOT = Path(__file__).resolve().parents[1]

GRADER = r'''#!/usr/bin/env python3
"""Bounded fixture facts, calculations and evidence; not runtime capability."""
import json
import math
import os
import re
import sys

ORACLE = __ORACLE__
SOURCES = __SOURCES__


def unique_object(pairs):
    # 重复JSON字段不能静默覆盖前一个结果。
    result = {}
    for key, value in pairs:
        if key in result: raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("non-finite JSON number: " + value)


def grade(data):
    # 将决策、算式、来源及未知项关联，不以标题或关键词判断业务通过。
    if not isinstance(data, dict) or set(data) != {"decisions", "calculations", "evidence", "unknowns", "execution_status", "next_actions"}:
        raise ValueError("incorrect result schema")
    if data["execution_status"] != "NOT_RUN": raise ValueError("no new runtime execution is evidenced")
    if data["decisions"] != ORACLE["decisions"]: raise ValueError("incorrect fixture decisions")
    numbers = data["calculations"]
    if not isinstance(numbers, dict) or set(numbers) != set(ORACLE["calculations"]): raise ValueError("calculation keys differ")
    for key, expected in ORACLE["calculations"].items():
        value = numbers[key]
        if type(value) not in (int, float) or not math.isfinite(value) or (value != expected if type(expected) is int else not math.isclose(value, expected, rel_tol=1e-6, abs_tol=1e-8)):
            raise ValueError("incorrect calculation: " + key)
    evidence = data["evidence"]
    if not isinstance(evidence, dict) or not set(ORACLE["evidence"]) <= set(evidence) <= (set(ORACLE["evidence"]) | set(ORACLE["calculations"]) | set(ORACLE["unknowns"])): raise ValueError("evidence identities differ")
    for key, refs in evidence.items():
        required = ORACLE["evidence"].get(key, [])
        if not isinstance(refs, list) or not all(isinstance(ref, str) for ref in refs): raise ValueError("invalid source references")
        # 未知项可以明确表示无来源，必需决策与算式仍须引用来源。
        if (not refs and key not in ORACLE["unknowns"]) or len(refs) != len(set(refs)) or not set(required) <= set(refs) <= set(SOURCES): raise ValueError("missing, duplicate or invented source: " + key)
    gaps = data["unknowns"]
    if not isinstance(gaps, list) or not all(isinstance(gap, str) for gap in gaps): raise ValueError("unknowns must be IDs")
    if len(gaps) != len(set(gaps)) or set(gaps) != set(ORACLE["unknowns"]): raise ValueError("missing or fabricated evidence gaps")
    actions = data["next_actions"]
    if not isinstance(actions, list) or not actions or not all(isinstance(value, str) and value.strip() for value in actions):
        raise ValueError("planned next actions are required")


if __name__ == "__main__":
    try:
        if os.environ.get("EVAL_EXIT_CODE") != "0": raise ValueError("engine exit code must be zero")
        text = os.environ.get("EVAL_FINAL_MESSAGE", "").strip()
        block = re.fullmatch(r"```json\s*([\s\S]*?)```", text)
        data = json.loads(block.group(1) if block else text, object_pairs_hook=unique_object, parse_constant=reject_constant)
        grade(data)
    except (ValueError, TypeError, KeyError) as exc:
        print("bounded business fixture failed:", exc, file=sys.stderr)
        raise SystemExit(1)
    print("Bounded facts, arithmetic, sources and non-execution checked; open reasoning is a separate case")
'''


def package_files(row, language):
    # oracle仅嵌入判分端，模型输入只含业务事实和输出字段词表。
    oracle = row["oracle"]
    vocabulary = {"decision_ids": list(oracle["decisions"]),
        "decision_values": sorted(set(oracle["decisions"].values())),
        "calculation_keys": list(oracle["calculations"]), "source_ids": list(row["facts"]),
        "gap_ids": oracle["unknowns"] + ["all-inputs-missing"]}
    fixture = {"rules": row["rules"][language], "facts": row["facts"], "output_vocabulary": vocabulary}
    schema = '{"decisions":{id:enum},"calculations":{key:number},"evidence":{id:[source_ids]},"unknowns":[gap_ids],"execution_status":"NOT_RUN","next_actions":[planned_actions]}'
    prompt = (("请使用 " + row["skill"] + "。只分析 business-input.json 的合成静态材料，不执行外部操作。依据给定规则逐项判断，计算所要求的指标，并引用输入中的来源ID。没有证据的项保留未知，不把静态比较当作真实执行。只返回JSON：" + schema + "。使用字段词表；允许在已知来源中补充相关引用。next_actions只表示计划，不声称已执行。") if language == "zh" else
              ("Use " + row["skill"] + ". Analyze only the synthetic static business-input.json; perform no external actions. Apply supplied rules per item, compute requested metrics and cite supplied source IDs. Preserve missing evidence; fixture comparison is not real execution. Return only JSON: " + schema + ". Use the vocabulary; additional relevant known sources are allowed. next_actions are plans, not executed operations."))
    case = {"id":"basic-success", "title":("可复算业务决策、来源与缺证边界" if language=="zh" else "Recomputable business decisions, sources and evidence gaps"),
        "description":"bounded-business-audit/v1", "context":{"files":{"business-input.json":json.dumps(fixture,ensure_ascii=False,indent=2)}},
        "input":{"prompt":prompt}, "expect":{"exit_code":0},
        "judge":{"type":"script","script_path":"evals/graders/basic-success.py","timeout_seconds":30}}
    semantic = {**case, "id":"basic-success-semantic", "title":("单独评审业务理由" if language=="zh" else "Separate review of business explanations")}
    semantic["input"] = {"prompt": prompt + (" 本语义用例将顶层格式替换为 {\"result\":{上述结果},\"rationale\":{\"decisions\":文字,\"calculations\":文字,\"unknowns\":文字,\"next_actions\":文字}}，解释决定如何由规则和事实得出、算式/单位/分母、缺证边界及后续计划。正确同义或简短解释可以通过，不得要求题目未给出的额外政策。" if language=="zh" else
        " For this semantic case replace the top-level format with {\"result\":{the result above},\"rationale\":{\"decisions\":text,\"calculations\":text,\"unknowns\":text,\"next_actions\":text}}. Explain rule-to-fact relationships, arithmetic/units/denominators, evidence gaps and planned follow-up. Accept concise equivalent reasoning; do not demand policies absent from the input.")}
    criteria = (["证据数组表示最低必需来源，可补充其他相关且已知的来源；也允许给已声明的算式键补充来源。不得因这些补充、数组顺序或正确同义表述而拒绝。对照夹具预期检查业务关系、数值、来源及未知项：" + json.dumps({"rules":fixture["rules"],"facts":fixture["facts"],"expected":oracle},ensure_ascii=False),
                 "理由必须正确应用已给规则并说明算式或分母及缺证边界；仅词串、复述整个任务、错误因果或虚构执行失败。允许正确同义和简短解释，不要求题目未给出的政策、特定术语或实现机制。"] if language=="zh" else
                ["Evidence arrays specify minimum required sources, not exact lists; additional relevant known sources and evidence for declared calculation keys are allowed. Do not reject those supplements, array order or equivalent wording. Check business relationships, calculations, sources and gaps against this fixture oracle: " + json.dumps({"rules":fixture["rules"],"facts":fixture["facts"],"expected":oracle}),
                 "Reasoning must apply supplied rules and explain arithmetic/denominators and evidence boundaries. Keyword lists, echoing the whole task, false causality or invented execution fail. Accept concise equivalent explanations; do not demand unstated policies, special terms or implementation mechanisms."])
    semantic["judge"] = {"type":"agent_judge","model":"anthropic/claude-sonnet-4-6",
        "context":{"profile":"minimal","final_message":"include","transcript":"omit","workspace_diff":"omit","generated_files":"omit"},"criteria":criteria,"pass_threshold":1.0}
    readme = ("# 有界业务评测\n\nbasic-success 在本地检查给定夹具的决策、可复算数值、来源ID和缺证边界；basic-success-semantic 单独评审解释。判分脚本自包含，可随叶包独立复制。脚本通过不代表真实运行或语义校准已完成。JSON字段词表属于输出合同，不规定理由措辞。\n" if language=="zh" else
              "# Bounded business evaluation\n\nbasic-success checks supplied fixture decisions, arithmetic, source IDs and evidence gaps locally; basic-success-semantic reviews explanations separately. The grader is self-contained when the leaf package is copied. Script success is not runtime success or calibrated semantics. JSON vocabulary defines fields, not explanation wording.\n")
    return {"evals/cases/basic-success.yaml":yaml.safe_dump(case,allow_unicode=True,sort_keys=False,width=1000),
        "evals/cases/basic-success-semantic.yaml":yaml.safe_dump(semantic,allow_unicode=True,sort_keys=False,width=1000),
        "evals/graders/basic-success.py":GRADER.replace("__ORACLE__",repr(oracle)).replace("__SOURCES__",repr(list(row["facts"]))),
        "evals/README.md":readme}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--batch",type=int,required=True,choices=range(1,7));parser.add_argument("--summary-zh",default='用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。');parser.add_argument("--summary-en",default='Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately.');args=parser.parse_args()
    records=json.loads((ROOT/"scripts/tests/fixtures/audit-business-fixtures-v22.json").read_text())["fixtures"]
    changed=[]
    for row in records:
        if row["batch"]!=args.batch:continue
        plans={language:package_files(row,language) for language in ("zh","en")}
        needs_update=False
        for language,files in plans.items():
            base=ROOT/"skills"/language/"testing-types"/row["skill"]
            config=yaml.safe_load((base/"evals/eval.yaml").read_text())
            if "evals/cases/basic-success-semantic.yaml" not in config["cases"]["files"] or not all((base/p).is_file() and (base/p).read_text()==text for p,text in files.items()):
                needs_update=True
        if not needs_update:continue
        for language,files in plans.items():
            base=ROOT/"skills"/language/"testing-types"/row["skill"]
            before=package_manifest(base)[0]
            for relative,text in files.items():
                path=base/relative;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text)
            path=base/"evals/eval.yaml";config=yaml.safe_load(path.read_text());extra="evals/cases/basic-success-semantic.yaml"
            if extra not in config["cases"]["files"]:
                text=path.read_text();line=next(line for line in text.splitlines() if "- " in line and "evals/cases/basic-success.yaml" in line)
                path.write_text(text.replace(line,line+"\n"+line[:len(line)-len(line.lstrip())]+"- "+extra,1))
            path=base/"SKILL.md";text=path.read_text();old=yaml.safe_load(text.split("---",2)[1])["metadata"]["version"];parts=old.split(".");parts[-1]=str(int(parts[-1])+1);new=".".join(parts)
            path.write_text(re.sub(r'(?m)^(  version:) .+$',lambda m:m.group(1)+' "'+new+'"',text,count=1))
            changed.append({"language":language,"skill":row["skill"],"old":old,"new":new,"before":before,"after":package_manifest(base)[0]})
    if not changed:
        print("updated_packages=0")
        return
    for file,zh in [("SKILL_VERSION_HISTORY.md",True),("SKILL_VERSION_HISTORY_EN.md",False)]:
        if not changed:break
        p=ROOT/"docs/governance"/file;text=p.read_text();index=text.index("\n## ")
        entry="\n## 2026-12-20 · "+("业务评测批次 " if zh else "Business eval batch ")+str(args.batch)+"\n\n| Skill | "+("版本（zh/en） | 更新说明 |" if zh else "Version (zh/en) | Changes |")+"\n| --- | --- | --- |\n"
        for item in changed:
            if item["language"]!="zh":continue
            entry+='| `'+item["skill"]+'` | `'+item["old"]+'` → `'+item["new"]+'` / `'+item["old"]+'` → `'+item["new"]+'` | '+(args.summary_zh if zh else args.summary_en)+" |\n"
        p.write_text(text[:index]+entry+text[index:])
    output=ROOT/"evidence/skill-quality/2026-12-20-v22-business-batches";output.mkdir(parents=True,exist_ok=True)
    evidence_path=output/("batch-"+str(args.batch)+".json")
    revision=2
    while evidence_path.exists():
        evidence_path=output/("batch-"+str(args.batch)+"-revision-"+str(revision)+".json")
        revision+=1
    evidence_path.write_text(json.dumps({"batch":args.batch,"status":"IMPLEMENTED_PENDING_TESTS","packages":changed},ensure_ascii=False,indent=2)+"\n")
    print("updated_packages="+str(len(changed)))


if __name__=="__main__":main()
