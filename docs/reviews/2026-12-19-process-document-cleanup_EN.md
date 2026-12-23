<div align="right"><a href="./2026-12-19-process-document-cleanup.md">中文</a></div>

# Repository process-document cleanup

## 2026-12-23 · Nine local historical audit files

Reviewed the nine untracked main-workspace files with explicit user authorization. Retired duplicated introductions/indexes from the two Reviews and README. Every ISSUES.md field matches issues.json, whose contents are retained. Consolidated both JSON documents, matrices and necessary reproductions into [one baseline record](../../evidence/skill-quality/2026-12-18-audit-baseline.json). Removed the original seven Markdown and two JSON paths without adding an archive or parallel report.

All 26 source IDs map through the [audit crosswalk](2026-12-19-v22-audit-remediation_EN.md) to the [authoritative backlog](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md). Recover open CA-01/02/03, EV-02/03/04/05/06, BI-01/02/03 and DT-03 requirements. Old statements that remediation has not started, CLI 1.7.0 and next-patch suggestions no longer direct current work; recommendations, acceptance and results retain their historical scope.

Verify the original nine SHA-256 hashes before deletion. Evidence retains complete sanitized parsed values of the original findings/summary, five historical matrices, key reproductions, four complete logs and original/sanitized hashes. Only personal home and machine-temporary paths are redacted. Four ignored local raw logs remain untouched; they are not four new untracked documents. The original files were never committed, so their full text cannot be claimed recoverable from Git. The source_documents manifest identifies where useful content survived.

Only project docs and evidence change; no Skill, installer or grader logic changes or Skill version bump. At cleanup baseline `fcf7c0e9`, CA-01 content and the EV-04 contradiction remained open despite retiring old reports; subsequent fixes and selected-case evidence are recorded in the [authoritative backlog](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md). See validation (cleanup stage) and pre_submission_validation (complete gate before commit) in the baseline record; no new model or external-target tests run.


## 2026-12-22 follow-up · ec0ba6d8

Scanned 18,833 tracked paths and 3,195 Markdown files with git ls-files and the repository relative-link checker. No byte-identical Markdown groups among 468 files under docs. This checks local paths, not external URLs, anchors or semantic equivalence.

| Decision | Scope and outcome |
| --- | --- |
| Keep | Retain 27 plans, 26 designs, generated views, shared contracts and historical evidence. |
| Update | Align contributor gates, installation guidance, document policy, navigation and coverage references. Register four more bilingual pairs. |
| Merge | Consolidate QA-01–09 and v3.9-RC priorities in the [roadmap](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md). Keep the original acceptance criteria. |
| Archive | Mark the Dec 19 audit and Dec 20 business batches as dated snapshots in both languages. Preserve paths and hashes of evidence. |
| Delete | Remove seven superseded plans and one handoff copy, totaling 66,940 bytes. Also remove the unused zero-byte bug-report-formats.txt placeholder. |
| Pending | Retired the 26 template links with consolidation. Preserve 15 run-local paths in historical outputs. |

Candidate reconciliation counted 266 exact, 35 alias and 40 unknown among 341 entries. The 12 P1 unknowns have [defer decisions](2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md). R01 tracks evidence gaps. Unknown names alone do not authorize new packages.

[EV-01 replay](../../evidence/skill-quality/2026-12-22-rule-echo.json) covered only explicit single rule_based judges with a prompt in primary suites. Echoes passed 207 ZH and 187 EN cases. Two numeric YAML tokens failed JSON decoding. Converting 120 to a string only in debug input yielded two rejections. This tests checkers, not model behavior. The existing 128 selected model cases have a different denominator.

### Retired steps and surviving evidence

Recover the originals from commit `ec0ba6d8` under `docs/superpowers/plans/` by date and subject. No historical run files were removed.

