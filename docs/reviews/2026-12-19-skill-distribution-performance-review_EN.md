<div align="right"><a href="./2026-12-19-skill-distribution-performance-review.md">🇨🇳 中文</a></div>

Archive note: phase 1 findings and status remain historical. See [installation troubleshooting and remote probe](../integrations/SKILLS_INSTALL_TROUBLESHOOTING_EN.md) for P1. Archived evidence contains measurement JSON, three leaf Git traces and update logs; machine paths/hostnames are redacted and hashes are in the evidence MANIFEST.json. Full local experiment artifacts are not added to the repository.

# Awesome QA Skills installation and distribution review

Status: phase 1 exploration; no remediation implemented. Date: 2026-12-19 UTC.

## 1. Root-cause analysis

The original report establishes a 300-second clone diagnostic, but lacks the original CLI version, network conditions and complete log. A unique retrospective cause is unproven. Current evidence isolates a Git transfer problem: local installs pass; two of three shallow clones were still receiving data at the 330-second harness deadline, ending around 8.51 MiB / 24 KiB/s and 3.11 MiB / 31 KiB/s; subsequent remote single-skill installs completed around 7–9 seconds. Payload and variable connectivity can interact. Provider throttling, ISP, proxy and specific routing causes remain unverified. The manual harness deadline does not reproduce the exact CLI timeout diagnostic.

**Confirmed separate defect:** 1.11.0 attempts partial cloning for a leaf URL, then recursively lists all ancestor pathspecs to inspect symlinks. Including skills enumerates the entire skills tree: 1,083,823 bytes exceed execFile's default 1,048,576-byte stdout buffer. The identical local call consistently produces ERR_CHILD_PROCESS_STDIO_MAXBUFFER; a larger experimental buffer reads the output, which contains no symlink entries. All three remote leaf traces show partial clone, ls-tree, then full shallow-clone fallback. Trial 1 hit the 90-second harness budget; trials 2/3 succeeded. This explains lost sparse benefits in the latest CLI, not the historical incident by itself.

**CI gaps:** the workflow points SKILLS_CLI_PACKAGE at the checkout, covering local discovery and an English single-skill smoke. Actions checkout success does not exercise skills add's remote clone path. Both downloaded npm packages declare Node >=22.20.0, while CI selects Node 20. This is a verified metadata mismatch, not an observed CI failure; Node 20 was not executed here.

## 2. Repository size

Reviewed main commit: 458a06feb2d14014eac477a10cc23a58c0f08f4a, also returned by the experiment's ls-remote HEAD. Existing untracked review materials were preserved. HEAD contains 49,616,346 logical bytes (47.318 MiB), across 18,375 file paths. du reports approximately .git 240 MiB and skills 44 MiB; filesystem blocks and local ignored files are not download sizes.

| Directory | Tracked MiB | Paths |
|---|---:|---:|
| docs | 18.307 | 796 |
| skills | 14.028 | 8304 |
| evidence | 9.042 | 1651 |
| installers | 3.214 | 7369 |
| scripts | 1.166 | 121 |
| resources | 0.561 | 76 |
| legacy-prompts | 0.497 | 31 |

Local Git packs occupy 231.54 MiB, with 1.57 MiB loose objects. All local refs reach 24,302 unique blobs totaling 336,347,865 logical bytes. These are local history measurements, not remote-history or shallow-transfer sizes. The largest historical blobs are approximately 2.55 MB quality reports.

EN contains 7,409,061 bytes and ZH 7,267,878 bytes, with 307 skills each. Skill evals account for 4,708,944 bytes, prompts 3,428,863 and scripts 1,649,506; these categories overlap the language totals. docs plus evidence total 28,677,536 bytes, 57.8% of HEAD. The 7,369 small installer files total 3,370,641 bytes and contribute tree/checkout overhead.

Largest current files include bilingual final quality reports (~2.55 MB each), governance registry (2.52 MB), and historical runtime evidence (1.76 MB). See size.json for the top 30. Identical-blob working-tree redundancy totals ~3.48 MB, mostly bundled skill scripts, eval templates and some evidence copies. Git already deduplicates identical objects. Independent skill installation requires some duplication. No file was determined safe to delete; trace producers, consumers and reproducibility before removing generated outputs or historical evidence.

## 3. Exploratory installation baseline

