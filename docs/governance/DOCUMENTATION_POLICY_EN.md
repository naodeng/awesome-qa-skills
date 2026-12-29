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

- Machine-readable schemas and synthetic data shared across languages
- Language-specific examples, references, output templates, and eval fixtures
- Relationship graphs, metadata reports, and evaluation outputs under `docs/generated/`

These files may remain single-language or keep their existing bilingual content, but they must not be the only official entry for current user documentation.

## Automated Validation

```bash
python3 scripts/check_docs_bilingual.py --repo-root .
bash scripts/check_skills_quality.sh
```

The gate discovers bilingual Markdown under docs/ except generated/. It checks language pairs, actual switch links, local Markdown links, images and HTML anchor links. Use section links instead of references to local Markdown line numbers. `PROJECT_PAIRS` declares the existing `_ZH` template pairs.

The gate rejects files under `docs/archive/`, `frozen-packages` copies and `transcript.json`, `events.jsonl` or `console.log` under reviews and quality evidence, and `artifacts/` or `reproduction/` run directories in quality evidence. Keep temporary plans, drafts and raw output outside the repository or in CI artifacts.

The gate checks local Markdown sections and Registry document sources. See the [bilingual consistency contract](BILINGUAL_CONSISTENCY_CONTRACT_EN.md) for Skill, workflow and catalog checks.

Check both catalogs against package paths, order and counts. Derive README category counts from package directories. Link the FAQ to the index. Avoid machine-specific filenames and duplicate local references. Examples are optional unless the entry requires them.

## Ownership and retirement

- README and [catalog](../catalog/skills-index_EN.md) guide discovery. Package files and Registry drive generated views. CI and scripts define executable gates. [GitHub Releases](https://github.com/naodeng/awesome-qa-skills/releases) is the repository changelog. Record package changes separately in [version history](SKILL_VERSION_HISTORY_EN.md).
- The [roadmap](SKILL_GOVERNANCE_ROADMAP_EN.md) owns priorities and acceptance criteria. Register required entry points in `PROJECT_PAIRS` to catch simultaneous removal of both languages.
- Date reviews as YYYY-MM-DD-topic.md with an English mirror. Close a snapshot in place with a successor link. Preserve evidence and open items. Check links, script consumers and replacements before deletion. Keep uncertain records pending.

<a id="cleanup-ledger"></a>

## Cleanup traceability

Current status and future tasks live in the [governance roadmap](SKILL_GOVERNANCE_ROADMAP_EN.md). This ledger retains retirement rationale and evidence locations.

| Material | Retention and rationale |
| --- | --- |
| Nine untracked audit originals | Issues, matrices, logs and source hashes were merged into the [audit baseline](data/2026-12-18-audit-baseline.json); the existing audit crosswalk retains all 26 IDs. These originals were never committed, so Git cannot recover their full text. |
| legacy-prompts and resources | The [migration ledger](data/2026-12-22-content-migration.json) records 100 retired/merged files and seven retained script/test inputs. Originals are traceable at ec0ba6d8. |
| Superseded process plans | Seven plans and one handoff copy totaling 66,940 bytes were retired; four earlier plans covered tool-specific Skills, role/stage Skills and two old CLI plans. Historical versions remain in Git and do not establish current acceptance. |
| Distribution experiments | Fifteen measurement files were merged into [measurements.json](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-baseline/measurements.json); runs, failures, traces and integrity evidence remain. Cleanup does not establish clone performance gains. |
| Cleanup process report | Its unique rules and evidence index are merged into this policy, with current tasks in the roadmap. The duplicate report pair is retired; details remain in its [Git version](https://github.com/naodeng/awesome-qa-skills/blob/ca23ecbe/docs/reviews/2026-12-19-process-document-cleanup_EN.md). |
| Historical plans and evaluations | The [pre-cleanup snapshot](https://github.com/naodeng/awesome-qa-skills/tree/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs) retains superseded plans, batch reports and the unblinded W3 packet. Registry sources, score dimensions and calibration JSON remain available. Run `python3 scripts/v39_independent_judge_review.py score-submission` to recompute the original submission offline. Packet preparation retired with the snapshot. |
| Raw run directories | The [evidence index](../skill-quality-engineering/README_EN.md#evidence-and-scope) identifies the scope and location of October experiments. Retain necessary conclusions, hashes, failures and open issues. |

See the [pinned governance snapshot](https://github.com/naodeng/awesome-qa-skills/tree/29e76dae3549909298907a1a17a9a6eedfd77a1f/docs/governance) for version plans, phase acceptance, Project #4 and earlier release criteria. [Historical designs](https://github.com/naodeng/awesome-qa-skills/tree/29e76dae3549909298907a1a17a9a6eedfd77a1f/docs/superpowers) provide provenance. The Registry generates current mappings. Documentation checks reject retired directories and closeout views.
