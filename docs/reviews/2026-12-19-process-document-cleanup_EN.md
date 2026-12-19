<div align="right"><a href="./2026-12-19-process-document-cleanup.md">中文</a></div>

# Repository process-document cleanup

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