Environment: Darwin arm64, Apple Git 2.54.0, Node 26.15.1, npm 11.21.3 and Python 3.12. Official npm registry latest resolved to 1.11.0; pinned version is 1.7.0. Measured commands directly execute downloaded official npm CLI packages with runtime dependencies provisioned beforehand and lifecycle scripts disabled. Sandbox DNS initially failed; approved execution outside that sandbox connected successfully. This tool restriction does not establish a user-network fault.

Each trial uses a fresh destination and temporary HOME, disables telemetry and leaves real installations untouched. Timings exclude npx package bootstrap. OS page cache, GitHub/CDN cache and egress region are uncontrolled; absent proxy environment variables do not rule out a system proxy. Some network groups overlap, so these are exploratory samples rather than a strict A/B speedup or SLA baseline.

| CLI | Operation | Seconds (three trials) | Result |
|---|---|---|---|
| 1.7.0 | local list | 0.203, 0.138, 0.139 | 3/3 |
| 1.7.0 | local single | 0.16, 0.149, 0.152 | 3/3 |
| 1.7.0 | local all | 0.875, 0.877, 0.826 | 3/3 |
| 1.7.0 | local zh-single | 0.16, 0.152, 0.138 | 3/3 |
| 1.11.0 | local list | 0.111, 0.101, 0.107 | 3/3 |
| 1.11.0 | local single | 0.109, 0.112, 0.111 | 3/3 |
| 1.11.0 | local all | 0.67, 0.695, 0.672 | 3/3 |
| 1.11.0 | local zh-single | 0.169, 0.117, 0.119 | 3/3 |

| CLI / method | Operation | Seconds | Completed within harness budget |
|---|---|---|---|
| 1.11.0 | remote leaf | 90.088 (censored), 31.653, 10.896 | 2/3 |
| 1.7.0 | remote single | 8.915, 7.349, 7.313 | 3/3 |
| 1.11.0 | remote single | 7.465, 7.647, 7.858 | 3/3 |
| 1.7.0 | remote list | 90.016 (censored), 90.018 (censored), 5.963 | 1/3 |
| 1.7.0 | remote all | 8.743, 7.993, 8.021 | 3/3 |
| 1.11.0 | remote list | 5.727, 6.399, 6.145 | 3/3 |
| 1.11.0 | remote all | 8.201, 7.968, 7.698 | 3/3 |
| git | shallow clone | 330.007 (censored), 330.007 (censored), 4.943 | 1/3 |
| git | manual partial + sparse | 3.376, 3.442, 3.805 | 3/3 |

Single/all use --skill functional-testing / --skill '*' with -g -a codex -y. Chinese local tests explicitly source skills/zh. List measures startup, discovery and output; remote list includes clone. measurements.json (`clone-stages.json` section) isolates Git clone durations. Pure discovery timing was NOT_RUN. Small same-host control clones of octocat/Hello-World took 1.207, 1.688 and 1.343 seconds; this demonstrates an available GitHub Git path during the experiment, without identifying the transfer fault.

Both local versions installed 307 English skills; all 4,109 files were hashed against the source and matched. English functional-testing has 52 files, Chinese 68; each local trial matched. Successful remote single-skill installs also matched all 52 files. File integrity does not establish model/skill behavior.

Manual partial+sparse trials preserve the full leaf, including evals, with 1,257,880 on-disk pack bytes each. Pack size is not TLS/HTTP wire traffic. Wire-byte accounting, actual mainland-China runners and strictly serial isolated network baselines are NOT_RUN. A fresh destination is not an uncached internet. HARNESS_TIMEOUT marks censored observations, not a CLI 90-second diagnostic. No population reliability claim is derived from three trials.

| CLI | Update case | Exit / status | Seconds |
|---|---|---|---:|
| 1.7.0 | update | 0 | 1.366 |
| 1.11.0 | update | 0 | 1.409 |
| 1.11.0 | update-from-1.7 | 0 | 1.471 |

An exit-zero update needs semantic log inspection. See extra-*update* logs. Local source behavior differs: 1.7.0 creates no corresponding global source lock; 1.11.0 records a local source but update explicitly says it cannot be checked automatically. A no-change remote/old-lock check only validates that path, not actual content propagation, rollback, offline/tampered inputs or source migration.

