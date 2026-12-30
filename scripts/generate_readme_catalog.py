"""从双语索引生成首页折叠目录，保留标记外的手写内容。"""
from __future__ import annotations

import argparse
from pathlib import Path

if __package__:
    from .check_docs_bilingual import CATALOG_ROW, check_skill_indexes
else:
    from check_docs_bilingual import CATALOG_ROW, check_skill_indexes


START = "<!-- BEGIN generated skill catalog -->"
END = "<!-- END generated skill catalog -->"
LAYERS = ("Core QA Skills", "Engineering QA Skills", "Production Quality Skills", "AI Native QA Skills")


def render(index: str, lang: str) -> tuple[str, list[list[str]]]:
    """沿用索引分组与主题，返回可比对的分组成员及其顺序。"""
    groups = []
    topic = ""
    for line in index.splitlines():
        if line.startswith(("## ", "### ", "#### ")):
            heading = line.lstrip("# ")
            if line.startswith("## ") and heading.startswith(("四层能力体系", "Four Capability Stages")):
                continue
            if line.startswith("## ") or line.startswith("### ") and heading.startswith(LAYERS):
                groups.append((heading, []))
                topic = ""
            else:
                topic = heading
        match = CATALOG_ROW.fullmatch(line)
        if match:
            name, section, purpose = match.groups()
            if not groups or not purpose.strip() or purpose.endswith("…"):
                raise ValueError(f"{lang}: invalid group or purpose for {name}")
            groups[-1][1].append((topic, name, section, purpose))
    if len(groups) != 6 or any(not rows for _, rows in groups):
        raise ValueError(f"{lang}: expected six populated catalog groups")
    if tuple(title.split(" — ")[0] for title, _ in groups[1:5]) != LAYERS:
        raise ValueError(f"{lang}: unexpected QA layer names or order")
    output = [START]
    members = []
    sections = ["testing-workflows"] + ["testing-types"] * len(LAYERS) + ["skill-engineering"]
    for (heading, rows), section in zip(groups, sections, strict=True):
        members.append([name for _, name, _, _ in rows])
        output.extend(["", "<details>", f"<summary><strong>{heading}</strong> ({len(rows)})</summary>"])
        previous = None
        for topic, name, category, purpose in rows:
            if category != section:
                raise ValueError(f"{lang}: misplaced {name} in {heading}")
            if topic != previous:
                if topic:
                    output.extend(["", f"**{topic}**"])
                label = "主要用途" if lang == "zh" else "Purpose"
                output.extend(["", f"| Skill | {label} |", "| --- | --- |"])
                previous = topic
            output.append(f"| [`{name}`](skills/{lang}/{category}/{name}/) <!-- data-skill:{name} --> | {purpose} |")
        output.extend(["", "</details>"])
    return "\n".join([*output, "", END]), members


def update(root: Path, check: bool) -> None:
    """先核对两种语言，再只更新发生变化的生成区。"""
    problems = check_skill_indexes(root)
    if problems:
        raise ValueError("\n".join(problems))
    pending = {}
    first = None
    for lang, suffix in (("zh", ""), ("en", "_EN")):
        index = root / f"docs/catalog/skills-index{suffix}.md"
        readme = root / f"README{suffix}.md"
        block, groups = render(index.read_text(encoding="utf-8"), lang)
        if first is not None and groups != first:
            raise ValueError("Bilingual catalog groups differ")
        first = groups
        text = readme.read_text(encoding="utf-8")
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
            raise ValueError(f"{readme.name}: invalid catalog markers")
        before, rest = text.split(START)
        after = rest.split(END)[1]
        if "data-skill:" in before + after:
            raise ValueError(f"{readme.name}: Skill marker outside generated catalog")
        if before + block + after != text:
            pending[readme] = before + block + after
    if check and pending:
        raise ValueError("Stale README catalog. Run python3 scripts/generate_readme_catalog.py")
    for path, content in pending.items():
        path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只校验，不写入")
    try:
        update(Path(__file__).resolve().parents[1], parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
