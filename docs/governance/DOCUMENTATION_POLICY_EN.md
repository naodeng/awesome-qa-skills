<div align="right"><a href="./DOCUMENTATION_POLICY.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Bilingual Documentation Maintenance Policy

## Default Language

Chinese is the project's default language. The root `README.md` is the default GitHub entry; English readers switch to `README_EN.md` from the link at the top.

## Documents That Require Bilingual Mirrors

- Root README files, contribution guides, FAQs, and complete Skill indexes under `docs/catalog/`
- The active capability-evolution roadmap and documentation policy under `docs/governance/`
- Current designs, implementation plans, and audit reports
- Directory, authoring, style, and external-snapshot governance under `skills/`
- Language entry README files under `skills/zh` and `skills/en`
- Internal Skill `SKILL.md`, primary prompts, README files, quick starts, tutorials, output formats, and workflow references

Project-level documents use `NAME.md` for Chinese and `NAME_EN.md` for English, with two-way switching at the top.

Internal Skill documents do not use `_EN` names or per-file language switches. They are mirrored through identical relative paths under `skills/zh` and `skills/en`.

## Content Excluded from File-by-File Translation

- Archived records under `docs/archive/`
- Design and implementation records under `docs/superpowers/plans/` and `specs/` that are explicitly retained for historical traceability; plans still in progress or used for current decisions require bilingual mirrors
- Machine-readable schemas and synthetic data shared across languages
- Language-specific examples, references, output templates, and eval fixtures
- Relationship graphs, metadata reports, and evaluation outputs under `docs/generated/`
- Internal drafts, agent handoff context, and third-party license text under `docs/archive/internal/`

These files may remain single-language or keep their existing bilingual content, but they must not be the only official entry for current user documentation.

## Automated Validation

```bash
python3 scripts/check_docs_bilingual.py --repo-root .
bash scripts/check_skills_quality.sh
```

The checks cover project document mirrors, two-way switches, maintained Skill-document path parity, README classification completeness, and identical zh/en testing-type directory names.

See the [Bilingual Consistency Quality Contract](./BILINGUAL_CONSISTENCY_CONTRACT_EN.md) for current executable fields and acceptance requirements.

## Ownership and retirement

- README and [catalog](../catalog/skills-index_EN.md) guide discovery. Package files and Registry drive generated views. CI and scripts define executable gates. [GitHub Releases](https://github.com/naodeng/awesome-qa-skills/releases) is the repository changelog. Record package changes separately in [version history](SKILL_VERSION_HISTORY_EN.md).
- Maintain priorities and exit criteria in the [roadmap](SKILL_GOVERNANCE_ROADMAP_EN.md). Keep detailed tasks under their existing IDs. Add current pairs to PROJECT_PAIRS in scripts/check_docs_bilingual.py and update both navigation pages together.
- Date reviews as YYYY-MM-DD-topic.md with an English mirror. Close a snapshot in place with a successor link. Preserve evidence and open items. Check links, script consumers and replacements before deletion. Keep uncertain records pending.