Additional npm bootstrap experiment: three pairs per version use a fresh npm cache followed by reuse of that cache, installing the local single skill into new destinations. All passed. These include npm startup and local installation, and must not simply be added to remote direct-node timings as an observed cold remote installation. CDN/OS caches remain uncontrolled.

| CLI | npm cache | Seconds (three trials) | Result |
|---|---|---|---|
| 1.7.0 | cold | 3.326, 3.299, 3.248 | 3/3 |
| 1.7.0 | warm | 0.784, 0.778, 0.775 | 3/3 |
| 1.11.0 | cold | 2.503, 2.752, 2.595 | 3/3 |
| 1.11.0 | warm | 0.667, 0.728, 0.671 | 3/3 |

The successful independent shallow clone took 4.943 seconds with 11,278,895 on-disk .pack bytes; count-objects reports 11.34 MiB including pack indexes. Comparing on-disk payloads with sparse is useful, but is not wire-byte accounting.

Every successful remote full install matched 307 skills / 4,109 files. The first two pinned remote-list trials hit the 90-second harness deadline; the third passed. Both remote update logs confirm up to date, including the old 1.7.0 lock checked by 1.11.0. All three post-update copies retain matching hashes. This is a PASS for no-change checks; actual change propagation remains NOT_RUN.

## 4. Distribution options

| Option | Benefit and cost | Identity / update impact | Recommendation |
|---|---|---|---|
| Existing URL plus diagnostics/local fallback | Smallest change; timeout is only recovery | Remote identity retained; local updates differ | First priority |
| Upstream sparse ls-tree fix | Avoid a second clone for latest leaf sources | Existing owner/repo retained; test leaf lock paths | Investigate promptly |
| Trim current tree | Lower payload and checkout paths; requires usage evidence | Existing URL retained; preserve valid evidence | Evidence-led only |
| Per-skill/language release archive | Small downloads; needs manifest, checksums, full resources | Manual extraction is not CLI update/telemetry equivalence | Offline prototype first |
| Same-repository distribution branch | Smaller tree without new owner/repo | Ref/source/skillPath still need compatibility tests | Phase 2 candidate |
| Separate repository | Clean distribution boundary; synchronization/security cost | Owner/repo changes; identity/count inheritance unproven | Defer |
| Well-known HTTP | Avoid Git; needs index, digests and synchronization | Host identity; GitHub audits/counts not inherited automatically | Sandbox exploration only |

Temporary archives of complete tracked scopes at HEAD, without removing evals/resources or publishing anything:

| Temporary archive (complete tracked scope) | Bytes |
|---|---:|
| full-skills.tar.gz | 4384469 |
| en-skills.tar.gz | 2084403 |
| en-functional.tar.gz | 22059 |
| zh-functional.tar.gz | 41160 |

These show payload potential, not working CLI HTTP installs, updates or attribution. Preserve complete leaves first; prune development resources only after reference and execution validation.

## 5. Minimum necessary recommendation

Retain the repository and default distribution URL. Propose bilingual diagnostics distinguishing DNS, ls-remote, transfer and discovery, plus accurate local-update limitations; describe extra timeout as temporary recovery. Add a separate remote probe while keeping PR checks tied to the checkout. Prepare an upstream sparse-buffer reproduction; no issue is posted without authorization. A documented manual partial clone plus local install can be a fallback, with explicit source/update limitations.

Do not delete files, rewrite history, upgrade the pin, migrate repositories or create a distribution branch in phase 1. Release downloads should follow approval of a concrete phase 2 plan.

## 6. TDD and installation regression acceptance plan

1. First reproduce the sparse bug with tree output above 1 MiB. Cover both sides of the boundary, ancestor/target symlinks and command-failure fallback. Preserve symlink security checks; avoid an unbounded buffer workaround.
2. Establish manifest/hash failures for missing prompts, references, scripts, agents, evals and broken relative links. A complete leaf is the initial verifiable artifact.
3. Pin SHA, CLI 1.7.0/candidate and supported Node. Separate EN/ZH targets; cover discovery, both single-language installs, all 307 English skills, copy/symlink, project/global locks and old-lock upgrades.
4. Change disposable source content and test update propagation, idempotence, upstream deletion, offline failure and lock preservation. Test GitHub/branch/HTTP sources separately. Assert content and locks rather than exit code alone.
5. Measure npm bootstrap, clone, discovery, copy/link, audit and update separately on clean runners. Run at least three trials per cold/warm package-cache condition. Record network and traffic semantics. Mainland experience needs a real independent runner; synthetic throttling supplements it.
6. After implementation run repository quality and CLI compatibility gates. Skill package changes require bilingual patch versions/history and relevant skill-up evals. No repository/skill code changed here: quality gates and behavioral evals are SKIPPED, with no claim that CI ran.

