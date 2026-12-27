#!/usr/bin/env python3
from __future__ import annotations

import argparse
import ast
import csv
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import asdict, dataclass
from pathlib import Path

import yaml


LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
SECTIONS = ("testing-types", "testing-workflows", "skill-engineering")


@dataclass
class Finding:
    severity: str
    kind: str
    skill: str
    file: str
    detail: str


def discover_skill_dirs(repo_root: Path) -> list[Path]:
    bases = [repo_root / "skills" / lang / section for lang in ("zh", "en") for section in SECTIONS]
    result: list[Path] = []
    for b in bases:
        if not b.exists():
            continue
        for d in sorted([p for p in b.iterdir() if p.is_dir() and not p.is_symlink()]):
            # skill-up default output dirs sit beside skills; never treat as skills
            if d.name.endswith("-workspace"):
                continue
            result.append(d.resolve())
    # de-dup while preserving order
    seen: set[str] = set()
    deduped: list[Path] = []
    for p in result:
        key = str(p)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(p)
    return deduped


def _skill_identity(path: Path) -> tuple[str, str] | None:
    parts = path.parts
    if "testing-types" in parts:
        i = parts.index("testing-types")
        if i + 1 < len(parts):
            return ("testing-types", parts[i + 1])
    if "testing-workflows" in parts:
        i = parts.index("testing-workflows")
        if i + 1 < len(parts):
            return ("testing-workflows", parts[i + 1])
    if "skill-engineering" in parts:
        i = parts.index("skill-engineering")
        if i + 1 < len(parts):
            return ("skill-engineering", parts[i + 1])
    return None


def _is_allowed_cross_language_prompt_link(source: Path, target: Path) -> bool:
    # Keep existing policy: allow direct zh/en counterpart links for prompt files.
    if source.parent.name != "prompts" or target.parent.name != "prompts":
        return False
    sid = _skill_identity(source)
    tid = _skill_identity(target)
    if not sid or not tid or sid[0] != tid[0]:
        return False
    s_name = sid[1]
    t_name = tid[1]
    # New canonical layout: same skill name under zh/en folders.
    if s_name == t_name:
        return True
    # Legacy layout: language split by -en suffix.
    if s_name.endswith("-en"):
        return s_name[:-3] == t_name
    if t_name.endswith("-en"):
        return t_name[:-3] == s_name
    return False


def markdown_issues(text: str) -> list[str]:
    """只检查正文中的标题与完整管道表格，忽略 YAML 头及围栏示例。"""
    issues = []
    lines = text.splitlines()
    front = bool(lines and lines[0] == "---")
    fence = ""
    width = 0
    for number, line in enumerate(lines, 1):
        if front:
            if number > 1 and line == "---":
                front = False
            continue
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = ""
            continue
        marker = re.match(r"`{3,}|~{3,}", stripped)
        if marker:
            fence = marker[0]
            width = 0
            continue
        before = lines[number - 2].strip() if number > 1 else ""
        after = lines[number].strip() if number < len(lines) else ""
        if re.match(r"^#{1,6} ", line) and (before or after):
            issues.append(f"{number}: separate heading from adjacent content")
        if not (stripped.startswith("|") and stripped.endswith("|")):
            width = 0
            continue
        cells = re.split(r"(?<!\\)\|", stripped)[1:-1]
        if not width:
            width = len(cells)
            if before or not re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)+", after):
                issues.append(f"{number}: table needs blank line, header and delimiter")
        elif len(cells) != width:
            issues.append(f"{number}: expected {width} table cells, got {len(cells)}")
    if fence:
        issues.append("unclosed code fence")
    return issues


def check_language_indexes(root: Path) -> list[Finding]:
    """由实际目录核对每种语言的表格条目，拒绝遗漏、重复、错链与顺序漂移。"""
    findings = []
    order = {}
    for lang in ("zh", "en"):
        base = root / "skills" / lang
        index = base / "README.md"
        rel = index.relative_to(root).as_posix()
        if not index.is_file():
            findings.append(Finding("high", "missing", lang, rel, "Missing index"))
            continue
        text = index.read_text(encoding="utf-8")
        for issue in markdown_issues(text):
            findings.append(Finding("high", "markdown", lang, rel, issue))
        expected = sorted((section, path.parent.name) for section in SECTIONS
                          for path in (base / section).glob("*/SKILL.md")
                          if not path.parent.name.endswith("-workspace"))
        rows = re.findall(r"^\| [^|\n]+ \| \[`([\w-]+)`\]\(([\w-]+)/([\w-]+)/\) \|$", text, re.M)
        order[lang] = [(section, slug) for label, section, slug in rows if slug == label]
        if sorted(order[lang]) != expected or len(rows) != len(expected):
            missing = set(expected) - set(order[lang])
            extra = set(order[lang]) - set(expected)
            findings.append(Finding("high", "index", lang, rel,
                                    f"Check duplicate or malformed rows, missing={sorted(missing)}, extra={sorted(extra)}"))
    if order.get("zh") != order.get("en"):
        findings.append(Finding("high", "index", "zh/en", "skills", "Skill order differs between languages"))
    return findings


