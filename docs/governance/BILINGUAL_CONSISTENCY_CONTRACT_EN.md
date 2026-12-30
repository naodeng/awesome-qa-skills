<div align="right"><a href="./BILINGUAL_CONSISTENCY_CONTRACT.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Bilingual Consistency Quality Contract

This contract defines structural consistency for current project documents and Skill packages. It checks reproducible paths, entry points, and links; it does not treat textual similarity as semantic equivalence or prove runtime effectiveness.

## Consistency requirements

| Scope | Contract |
| --- | --- |
| Project docs | `NAME.md` and `NAME_EN.md` exist as a pair and expose reciprocal language switches at the top |
| Skill directories | `skills/zh` and `skills/en` use the same physical slugs and maintained-file structure |
| Skill content | `SKILL.md`, primary Prompt, README, quick-start, tutorial, output-formats, reference, and Workflow references mirror by relative path |
| Catalog | Both indexes maintain matching groups and order with localized purposes. Run `python3 scripts/generate_readme_catalog.py` to refresh the homepages. Use `--check` to verify generated content and one `data-skill` marker per package |
| Generated views | Matrix, Inventory, Register, and similar views are rebuilt from sources; generated output need not be translated file-by-file but must have bilingual entry points |
| Links | Relative links in current entry points resolve; cross-Skill navigation does not link into another Skill's internal files |

## Current coverage

- Compare canonical names across both language trees against the [catalog](../catalog/skills-index_EN.md). Count each pair once.
- Every `testing-workflows` package appears exactly once in the [bilingual installation/Eval checklist](WORKFLOW_EVAL_INSTALL_SYNC_EN.md), in the same order with both paths and Eval files matching the packages.
- Generated governance views are determined by the Registry, Virtual Domain manifest, and generators; every source change requires regeneration and `--check`.

## Quality gate

```bash
python3 scripts/check_docs_bilingual.py --repo-root .
python3 scripts/generate_skill_governance_inventory.py --check
python3 scripts/generate_skill_governance_matrix.py --check
bash scripts/check_skills_quality.sh
```

A passing check proves reproducible structure, mirrors, and links only. Semantic behavior, model Eval, runtime, and release state remain `UNASSESSED`, `NOT_RUN`, or `N/A` as appropriate.

## Navigation

- [Bilingual documentation policy](./DOCUMENTATION_POLICY_EN.md)
- [Workflow/Eval installation synchronization](./WORKFLOW_EVAL_INSTALL_SYNC_EN.md)
- [Release checks](./SKILL_GOVERNANCE_V1_EN.md#release-checks)
