<div align="right"><a href="./SKILL_GOVERNANCE_ROADMAP.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Governance and Long-Term Roadmap

This page owns the active backlog and iterations. Run static checks across the catalog, inspect changed content and verify behavior on demand.

## Principles

Match first, enhance next and add a package only for a distinct need. Use the catalog and matrix for core QA, engineering, production and AI quality. Keep canonical names and installation boundaries stable.

## Current baseline

[v2.7](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.7) · 317 bilingual pairs. [PR #88](https://github.com/naodeng/awesome-qa-skills/pull/88) updated 26 pairs. RUN-01–07 reviewed 38 scripted pairs, including 14 shell entry points. Checked six runner pairs and standalone conversion in 20 pairs. Gatling used a stub. JMeter used one offline sample and Playwright ran without a browser. Load, browser E2E and model evaluations remain NOT_RUN.

- **Verified** · [Audit](../reviews/2026-12-19-v22-audit-remediation_EN.md) QA-01/02/08/09. The [PR checks](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353) cover installer safety, empty matches and test collection. Both Windows runtimes passed nine tests each including real cross-drive replacement. The [develop push](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400) triggered CI. QA-06/07 global scope and release entry verified. With CLI 1.11.0 the isolated project list stayed empty, the global list showed only functional-testing and removal cleared it.
- **Verified within scope** · QA-03/04/05 [business batches](../reviews/2026-12-20-v22-business-eval-batches_EN.md) and [run index](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json). All 108+20 selected cases recorded PASS with matching pre-migration source hashes and existing archives. Three failures remain among 64 attempts. Same-model judging and explicit routing only support selected cases. The Claude path remains blocked by the environment. No retry planned. After the scenario migration, prior runs for changed packages are historical. Current-version claims require new runs.
- **Retired** · CLI 1.7.0 as the current gate, a full W3 rerun and single-round stability estimates are out of scope. No new P0 identified. Reproducible package loss, source mutation or false acceptance blocks affected delivery until failing tests and bilingual regression checks are addressed.

## Current backlog

| Priority and stage | IDs and value | Scope, dependencies and acceptance |
| --- | --- | --- |
| P0 · On defect | Installation, data and grading safety | Block affected delivery on package loss, source overwrite or reproducible false acceptance. Preserve the failing input, verify the fix with it and reject invalid controls. |
| P1 · v2.8 | RUN-08 · Read-only installs | Start with Postman and Gatling. Copy each language into a read-only directory. Verify writable overrides and missing permissions with offline stubs. Require fresh output outside the package, unchanged sources and no success on write failure. Reuse JMeter and Playwright controls. |
| P1 · v2.8 | EV-03 · Converted files | Extend RUN-06 tests for `functional-testing` and `test-reporting`. Convert a small fixture with Unicode, commas and empty cells to JSON and CSV from another working directory. Parse values and row counts. Repeated runs must preserve existing outputs without `--overwrite` and always preserve the source. |
| P1 · v2.8 | BI-01/02/03 · Usable examples | Check the two groups below from isolated copies. Compare prerequisites, commands, outputs and failure behavior. Triage the historical 78 assertion differences across 42 pairs only where they affect those steps. Require a bilingual reproduction for each fix. |
| P2 · On demand | RUN-09 · Gatling | Requires a compatible Scala launcher and an authorized loopback mock. Verify one smoke run and a missing-report control. Record the exact launcher version and fresh HTML path. Keep NOT_RUN if unavailable, with no SLO claim. |
| P2 · On feedback | H01, CA-03, D02 · Routing | Start with a reproducible wrong route. Check one intended request and one neighboring counterexample per language, handoff and isolated installation. Revisit the eight merger candidates only on confirmed overlap. Natural routing requires host access and separate approval. |

Skill maintainers record original IDs, scope, bilingual versions and positive and negative cases per batch. Run static checks across the catalog and target behavior checks to actual changes. Mark unexecuted work NOT_RUN. Verify target CI, open risks and approval before release.

## Iterations and exit criteria

1. **v2.8 · Batch A**. Run RUN-08 and EV-03 first. Check examples in `api-testing`, `functional-testing`, `automation-testing`, `performance-testing`. Keep a failing fixture for every confirmed defect and rerun it in both languages after the fix.
2. **v2.8 · Batch B**. Reuse the first batch’s checks for `accessibility-testing`, `bug-reporting`, `mobile-testing`, `security-testing` and the English troubleshooting reference in `requirements-analysis`. Record equivalent instructions, optional differences or missing steps in the PR. Only fill gaps that prevent use.
3. **Release**. Follow the [documentation policy](DOCUMENTATION_POLICY_EN.md) and [release checks](SKILL_GOVERNANCE_V1_EN.md#release-checks). Require no open P0, disposition of both batches, synced versions, full static and offline checks, CLI installation and green CI. Defer untriggered P2 work. No full-catalog model run is required.

## Evidence and on-demand follow-up

- EV-01 [offline replay](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-22-ev01-final.json) rejected all 394 known echoes. CA-01/02 and EV-04 have selected-case coverage. EV-06 made 42 thresholds explicit. DT-03 requires Python 3.12 or later. BI/IS-05 removed machine-local references. BI-04 aligned both timeouts at 600 seconds. Revisit the runtime budget on timeout reports.
- R01 recorded 1 MATCH, 1 ENHANCE and 26 DEFER decisions. The [cost enhancement](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r01-enhancement.json) is implemented. Original acceptance remains unverified. R05/E01 classified [211 rejections](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json) by mechanism, with six reviewed in detail and 205 pending. Sample by cause and trigger D01/E04/E05 only on reproducible current defects. Preserve failures. Missing tokens alone do not prove false rejection.
- EV-02/R02, EV-05 and E06/R03/R04 defer large calibration runs, catalog-wide comparisons and behavioral scoring. W3 self-reported 57/61 agreement with unverified independence. The 20 frozen E02/E03 samples, new workflow model behavior and natural discovery remain NOT_RUN. Recheck S01 on install regressions. X01 requires license and maintenance evidence.
- [Local artifact and grading checks](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/validation.json) support only the tested scope. The [historical protocol](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/governance/V39_RC_FOLLOWUP_PLAN_EN.md) retains original IDs and acceptance methods.

## Deferred scope and historical constraints

- Keep `xxx-plus` to mode migration, server-side semantic routing, automatic target execution, multi-agent orchestration and usage analytics for future scope review after H01 and real-project evidence. No architecture expansion in this phase.