def check_example(path: Path) -> None:
    """只解析数据与 Python 语法，不导入或执行包内代码。"""
    if path.stat().st_size == 0 and path.name != "__init__.py":
        raise ValueError("empty example")
    suffix = path.suffix.lower()
    if suffix == ".json":
        json.loads(path.read_bytes())
    elif suffix in {".yaml", ".yml"}:
        list(yaml.safe_load_all(path.read_bytes()))
    elif suffix in {".xml", ".wsdl", ".xsd"}:
        ET.parse(path)
    elif suffix == ".py":
        ast.parse(path.read_bytes())
    elif suffix in {".csv", ".tsv"}:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            widths = {len(row) for row in csv.reader(stream, delimiter="," if suffix == ".csv" else "\t", strict=True) if row}
        if len(widths) != 1:
            raise ValueError("inconsistent example columns")
    elif suffix == ".docx":
        with zipfile.ZipFile(path) as archive:
            ET.fromstring(archive.read("word/document.xml"))


def scan_skill(skill_dir: Path, repo_root: Path) -> list[Finding]:
    findings: list[Finding] = []
    rel_skill = str(skill_dir.relative_to(repo_root))

    # Completeness checks
    if not (skill_dir / "SKILL.md").exists():
        findings.append(Finding("high", "missing", rel_skill, rel_skill, "Missing SKILL.md"))

    prompts = skill_dir / "prompts"
    if not prompts.exists() or not any(prompts.glob("*.md")):
        findings.append(Finding("high", "missing", rel_skill, rel_skill, "Missing prompts/*.md"))
    if (prompts / "zh").exists() or (prompts / "en").exists():
        findings.append(
            Finding(
                "medium",
                "layout",
                rel_skill,
                rel_skill,
                "prompts/ should not contain zh/ or en/ subdirectories",
            )
        )

    # In this repository, skills generally include agents/openai.yaml
    if not (skill_dir / "agents" / "openai.yaml").exists():
        findings.append(Finding("medium", "missing", rel_skill, rel_skill, "Missing agents/openai.yaml"))

    evals = skill_dir / "evals"
    eval_yaml = evals / "eval.yaml"
    eval_cases = evals / "cases"
    if not eval_yaml.exists():
        findings.append(Finding("high", "missing", rel_skill, rel_skill, "Missing evals/eval.yaml"))
    if not eval_cases.exists() or not any(eval_cases.glob("*.yaml")):
        findings.append(Finding("high", "missing", rel_skill, rel_skill, "Missing evals/cases/*.yaml"))

    # 仅检查包内缓存的本地参考，不要求不同语言复制相同的可选资产。
    seen: dict[bytes, str] = {}
    for ref in sorted((skill_dir / "references/local").rglob("*.md")):
        if not ref.is_file() or ref.is_symlink():
            continue
        name = ref.relative_to(repo_root).as_posix()
        if ref.name.startswith(("Users-", "Users_", "home-")):
            findings.append(Finding("high", "local_snapshot", rel_skill, name, "Machine-specific filename"))
        body = ref.read_bytes()
        if body in seen:
            findings.append(Finding("high", "duplicate_reference", rel_skill, name, seen[body]))
        seen[body] = name

    has_example = False
    for example in (skill_dir / "examples").rglob("*"):
        if not example.is_file() or "node_modules" in example.parts or example.name == ".DS_Store":
            continue
        if "__pycache__" in example.parts:
            continue
        if example.name == "README.md" and re.fullmatch(
            r"# [^\n]+\s+(?:本技能的示例目录|本目录包含[^\n。]+示例)。",
            example.read_text(encoding="utf-8").strip(),
        ):
            findings.append(Finding("high", "empty_examples", rel_skill, str(example.relative_to(repo_root)), "Placeholder index"))
            continue
        try:
            check_example(example)
            if not example.name.startswith(".") and example.stat().st_size:
                has_example = True
        except (ValueError, SyntaxError, ET.ParseError, csv.Error, yaml.YAMLError, zipfile.BadZipFile, KeyError) as exc:
            findings.append(Finding("high", "invalid_example", rel_skill, str(example.relative_to(repo_root)), str(exc)))

    entry = skill_dir / "SKILL.md"
    if entry.is_file():
        text = entry.read_text(encoding="utf-8")
        if not has_example:
            for line in text.splitlines():
                if "`examples/`" in line and not re.search(
                    r"\b(?:exists?|present|available|contains)\b|存在|包含|可用|提供", line, re.I
                ):
                    findings.append(Finding("high", "missing_examples", rel_skill, str(entry.relative_to(repo_root)), line))
        for name in set(re.findall(r"(?<![\w/.-])((?:prompts|references|examples|scripts|evals)/[\w./-]+\.(?:md|js|py|sh|json|yaml|csv))\b", text)):
            target = (skill_dir / name).resolve()
            if not target.is_relative_to(skill_dir.resolve()) or not target.is_file():
                findings.append(Finding("high", "missing_resource", rel_skill, str(entry.relative_to(repo_root)), name))

    # Independence checks for markdown links
    for md in skill_dir.rglob("*.md"):
        if "node_modules" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        for problem in markdown_issues(text):
            findings.append(Finding("medium", "markdown", rel_skill, str(md.relative_to(repo_root)), problem))
        # 旧的无语言分区路径在独立安装及当前仓库中都无法使用。
        for stale in re.findall(r"(?<![\w/.-])skills/(?:testing-types|testing-workflows|skill-engineering)/[\w./-]+", text):
            findings.append(Finding("high", "obsolete_path", rel_skill, str(md.relative_to(repo_root)), stale))
        for m in LINK_RE.finditer(text):
            raw = m.group(2).strip()
            if raw.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link = raw.split("#", 1)[0].split("?", 1)[0]
            if not link:
                continue
            target = (md.parent / link).resolve()
            rel_md = str(md.relative_to(repo_root))
            if not target.exists():
                findings.append(Finding("high", "broken_link", rel_skill, rel_md, f"{raw} -> {target}"))
                continue
            if not target.is_relative_to(skill_dir.resolve()):
                if _is_allowed_cross_language_prompt_link(md, target):
                    continue
                findings.append(
                    Finding(
                        "medium",
                        "external_link",
                        rel_skill,
                        rel_md,
                        f"{raw} -> {target}",
                    )
                )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate all skills for integrity and independence.")
    parser.add_argument("--report-json", help="Write JSON report path")
    parser.add_argument("--report-md", help="Write Markdown report path")
    parser.add_argument("--fail-on-findings", action="store_true", help="Exit non-zero when findings exist")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    skill_dirs = discover_skill_dirs(repo_root)
    findings: list[Finding] = []
    findings.extend(check_language_indexes(repo_root))
    # 数量对账看不到表格中途被说明段落截断，因此分发入口也要检查 Markdown。
    guides = list((repo_root / "skills").glob("*.md"))
    for suffix in ("", "_EN"):
        for stem in ("README", "docs/catalog/skills-index", "docs/SKILL_MATCHING_REGISTER", "docs/SKILL_MATRIX"):
            guides.append(repo_root / f"{stem}{suffix}.md")
    for path in sorted(guides):
        if not path.is_file():
            findings.append(Finding("high", "missing", "catalog", str(path.relative_to(repo_root)), "Missing guide"))
            continue
        for problem in markdown_issues(path.read_text(encoding="utf-8")):
            findings.append(Finding("medium", "markdown", "skills", str(path.relative_to(repo_root)), problem))
    for d in skill_dirs:
        findings.extend(scan_skill(d, repo_root))

    high = sum(1 for f in findings if f.severity == "high")
    medium = sum(1 for f in findings if f.severity == "medium")
    summary = {
        "repo_root": str(repo_root),
        "skills_scanned": len(skill_dirs),
        "total_findings": len(findings),
        "high": high,
        "medium": medium,
    }

    if args.report_json:
        out = Path(args.report_json)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            json.dumps(
                {
                    "summary": summary,
                    "findings": [asdict(f) for f in findings],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    if args.report_md:
        out = Path(args.report_md)
        out.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "# Skills Integrity Validation Report",
            "",
            f"- Skills scanned: **{summary['skills_scanned']}**",
            f"- Total findings: **{summary['total_findings']}**",
            f"- High: **{summary['high']}**",
            f"- Medium: **{summary['medium']}**",
            "",
            "## Findings",
        ]
        if not findings:
            lines.append("No issues found.")
        else:
            for i, f in enumerate(findings[:500], 1):
                lines.append(f"{i}. [{f.severity.upper()}] `{f.kind}` `{f.skill}` `{f.file}` - {f.detail}")
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"skills_scanned={summary['skills_scanned']}")
    print(f"total_findings={summary['total_findings']}")
    print(f"high={summary['high']}")
    print(f"medium={summary['medium']}")
    if args.fail_on_findings and findings:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
