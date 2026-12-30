#!/usr/bin/env python3
"""Validate bilingual project docs and README Skill classification."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import unquote


PROJECT_PAIRS = (
    ("docs/SKILL_MATCHING_GUIDE.md", "docs/SKILL_MATCHING_GUIDE_EN.md"),
    ("docs/SKILL_MATCHING_REGISTER.md", "docs/SKILL_MATCHING_REGISTER_EN.md"),
    (
        "docs/integrations/SKILLEVALUATOR_INTEGRATION.md",
        "docs/integrations/SKILLEVALUATOR_INTEGRATION_EN.md",
    ),
    ("docs/governance/SKILL_GOVERNANCE_ROADMAP.md", "docs/governance/SKILL_GOVERNANCE_ROADMAP_EN.md"),
    ("docs/reviews/2026-12-19-v22-audit-remediation.md", "docs/reviews/2026-12-19-v22-audit-remediation_EN.md"),
    ("docs/reviews/2026-12-20-v22-business-eval-batches.md", "docs/reviews/2026-12-20-v22-business-eval-batches_EN.md"),
    (
        "docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING.md",
        "docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING_EN.md",
    ),
    (
        "docs/reviews/2026-12-19-skill-distribution-performance-review.md",
        "docs/reviews/2026-12-19-skill-distribution-performance-review_EN.md",
    ),
    ("README.md", "README_EN.md"),
    ("docs/README.md", "docs/README_EN.md"),
    ("skills/zh/README.md", "skills/en/README.md"),
    ("CONTRIBUTING.md", "CONTRIBUTING_EN.md"),
    (
        "docs/contributing/EXTERNAL_SKILL_SUBMISSION.md",
        "docs/contributing/EXTERNAL_SKILL_SUBMISSION_EN.md",
    ),
    ("FAQ.md", "FAQ_EN.md"),
    ("scripts/INSTALL_SKILLS.md", "scripts/INSTALL_SKILLS_EN.md"),
    ("docs/catalog/skills-index.md", "docs/catalog/skills-index_EN.md"),
    ("docs/catalog/skills-graph.md", "docs/catalog/skills-graph_EN.md"),
    ("docs/catalog/skills-composition.md", "docs/catalog/skills-composition_EN.md"),
    (
        "docs/governance/DOCUMENTATION_POLICY.md",
        "docs/governance/DOCUMENTATION_POLICY_EN.md",
    ),
    (
        "docs/governance/SKILL_GOVERNANCE_V1.md",
        "docs/governance/SKILL_GOVERNANCE_V1_EN.md",
    ),
    (
        "docs/governance/DEPRECATION_DECISION_CONTRACT.md",
        "docs/governance/DEPRECATION_DECISION_CONTRACT_EN.md",
    ),
    (
        "docs/governance/BILINGUAL_CONSISTENCY_CONTRACT.md",
        "docs/governance/BILINGUAL_CONSISTENCY_CONTRACT_EN.md",
    ),
    (
        "docs/governance/QUALITY_SCORE_EVAL_CONTRACT.md",
        "docs/governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md",
    ),
    (
        "docs/governance/SKILL_EVALUATION_DESIGN.md",
        "docs/governance/SKILL_EVALUATION_DESIGN_EN.md",
    ),
    (
        "docs/governance/SKILL_EVALUATION_CONTRACT.md",
        "docs/governance/SKILL_EVALUATION_CONTRACT_EN.md",
    ),
    (
        "docs/skill-quality-engineering/README.md",
        "docs/skill-quality-engineering/README_EN.md",
    ),
    (
        "docs/skill-quality-engineering/SKILL_QUALITY_EVALUATION_MODEL.md",
        "docs/skill-quality-engineering/SKILL_QUALITY_EVALUATION_MODEL_EN.md",
    ),
    (
        "docs/skill-quality-engineering/SKILL_EVAL_CONTRACT.md",
        "docs/skill-quality-engineering/SKILL_EVAL_CONTRACT_EN.md",
    ),
    (
        "docs/skill-quality-engineering/SKILL_QUALITY_PILOT.md",
        "docs/skill-quality-engineering/SKILL_QUALITY_PILOT_EN.md",
    ),
    ("docs/skill-quality-engineering/EVALUATION_DESIGN.md", "docs/skill-quality-engineering/EVALUATION_DESIGN_EN.md"),
    ("docs/skill-quality-engineering/QUICK_START.md", "docs/skill-quality-engineering/QUICK_START_EN.md"),
    ("docs/skill-quality-engineering/guides/README.md", "docs/skill-quality-engineering/guides/README_EN.md"),
    ("docs/skill-quality-engineering/guides/LEVEL_ACCEPTANCE.md", "docs/skill-quality-engineering/guides/LEVEL_ACCEPTANCE_EN.md"),
    ("docs/skill-quality-engineering/guides/RISK_BASED_EVALUATION.md", "docs/skill-quality-engineering/guides/RISK_BASED_EVALUATION_EN.md"),
    ("docs/skill-quality-engineering/guides/CLAIM_EVIDENCE_MAPPING.md", "docs/skill-quality-engineering/guides/CLAIM_EVIDENCE_MAPPING_EN.md"),
    ("docs/skill-quality-engineering/guides/BENCHMARK_DESIGN.md", "docs/skill-quality-engineering/guides/BENCHMARK_DESIGN_EN.md"),
    ("docs/skill-quality-engineering/guides/JUDGE_CALIBRATION.md", "docs/skill-quality-engineering/guides/JUDGE_CALIBRATION_EN.md"),
    ("docs/skill-quality-engineering/guides/EVIDENCE_LIFECYCLE.md", "docs/skill-quality-engineering/guides/EVIDENCE_LIFECYCLE_EN.md"),
    ("docs/skill-quality-engineering/guides/SKILL_UP_MAPPING.md", "docs/skill-quality-engineering/guides/SKILL_UP_MAPPING_EN.md"),
    ("docs/skill-quality-engineering/examples/analytical-skill.md", "docs/skill-quality-engineering/examples/analytical-skill_EN.md"),
    ("docs/skill-quality-engineering/examples/executable-skill.md", "docs/skill-quality-engineering/examples/executable-skill_EN.md"),
    ("docs/skill-quality-engineering/examples/router-skill.md", "docs/skill-quality-engineering/examples/router-skill_EN.md"),
    ("docs/skill-quality-engineering/templates/BENCHMARK_PLAN_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/BENCHMARK_PLAN_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/JUDGE_CALIBRATION_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/JUDGE_CALIBRATION_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/PILOT_DECISION_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/PILOT_DECISION_TEMPLATE.md"),
    ("docs/skill-quality-engineering/WORKED_EXAMPLE.md", "docs/skill-quality-engineering/WORKED_EXAMPLE_EN.md"),
    ("docs/skill-quality-engineering/PRACTICE_GUIDE.md", "docs/skill-quality-engineering/PRACTICE_GUIDE_EN.md"),
    ("docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE.md"),
    (
        "docs/governance/WORKFLOW_EVAL_INSTALL_SYNC.md",
        "docs/governance/WORKFLOW_EVAL_INSTALL_SYNC_EN.md",
    ),
    (
        "docs/governance/SKILL_VERSION_HISTORY.md",
        "docs/governance/SKILL_VERSION_HISTORY_EN.md",
    ),
    (
        "docs/governance/CANDIDATE_SKILL_15_STEP_TEMPLATE.md",
        "docs/governance/CANDIDATE_SKILL_15_STEP_TEMPLATE_EN.md",
    ),
    (
        "docs/reviews/2026-12-06-v39-p1-capability-overlap-review.md",
        "docs/reviews/2026-12-06-v39-p1-capability-overlap-review_EN.md",
    ),
    (
        "docs/reviews/2026-12-07-v39-qa115-dependency-eval.md",
        "docs/reviews/2026-12-07-v39-qa115-dependency-eval_EN.md",
    ),
    (
        "docs/reviews/2026-12-14-v39-quality-score-final.md",
        "docs/reviews/2026-12-14-v39-quality-score-final_EN.md",
    ),
    (
        "docs/integrations/SKILLS_CLI_INTEGRATION.md",
        "docs/integrations/SKILLS_CLI_INTEGRATION_EN.md",
    ),
    ("skills/DIRECTORY_GUIDE.md", "skills/DIRECTORY_GUIDE_EN.md"),
    ("skills/EXTERNAL_SNAPSHOT_POLICY.md", "skills/EXTERNAL_SNAPSHOT_POLICY_EN.md"),
    ("skills/SKILL_AUTHORING.md", "skills/SKILL_AUTHORING_EN.md"),
    ("skills/SKILL_STYLE_GUIDE.md", "skills/SKILL_STYLE_GUIDE_EN.md"),
)

MAINTAINED_NAMES = {
    "SKILL.md",
    "README.md",
    "quick-start.md",
    "tutorial.md",
    "output-formats.md",
    "reference.md",
}

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]*)\)")
HTML_LINK = re.compile(r"""<a\s+[^>]*?\bhref\s*=\s*["']([^"']*)["']""", re.IGNORECASE)
FENCED_CODE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)


def maintained_skill_markdown(root: Path, lang: str) -> set[Path]:
    base = root / "skills" / lang
    found: set[Path] = set()
    for path in base.rglob("*.md"):
        rel = path.relative_to(base)
        parts = rel.parts
        if len(parts) < 3:
            continue
        package_tail = parts[2:]
        if set(package_tail[:-1]) & {"examples", "references", "output-templates", "reports", "evals"}:
            continue
        if path.name in MAINTAINED_NAMES or package_tail[0] == "prompts":
            found.add(rel)
    return found


def project_pairs(root: Path) -> list[tuple[str, str]]:
    """固定入口即使两端同时丢失也会报错。新文档从任一语言自动发现。"""
    pairs = set(PROJECT_PAIRS)
    known = {name for pair in pairs for name in pair}
    for path in (root / "docs").rglob("*.md"):
        rel = path.relative_to(root).as_posix()
        if rel in known or rel.startswith("docs/generated/"):
            continue
        stem = rel.removesuffix(".md").removesuffix("_EN")
        pairs.add((stem + ".md", stem + "_EN.md"))
    return sorted(pairs)


def check_installation_docs(root: Path, paths: tuple[str, ...]) -> list[str]:
    """防止复活按包生成的脚本，核对安装命令的来源语言和包名。"""
    findings = []
    for path in ("scripts/generate-install-shortcuts.sh", "scripts/tests/test_install_shortcuts.py"):
        if (root / path).exists():
            findings.append(f"retired installer artifact: {path}")
    if any(p.is_file() for p in (root / "installers").rglob("*")):
        findings.append("retired per-Skill installers directory")
    sources = {
        "en": "naodeng/awesome-qa-skills",
        "zh": "https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh",
    }
    for rel in paths:
        doc = root / rel
        if rel.startswith("docs/reviews/") or not doc.is_file():
            continue
        text = doc.read_text(encoding="utf-8")
        if re.search(r"(?<![\w-])installers[/\\]|generate-install-shortcuts\.sh", text):
            findings.append(f"retired installer reference in {rel}")
        if rel in {"README.md", "README_EN.md", "scripts/INSTALL_SKILLS.md", "scripts/INSTALL_SKILLS_EN.md"}:
            for lang, source in sources.items():
                if f"npx skills add {source} --skill functional-testing" not in text.splitlines():
                    findings.append(f"missing {lang} CLI example in {rel}")
        leaf = re.fullmatch(r"skills/(zh|en)/[^/]+/([^/]+)/README\.md", rel)
        if leaf:
            lang, name = leaf.groups()
            expected = f"npx skills add {sources[lang]} --skill {name}"
            commands = re.findall(r"^[ \t]*npx skills add [^\n]+", text, re.M)
            has_install = re.search(r"^## (?:安装|Installation)$", text, re.M)
            invalid = any(not (cmd.strip() + " ").startswith(expected + " ") for cmd in commands)
            if "install-skills-" in text or (has_install and not commands) or invalid:
                findings.append(f"incorrect Skill install command in {rel}: expected {expected}")
    return findings


def check_process_artifacts(root: Path) -> list[str]:
    """拦截历史草稿、冻结副本和原始运行输出，保留可复核的摘要。"""
    findings = []
    for folder in ("resources", "evals", "evidence"):
        if any(path.is_file() and path.name != ".DS_Store" for path in (root / folder).rglob("*")):
            findings.append(f"retired {folder}/ directory: keep baselines under docs/governance/data/ and fixtures under scripts/tests/fixtures/")
    for pattern in ("docs/governance/PHASE_[013]_*.md", "docs/governance/RELEASE_DOD_V1_*.md",
                    "docs/governance/PROJECT_4_SKILL_CARDS_CLOSEOUT*.md", "scripts/generate_v14_closeout.py",
                    "scripts/generate_project_4_skill_card_closeout.py"):
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                findings.append(f"retired process view: {path.relative_to(root).as_posix()}")
    for folder in ("docs/archive", "docs/superpowers", "docs/reviews", "docs/governance/data", "docs/skill-quality-engineering"):
        for path in sorted((root / folder).rglob("*")):
            if not path.is_file() or path.name == ".DS_Store":
                continue
            parts = path.relative_to(root / folder).parts
            if (folder in {"docs/archive", "docs/superpowers"} or "frozen-packages" in parts
                    or path.name in {"transcript.json", "events.jsonl", "console.log", "run-manifest.json", "report.json", "git-trace.jsonl"}
                    or path.suffix == ".log"
                    or {"artifacts", "reproduction"} & set(parts[:-1])):
                findings.append(f"process artifact in repository: {path.relative_to(root).as_posix()}")
    return findings


def link_targets(document: Path) -> list[str]:
    text = FENCED_CODE.sub("", document.read_text(encoding="utf-8"))
    return MARKDOWN_LINK.findall(text) + HTML_LINK.findall(text)


def has_switch(document: Path, peer: Path) -> bool:
    for target in link_targets(document):
        path = unquote(target.split("#", 1)[0].split("?", 1)[0])
        if path.endswith(peer.name) and (document.parent / path).resolve() == peer.resolve():
            return True
    return False


def check_project_pairs(root: Path) -> list[str]:
    findings: list[str] = []
    for primary_rel, english_rel in project_pairs(root):
        primary = root / primary_rel
        english = root / english_rel
        if not primary.is_file():
            findings.append(f"missing primary document: {primary_rel}")
            continue
        if not english.is_file():
            findings.append(f"missing English mirror: {english_rel}")
            continue
        if not has_switch(primary, english):
            findings.append(f"missing English switch link: {primary_rel}")
        if not has_switch(english, primary):
            findings.append(f"missing Chinese switch link: {english_rel}")
    return findings


def check_registry_sources(root: Path) -> list[str]:
    """Registry 的来源包含自由文本。即使文档双端同时删除，也要检查本地来源。"""
    registry = root / "docs/governance/skill-governance-registry.yaml"
    if not registry.is_file():
        return ["missing governance registry"]
    sources = set(re.findall(r"(?<![\w/])docs/[\w./-]+?\.md\b", registry.read_text(encoding="utf-8")))
    return [f"missing registry source: {name}" for name in sorted(sources) if not (root / name).is_file()]


def section_ids(document: Path) -> set[str]:
    """识别项目采用的 Markdown 标题、重名标题后缀和显式 HTML ID。"""
    text = FENCED_CODE.sub("", document.read_text(encoding="utf-8"))
    anchors = set(re.findall(r"""<[^>]+\sid=["']([^"']+)["']""", text))
    for heading in re.findall(r"^#{1,6}[ \t]+(.+)$", text, re.MULTILINE):
        title = re.sub(r"<[^>]+>", "", heading.strip().lower())
        slug = re.sub(r"[^\w -]", "", title).replace(" ", "-")
        candidate = slug
        number = 0
        while candidate in anchors:
            number += 1
            candidate = f"{slug}-{number}"
        anchors.add(candidate)
    return anchors


def check_relative_links(root: Path, paths: tuple[str, ...]) -> list[str]:
    findings: list[str] = []
    sections: dict[Path, set[str]] = {}
    root = root.resolve()
    for rel in paths:
        document = root / rel
        if not document.is_file():
            continue
        for raw_target in link_targets(document):
            parts = raw_target.strip().strip("<>").split(maxsplit=1)
            if not parts:
                findings.append(f"empty relative link in {rel}")
                continue
            target = parts[0]
            if target.startswith(("/", "http://", "https://", "mailto:")):
                continue
            location, _, fragment = target.partition("#")
            path_part = unquote(location.split("?", 1)[0])
            dest = (document.parent / path_part).resolve() if path_part else document
            if not dest.is_relative_to(root) or not dest.exists():
                findings.append(f"broken relative link in {rel}: {target}")
            elif fragment and dest.suffix == ".md" and dest.is_file():
                anchor = unquote(fragment)
                if re.fullmatch(r"L\d+(?:-L?\d+)?", anchor):
                    findings.append(f"unstable document line link in {rel}: {target}")
                    continue
                if dest not in sections:
                    sections[dest] = section_ids(dest)
                if anchor not in sections[dest]:
                    findings.append(f"missing section in {rel}: {target}")
    return findings


def check_skill_parity(root: Path) -> list[str]:
    zh = maintained_skill_markdown(root, "zh")
    en = maintained_skill_markdown(root, "en")
    findings = [f"missing English Skill document: {p}" for p in sorted(zh - en)]
    findings.extend(f"missing Chinese Skill document: {p}" for p in sorted(en - zh))
    return findings


CATALOG_ROW = re.compile(
    r"\| `([\w-]+)` \| \[中文\]\(\.\./\.\./skills/zh/([\w-]+)/\1/\) "
    r"\| \[English\]\(\.\./\.\./skills/en/\2/\1/\) \| ([^|]+) \|"
)


def check_skill_indexes(root: Path) -> list[str]:
    """总索引必须逐项指向两种语言的真实包，允许专题分组，不允许漏项或乱序。"""
    findings = []
    packages = {
        lang: {p.parent.relative_to(root / "skills" / lang).as_posix()
               for p in (root / "skills" / lang).glob("*/*/SKILL.md")}
        for lang in ("zh", "en")
    }
    sections = ("testing-workflows", "testing-types", "skill-engineering")
    counts = [sum(path.startswith(section + "/") for path in packages["zh"]) for section in sections]
    total = sum(counts)
    order = []
    for suffix in ("", "_EN"):
        index = root / f"docs/catalog/skills-index{suffix}.md"
        if not index.is_file():
            findings.append(f"missing index: {index.name}")
            continue
        rows = []
        text = index.read_text(encoding="utf-8")
        # 目录摘要按三类、单语言总数、双语总数排列。缺少摘要时仍校验表格。
        for summary in re.findall(r"^(?:每种语言包含|Each language contains).+", text, re.M):
            actual = [int(n) for n in re.findall(r"\d+", summary.split("。")[0].split(". ")[0])]
            if actual != [*counts, total, total * 2]:
                findings.append(f"stale package counts in {index.name}: {actual}")
        readme = root / f"README{suffix}.md"
        if readme.is_file():
            column = re.findall(r"^\| [^|]+ \| (\d+) (?:/ 语言|per language) \|", readme.read_text(encoding="utf-8"), re.M)
            if list(map(int, column)) != counts:
                findings.append(f"stale category counts in {readme.name}: expected {counts}")
        for line in text.splitlines():
            if not line.startswith("| `"):
                continue
            match = CATALOG_ROW.fullmatch(line)
            if not match or not match[3].strip():
                findings.append(f"invalid package links in {index.name}: {line}")
                continue
            rows.append(f"{match[2]}/{match[1]}")
        paths = set(rows)
        if len(rows) != len(paths):
            findings.append(f"duplicate package in {index.name}")
        for lang, expected in packages.items():
            if paths != expected:
                findings.append(f"{index.name} differs from {lang}: {sorted(paths ^ expected)}")
        order.append(rows)
    if len(order) == 2 and order[0] != order[1]:
        findings.append("bilingual catalog order differs")
    return findings


def check_catalog(root: Path) -> list[str]:
    findings: list[str] = []
    actual_zh = {p.name for p in (root / "skills/zh/testing-types").iterdir() if p.is_dir()}
    actual_en = {p.name for p in (root / "skills/en/testing-types").iterdir() if p.is_dir()}
    if actual_zh != actual_en:
        findings.append("zh/en testing-type directory names differ")
    # 完整清单、去重及双语顺序由 check_skill_indexes 负责，首页只校验导航和可安装名称。
    for lang, suffix in (("zh", ""), ("en", "_EN")):
        readme = root / f"README{suffix}.md"
        if not readme.is_file():
            findings.append(f"missing catalog: {readme.name}")
            continue
        text = readme.read_text(encoding="utf-8")
        if f"](docs/catalog/skills-index{suffix}.md)" not in text:
            findings.append(f"missing catalog link in {readme.name}")
        packages = {p.parent.name for p in (root / "skills" / lang).glob("*/*/SKILL.md")}
        for skill in re.findall(r"^npx skills add .+? --skill (\S+)", text, re.M):
            if skill not in packages:
                findings.append(f"unknown Skill in {readme.name}: {skill}")
        for count in re.findall(r"badge/skills-(\d+)%20", text):
            if int(count) != 2 * len(packages):
                findings.append(f"stale package badge in {readme.name}")
        for total, directories in re.findall(r"^(?:每种语言有|Each language has) \*\*(\d+).*?\*\*(\d+)", text, re.M):
            if (int(total), int(directories)) != (len(packages), 2 * len(packages)):
                findings.append(f"stale package counts in {readme.name}")
    return findings


def check_chinese_readme_metadata_leak(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.is_file():
        return ["missing catalog: README.md"]
    if re.search(r"\bUse this skill when\b|\btriggers include\b", readme.read_text(encoding="utf-8")):
        return ["English Skill metadata leaked into README.md"]
    return []


def validate(root: Path) -> list[str]:
    project_paths = {path for pair in project_pairs(root) for path in pair}
    # 包内示例与参考资料也可能指向已迁移的章节。
    for path in (root / "skills").rglob("*.md"):
        rel = path.relative_to(root)
        if "node_modules" not in rel.parts and not any(part.endswith("-workspace") for part in rel.parts):
            project_paths.add(rel.as_posix())
    paths = tuple(sorted(project_paths))
    return (
        check_project_pairs(root)
        + check_relative_links(root, paths)
        + check_installation_docs(root, (*paths, "AGENTS.md"))
        + check_process_artifacts(root)
        + check_registry_sources(root)
        + check_skill_parity(root)
        + check_catalog(root)
        + check_skill_indexes(root)
        + check_chinese_readme_metadata_leak(root)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args()
    root = Path(args.repo_root).resolve()
    findings = validate(root)
    for finding in findings:
        print(f"- {finding}")
    print(f"bilingual_docs_findings={len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
