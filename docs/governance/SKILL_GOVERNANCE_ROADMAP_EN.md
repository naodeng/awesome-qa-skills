<div align="right"><a href="./SKILL_GOVERNANCE_ROADMAP.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Governance and Long-Term Roadmap

This page owns the active backlog and iterations. Run static checks across the catalog, inspect changed content and verify behavior on demand.

## Principles

Match first, enhance next and add a package only for a distinct need. Use the catalog and matrix for core QA, engineering, production and AI quality. Keep canonical names and installation boundaries stable.

## Current baseline

The released baseline is [v2.6](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.6) with 317 bilingual Skill pairs. [PR #87](https://github.com/naodeng/awesome-qa-skills/pull/87) is merged. QA-01–05 and DOC-01–03 delivered API CI fixes, isolated installation checks and bilingual README catalogs.

- **Verified** · [Audit](../reviews/2026-12-19-v22-audit-remediation_EN.md) QA-01/02/08/09. The [PR checks](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353) cover installer safety, empty matches and test collection. Both Windows runtimes passed nine tests each including real cross-drive replacement. The [develop push](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400) triggered CI. QA-06/07 global scope and release entry verified. With CLI 1.11.0 the isolated project list stayed empty, the global list showed only functional-testing and removal cleared it.
- **Verified within scope** · QA-03/04/05 [business batches](../reviews/2026-12-20-v22-business-eval-batches_EN.md) and [run index](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json). All 108+20 selected cases recorded PASS with matching pre-migration source hashes and existing archives. Three failures remain among 64 attempts. Same-model judging and explicit routing only support selected cases. The Claude path remains blocked by the environment. No retry planned. After the scenario migration, prior runs for changed packages are historical. Current-version claims require new runs.
- **Retired** · CLI 1.7.0 as the current gate, a full W3 rerun and single-round stability estimates are out of scope. No new P0 identified. Reproducible package loss, source mutation or false acceptance blocks affected delivery until failing tests and bilingual regression checks are addressed.

## Current backlog

| Priority and stage | IDs and value | Scope, dependencies and acceptance |
| --- | --- | --- |
| P0 · On defect | Installation, data and grading safety | Block affected delivery on package loss, source overwrite or reproducible false acceptance. Preserve the failing input, verify the fix with it and reject invalid controls. |
| P1 · v2.7 | RUN-01/02/03 · Local smoke passed | JMeter 5.6.3 single sample, Newman 6.2.1 loopback and Playwright 1.58.2 browser-free test in both languages. Retain negative report cases. No load, browser E2E or model claims. |
| P1 · v2.7 | RUN-04 · Script review complete | Reviewed 38 scripted pairs, including 14 with shell entry points. Findings are covered by RUN-05/06/07. |
| P1 · v2.7 | RUN-05/06/07 · Offline checks passed | Supertest and pytest preflight dependencies. Verified external template conversion in 20 pairs, source protection and read-only JMeter/Playwright report paths. Gatling report checks used a stub. Live Scala launcher integration is NOT_RUN. |
| P1 · Maintenance | Documentation and engineering standards | Maintainers keep active rules in the [documentation policy](DOCUMENTATION_POLICY_EN.md) and scripts. Pass bilingual navigation, link, standalone install, configuration and quality checks. Update the Matrix, catalogs, install entry points and contribution guidance as affected. |
| P1 · Integrity | BI-01/02/03, EV-03 | Screened example paths in 15 pairs and references in 22 pairs. Removed empty entries, duplicate references and legacy redirects. Path differences remain in 8 pairs of optional examples and 1 pair of references (the English troubleshooting guide for `requirements-analysis`). Review the original 78 assertion differences across 42 pairs for user impact, allowing language variation. Add bilingual positive and negative cases for differences that affect use. Verify actual outputs, provenance and failure paths for generators. Path parity alone cannot establish semantic equivalence. |
| P2 · Usability | H01, CA-03, D02 | Use misrouting reports to clarify ownership, primary Skill and handoffs. Decide eight proposed merges as needed. Changes require bilingual positive and neighboring negative controls plus standalone installation. Natural routing needs a host and separate authorization. |

Skill maintainers record original IDs, scope, bilingual versions and positive and negative cases per batch. Run static checks across the catalog and target behavior checks to actual changes. Mark unexecuted work NOT_RUN. Verify target CI, open risks and approval before release.

## Iterations and exit criteria

1. **Governance P1**. Verify documentation, static gates, installation and CI for the target commit against the [release checks](SKILL_GOVERNANCE_V1_EN.md#release-checks). Confirm merge and release separately.
2. **Integrity P1**. Compare catalogs, links, examples and versions with installed packages in both languages. Reproduce defects with failing cases and retest standalone copies. Skip retrospective runs.
3. **Usability P2**. Use real feedback to select common workflows, ambiguous routes or generated artifacts. Close when entry points, handoffs and outputs can be checked. Full-catalog model scoring is outside release criteria.

## Evidence and on-demand follow-up

- EV-01 [offline replay](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-22-ev01-final.json) rejected all 394 known echoes. CA-01/02 and EV-04 have selected-case coverage. EV-06 made 42 thresholds explicit. DT-03 requires Python 3.12 or later. BI/IS-05 removed machine-local references. BI-04 aligned both timeouts at 600 seconds. Revisit the runtime budget on timeout reports.
- R01 recorded 1 MATCH, 1 ENHANCE and 26 DEFER decisions. The [cost enhancement](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r01-enhancement.json) is implemented. Original acceptance remains unverified. R05/E01 classified [211 rejections](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json) by mechanism, with six reviewed in detail and 205 pending. Sample by cause and trigger D01/E04/E05 only on reproducible current defects. Preserve failures. Missing tokens alone do not prove false rejection.
- EV-02/R02, EV-05 and E06/R03/R04 defer large calibration runs, catalog-wide comparisons and behavioral scoring. W3 self-reported 57/61 agreement with unverified independence. The 20 frozen E02/E03 samples, new workflow model behavior and natural discovery remain NOT_RUN. Recheck S01 on install regressions. X01 requires license and maintenance evidence.
- [Local artifact and grading checks](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/validation.json) support only the tested scope. The [historical protocol](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/governance/V39_RC_FOLLOWUP_PLAN_EN.md) retains original IDs and acceptance methods.

## Deferred scope and historical constraints

- Keep `xxx-plus` to mode migration, server-side semantic routing, automatic target execution, multi-agent orchestration and usage analytics for future scope review after H01 and real-project evidence. No architecture expansion in this phase.
