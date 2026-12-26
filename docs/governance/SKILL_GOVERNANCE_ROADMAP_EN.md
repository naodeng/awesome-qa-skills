<div align="right"><a href="./SKILL_GOVERNANCE_ROADMAP.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Governance and Long-Term Roadmap

This is the context entry for future governance. `QA_SKILLS_EVOLUTION_ROADMAP.md` remains the historical record of completed earlier iterations; neither document replaces the other.

## Principles

Match before enhancement; merge before adding. Stable physical directories preserve compatibility, while virtual Domains, the Matrix, metadata, Workflows, and documentation provide governance and discovery.

## Current baseline

[PR #74](https://github.com/naodeng/awesome-qa-skills/pull/74) merged into main. [Quality checks](https://github.com/naodeng/awesome-qa-skills/actions/runs/51761407496) covered the CLI, installer protection and both native Windows shells. Track releases separately in [Releases](https://github.com/naodeng/awesome-qa-skills/releases). GitHub Project tracks execution. Card completion does not establish business acceptance.

- **Verified** · [Audit](../reviews/2026-12-19-v22-audit-remediation_EN.md) QA-01/02/08/09. The [PR checks](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353) cover installer safety, empty matches and test collection. Both Windows runtimes passed nine tests each including real cross-drive replacement. The [develop push](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400) triggered CI. QA-06/07 global scope and release entry verified. With CLI 1.11.0 the isolated project list stayed empty, the global list showed only functional-testing and removal cleared it.
- **Verified within scope** · QA-03/04/05 [business batches](../reviews/2026-12-20-v22-business-eval-batches_EN.md) and [run index](../../evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json). All 108+20 selected cases recorded PASS with matching pre-migration source hashes and existing archives. Three failures remain among 64 attempts. Same-model judging and explicit routing only support selected cases. The Claude path remains blocked by the environment. No retry planned. After the scenario migration, prior runs for changed packages are historical. Current-version claims require new runs.
- **Retired** · CLI 1.7.0 as the current gate, a full W3 rerun and single-round stability estimates are out of scope. No new P0 identified. Reproducible package loss, source mutation or false acceptance blocks affected delivery until failing tests and bilingual regression checks are addressed.

## Current backlog

| Priority and stage | IDs and value | Scope, dependencies and acceptance |
| --- | --- | --- |
| P0 · On defect | Installation, data and grading safety | Block affected delivery on package loss, source overwrite or reproducible false acceptance. Preserve the failing input, verify the fix with it and reject invalid controls. |
| P1 · Maintenance | Documentation and engineering standards | Maintainers keep active rules in the [documentation policy](DOCUMENTATION_POLICY_EN.md) and scripts. Pass bilingual navigation, link, standalone install, configuration and quality checks. Update the Matrix, catalogs, install entry points and contribution guidance as affected. |
| P1 · Integrity | BI-01/02/03, EV-03 | Prioritize actual behavior gaps among 78 assertion differences across 42 pairs and 64 example differences across 15 packages. Two pairs and three paired cases reviewed. Check 3–5 pairs per batch for usable standalone examples and equivalent essential steps and results. Inspect real files for generation cases and reject missing files, wrong sources and duplicate keys. |
| P2 · Usability | H01, CA-03, D02 | Use misrouting reports to clarify ownership, primary Skill and handoffs. Decide eight proposed merges as needed. Changes require bilingual positive and neighboring negative controls plus standalone installation. Natural routing needs a host and separate authorization. |

Skill maintainers record original IDs, scope, bilingual versions and positive and negative cases per batch. Run static checks across the catalog and target behavior checks to actual changes. Mark unexecuted work NOT_RUN. Verify target CI, open risks and approval before release.

## Evidence and on-demand follow-up

- EV-01 [offline replay](../../evidence/skill-quality/2026-12-22-ev01-final.json) rejected all 394 known echoes. CA-01/02 and EV-04 have selected-case coverage. EV-06 made 42 thresholds explicit. DT-03 requires Python 3.12 or later. BI/IS-05 removed machine-local references. BI-04 aligned both timeouts at 600 seconds. Revisit the runtime budget on timeout reports.
- R01 recorded 1 MATCH, 1 ENHANCE and 26 DEFER decisions. The [cost enhancement](../../evidence/skill-quality/artifact-cost-batch1/r01-enhancement.json) is implemented. Original acceptance remains unverified. R05/E01 classified [211 rejections](../../evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json) by mechanism, with six reviewed in detail and 205 pending. Sample by cause and trigger D01/E04/E05 only on reproducible current defects. Preserve failures. Missing tokens alone do not prove false rejection.
- EV-02/R02, EV-05 and E06/R03/R04 defer large calibration runs, catalog-wide comparisons and behavioral scoring. W3 self-reported 57/61 agreement with unverified independence. The 20 frozen E02/E03 samples, new workflow model behavior and natural discovery remain NOT_RUN. Recheck S01 on install regressions. X01 requires license and maintenance evidence.
- [Local artifact and grading checks](../../evidence/skill-quality/artifact-cost-batch1/validation.json) support only the tested scope. The [historical protocol](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/governance/V39_RC_FOLLOWUP_PLAN_EN.md) retains original IDs and acceptance methods.

## Deferred scope and historical constraints

- Keep `xxx-plus` to mode migration, server-side semantic routing, automatic target execution, multi-agent orchestration and usage analytics for future scope review after H01 and real-project evidence. No architecture expansion in this phase.
- This cleanup does not change prior Project version resequencing or card decisions. [Phase 1](PHASE_1_REQUIREMENTS_QUALITY_EN.md), [Phase 3](PHASE_3_V3_V4_EN.md), [project-context review](PHASE_1_MATCH_REVIEW_EN.md) and Git retain historical implementations and limits. Done does not establish model or production acceptance.