## 7. skills.sh metrics and security-audit compatibility

Pinned 1.7.0 already supports /.well-known/agent-skills/index.json with legacy /.well-known/skills/index.json fallback, HTTP installation without Git, and digest-driven update paths. Well-known is not inherently missing update support.

Identity changes: GitHub uses owner/repo; well-known identifies the hostname without www., not its URL path. Language paths on one host do not permit same-name skills to coexist automatically. Locks record source URLs/paths and hashes/digests; branch/repository/host changes require real regression tests rather than editing locks to simulate a successful migration.

GitHub audit gating requires a resolvable owner/repo and public-repository determination. HTTP sources do not automatically inherit the GitHub audit display. Installation telemetry and audit are independent. Local sources typically skip installation telemetry, whereas well-known reports host sources and URL maps. Telemetry was disabled during these experiments, so these samples neither intentionally contribute install counts nor test server-side attribution.

Server-side installation-count aggregation, platform Skill IDs and historical audit mapping remain BLOCKED pending authoritative platform evidence. Record original owner/repo/canonical names, URLs, platform IDs and audit mappings, obtain platform guidance and validate a sandbox migration before publishing a changed source. Client source code does not prove server-side count preservation.

## 8. Phased remediation and acceptance status

| Phase | Deliverable / acceptance | Current status |
|---|---|---|
| P0 exploration | Size, source/version review, repeated install samples, sparse reproduction, CI gaps, options | Delivered with section 3 limitations |
| P1 minimum change, approval pending | Bilingual diagnostics, separate remote probe, supported Node, upstream reproduction | NOT_RUN; not implemented |
| P2 artifact sandbox, approval pending | Full-leaf archive/same-repo branch/well-known comparisons at one SHA; integrity/update/locks | NOT_RUN; not published |
| P3 release decision | Actual regional cold/warm tests, platform attribution/audit confirmation, rollback | BLOCKED on environment/platform evidence |

Controlled remote success in every trial and 30-second single / 120-second full installs remain proposed targets, not existing results or adopted gates. Establish a serial baseline before choosing thresholds. Start repository growth as monitoring, and distinguish transient remote failure from deterministic package defects. No commit or push; main and the existing workspace remain unchanged.

## Sources / 一手来源

- [Pinned 1.7.0 clone and timeout implementation](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/git.ts).
- [1.11.0-era sparse implementation, immutable source snapshot](https://github.com/vercel-labs/skills/blob/97dc068369c333513f644050f39315cb745d73d4/src/sources/git.ts). Npm tarballs inspected locally are the authority for measured CLI runs.
- [Pinned discovery](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/skills.ts), [add / telemetry / audit integration](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/add.ts).
- [Pinned well-known provider](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/providers/wellknown.ts), [update implementation](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/update.ts).
- [Node child_process documentation](https://nodejs.org/api/child_process.html#child_processexecfilefile-args-options-callback): execFile defaults maxBuffer to 1 MiB.
- [Owning CI workflow at reviewed commit](https://github.com/naodeng/awesome-qa-skills/blob/458a06feb2d14014eac477a10cc23a58c0f08f4a/.github/workflows/project-quality.yml), [compatibility gate](https://github.com/naodeng/awesome-qa-skills/blob/458a06feb2d14014eac477a10cc23a58c0f08f4a/scripts/check_skills_cli_compatibility.sh).

Selected tables, Git traces, update logs and the buffer reproduction are in [evidence](https://github.com/naodeng/awesome-qa-skills/tree/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-baseline/). JSON stores per-trial observations; no benchmark failures are silently discarded. Setup failures before runtime dependencies were provisioned are retained in the `local-setup-failed.json` section of measurements.json and excluded from installation success denominators.

Evidence consolidation: supplemental measurements are now losslessly grouped in `measurements.json` under their original filenames. `size.json` retains directory totals, top 30 files and duplicate counts/examples instead of expanded duplicate-path lists. Raw slow-clone logs, all three leaf traces, update logs, defect reproduction and final P1 summaries remain. Historical conclusions and failures are unchanged.