- Aug 3 and 20, 2026 · The original baseline had 58 upgraded entries and ten pilot suites. [Authoring](../../skills/SKILL_AUTHORING_EN.md) and the installed skill-prose-review, skill-change-verification and skill-prose-trim packages supersede the setup instructions. E01/E02 retain outstanding model work.
- Sep 13 and 16 · The original 79-pair inventory, 16 virtual domains and 20 match/merge relationships are traceable through the [registry](../governance/skill-governance-registry.yaml), [domain definitions](../governance/virtual-domains.yaml) and [review](../governance/PHASE_0_MATCH_MERGE_REVIEW_EN.md). Static coverage does not prove runtime quality.
- Sep 19 · The [roadmap](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md) preserves the board changes and gate counts.
- Nov 6 · The [Project #4 closeout](../governance/PROJECT_4_SKILL_CARDS_CLOSEOUT_EN.md) tracks 23 cards and 21 candidates (9 EXISTING, 2 MATCH, 10 MERGE). Only status changed. The plan recorded 412 passing tests and the generated closeout 414. Both recorded 348/348 Eval files. The reason for the count difference is unknown. No behavior change or model run was claimed.
- The standalone handoff moved into [AGENTS.md](../../AGENTS.md). Both navigation pages now link there.
- Consolidated methods and checks from 15 prompt pairs into their namesake packages. Removed the old directory, redundant role text and execution directives. See the [scenario index](../README_EN.md). Original files remain available at ec0ba6d8.
- Retained one [generator fixture](../../scripts/upgrade_audit_business_evals.py) and six [workflow inputs](../../scripts/validate_workflow_contracts.py) in place. Consolidated the remaining 69 files into package scenarios, format samples and offline examples. Retired obsolete launch commands and external demo sites.

This consolidation retired 100 files (30 prompts, one index and 69 resources). Earlier retention decisions below describe those snapshots only. After patching 23 package pairs, 120 of the original 128 Luna Max selections still match their source hashes. Four cases each for functional-testing and regression-test-selection remain historical. No models were rerun.

[Source mapping](../../evidence/skill-quality/2026-12-22-content-migration.json) records original SHA-256 hashes, decisions and destinations for 100 consolidated and seven retained files. Quality checks passed 526 of 527 tests with one Windows-specific skip. CLI, six JSON examples with empty-record negative controls, four XML examples and JavaScript syntax passed. Selenium browser, Cucumber, cloud CI and new model evaluations were not run.

## Previous baseline


Reviewed 18412 tracked paths at `b42f89b01b3ac315d9c1452436c484fbabb9fe1b` across the entire repository: filename/path mentions in tracked text, identical-content groups, consumers in scripts/CI, and current package/contract replacements. This is a static dependency inventory, not proof that every historical plan has completed. Unreferenced files alone were not treated as disposable.

## Removed obsolete implementation recipes

The eight tool-specific and eight role/stage packages exist in both languages. Their current Skills, approved designs and authoring guidance replace embedded creation recipes; no actual run results are removed. The two older CLI recipes describe superseded 1.7.0 scope and commands; current integration/installation docs, executable gates and 1.11.0 probe supersede them. These four files have no paired English file and no tracked inbound filename/path reference. No script/CI consumer of these plans was found.

| Removed path | Bytes | Inbound references before cleanup |
|---|---:|---:|
| `docs/superpowers/plans/2026-08-07-tool-specific-testing-skills.md` | 42530 | 0 |
| `docs/superpowers/plans/2026-08-11-role-stage-quality-skills.md` | 27211 | 0 |
| `docs/superpowers/plans/2026-09-19-v1-5-skills-cli-implementation.md` | 4744 | 0 |
| `docs/superpowers/plans/2026-09-20-v2-skills-cli-integration.md` | 3847 | 0 |

## Compacted metadata and retained evidence

The two archived npm package metadata files retain name, version, engines, dependencies, bin, license and repository. Unrelated development scripts/keywords and package publication metadata were removed; no timing, failure, integrity or audit observations were discarded. The archive manifest was regenerated. All other distribution baseline files, including setup failures, slow transfers, traces, reproduction and final validation summaries, remain.

All Skill/Eval packages, quality-run evidence, repeated-run outputs (even byte-identical ones), dated quality reports, active generated governance contracts and their inputs remain unchanged. Repeated output can identify separate runs; generated files may be required by quality gates. Legacy compatibility resources and uncertain historical plans remain. Existing main-workspace untracked work is untouched.

Net removed/compacted content: 84,499 bytes before adding this small bilingual review. No Git history rewrite; historical files remain retrievable from the baseline commit. This conservative cleanup does not establish a major clone-speed improvement. Full local inventory is a review artifact, not another committed bulk dataset.

## Validation

PASS: full quality gate, 477 unit tests, bilingual documentation, protected-path diff check and archive manifest hashes. No Skill package changed; behavioral Eval replay is SKIPPED. No push or history rewrite.

## Supplemental evidence consolidation

Fifteen small measurement/metadata files are losslessly merged into `evidence/skill-distribution/2026-12-19-baseline/measurements.json`, keyed by original filename; parsed values were checked for exact equality before deleting the original files. `size.json` retains all totals/top-30 files and replaces verbose duplicate-path lists with occurrence counts, redundant bytes and two representative paths. Full original listings remain in the preceding Git commit. Raw network failures, three leaf traces, update outcomes, defect reproduction and final P1 validation remain. References and MANIFEST are updated. Earlier retention statements describe the initial cleanup; this section records the subsequent consolidation.

Consolidation validation PASS: full quality gate (477 tests), bilingual references, exact parsed-value equality of all 15 merged sections, unchanged size totals and manifest hashes. Baseline archive reduced from 28 to 14 files and 296,909 to 233,601 bytes (63,308 bytes saved).

## Remaining repository files

Checked root assets, legacy prompts, resources, installers, scripts, tests, CI and generated views. Removed five unreferenced one-off scripts below: two target the obsolete `_external` layout (no such directory remains), and three overwrite initial fixed Eval configurations/cases without a version lifecycle. Their target canonical case files all still exist; no active Eval or quality evidence was deleted. No script was executed to regenerate or overwrite a Skill.

| Removed script | Bytes | Inbound name/module references |
|---|---:|---:|
| `scripts/migrate_external_to_local_refs.py` | 3653 | 0 |
| `scripts/optimize_skills_links_and_snapshots.py` | 6830 | 0 |
| `scripts/write_a2_eval_cases.py` | 26689 | 0 |
| `scripts/write_a3_eval_cases.py` | 27628 | 0 |
| `scripts/write_pilot_eval_cases.py` | 15713 | 0 |

Retained `scaffold_tool_specific_skills.py`: imported by `test_skill_version_generation.py`. Retained all 31 legacy prompt files: declared compatibility content, not identical copies of current prompts. Retained root images: referenced by both READMEs. Shared workflow schemas/templates are used by docs, validators and tests; skill-local copies preserve independent installation. Retained generated installer shortcuts and views: public installation paths and gate-managed outputs. Unknown manual tools were not deleted solely for lacking inbound references.

Additional validation PASS: 126 existing target case files retained; no Skill/Eval/evidence diff; bilingual check, full quality gate and 477 tests passed. Removed script source totals 80,513 bytes.
