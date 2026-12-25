<div align="right"><a href="./SKILL_GOVERNANCE_ROADMAP.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Governance and Long-Term Roadmap

This is the context entry for future governance. `QA_SKILLS_EVOLUTION_ROADMAP.md` remains the historical record of completed earlier iterations; neither document replaces the other.

## Principles

Match before enhancement; merge before adding. Stable physical directories preserve compatibility, while virtual Domains, the Matrix, metadata, Workflows, and documentation provide governance and discovery.

## Delivery sequence

Phase 0 establishes inventory, 16 virtual Domains, matching, lifecycle, quality score, minimum Evals, and the Matrix. Phase 1 covers Shift-Left Quality; Phase 2 separates test methodology from framework/tool adapters; Phase 3 addresses reliability, security, QE productivity, AI Native Quality, and reviews existing Performance and AI capabilities.

## Project and documentation synchronization

`Awesome QA Skills — Governance & Roadmap` is the execution board. Every card includes objective, scope, non-goals, dependencies, deliverables, acceptance criteria, and related documents. Board status is not release approval or risk acceptance.

For every lifecycle change, check the Matrix, bilingual entry READMEs, Catalog/Graph, Workflows, Evals, `agents/openai.yaml`, and installation/contribution documents. Mark non-applicable work explicitly as `N/A`.

## Current decisions and backlog

[v2.3](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.3) is the published baseline. [PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) merged into main. The files at `f18de24d` match develop `ec0ba6d8`. The iterations below are proposals. The internal v3.9-RC governance work retains its [detailed tasks](V39_RC_FOLLOWUP_PLAN_EN.md) and IDs.

- **Verified** · [Audit](../reviews/2026-12-19-v22-audit-remediation_EN.md) QA-01/02/08/09. The [PR checks](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353) cover installer safety, empty matches and test collection. Both Windows runtimes passed nine tests each including real cross-drive replacement. The [develop push](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400) triggered CI. QA-06/07 global scope and release entry verified. With CLI 1.11.0 the isolated project list stayed empty, the global list showed only functional-testing and removal cleared it.
- **Verified within scope** · QA-03/04/05 [business batches](../reviews/2026-12-20-v22-business-eval-batches_EN.md) and [run index](../../evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json). All 108+20 selected cases recorded PASS with matching pre-migration source hashes and existing archives. Three failures remain among 64 attempts. Same-model judging and explicit routing only support selected cases. The Claude path remains blocked by the environment. No retry planned. After the scenario migration, prior runs for changed packages are historical. Current-version claims require new runs.
- **Retired** · CLI 1.7.0 as the current gate, a full W3 rerun and single-round stability estimates are out of scope. No new P0 identified. Reproducible package loss, source mutation or false acceptance blocks affected delivery until failing tests and bilingual regression checks are addressed.

| ID · priority · iteration | Need, source and value | State and dependency | Scope, acceptance and tests |
| --- | --- | --- | --- |
| R01 · P1 · A | M0-03 package traceability to prevent omissions | 28 limited decisions retained; ENHANCE now has effective-cost rules and offline cases, with original acceptance unverified | Map packages, prompts, cases and versions, explain gaps and recheck generated views |
| R02 · P1 · A | Reliable W3 judgments | Partial, needs frozen records and independent reviewer | Recalculate 57/61 and κ, reconcile disagreements, retain unknown independence without evidence |
| R05/E01 · P1 · A | Deduplicate W1 failures to limit reruns | All 211 gate mechanisms triaged: 195 required-token, 3 forbidden-token, 13 post-expect; first 6 content reviews done, independent semantics open | Reconcile by hash, language and cause, retain failures and justify sample selection and exclusions |
| H01 · P1 · A | QA-04 natural discovery to prevent misrouting | Implemented, insufficient verification, needs available host | Isolate each language, use paraphrases and near misses without IDs, log host version, selections and non-invocation, regress misroutes |
| EV-01 · P1 · A | [Replay](../../evidence/skill-quality/2026-12-22-ev01-final.json) rejects all 394 known historical echoes | Local checker remediation complete for the known echo set; model evaluation for the 394-case set NOT_RUN | Final 72 cases expanded to 78 bilingual cases across 21 package pairs for routing, handoff, stale evidence and governance. Controls cover valid results, per-field errors, echo and invented execution. No extrapolation to other cases or model behavior. |
| CA-01 · P1 · A | Existing capabilities mislabeled missing | Content and deterministic regression fixed; selected bilingual model routing cases PASS, natural discovery NOT_RUN | Package-local 83-intent map matches catalog; no false gaps for multimodal, trajectory, upgrade, cost or tool specialists. Missing/explicitly absent Host inventory gives UNKNOWN/UNAVAILABLE; H01 follows |
| EV-02 · P1 · A | Agent-judge calibration gap | [Plan ready](SKILL_EVALUATION_DESIGN_EN.md#ev-02-judge-calibration-plan--2026-12-23); labeling and execution NOT_RUN | Current 752 cases/five model identifiers, 42 previously omitted thresholds verified and made explicit. Prefer 6 Luna Max candidate; 18-call pilot then 180-call holdout per configuration/language scope; require independent labels and authorization instead of reusing W3 |
| CA-02 · P2 · B | Case authoring vs functional scenario boundary | Entry, prompt, default invocation and README aligned; selected bilingual model boundary cases PASS | functional-testing owns coverage/scenarios; test-case-writing owns detailed setup, data, actions and assertions. Preserve Trace and truthful handoff; verify positive/negative controls |
| CA-03 · P2 · C | Missing selection rules for two verification pairs and evidence families | Decision pending; depends on R01/D02; do not directly merge packages | Map inputs, one primary Skill and handoffs for success/completion, change verification/quality review and evidence provenance/integrity; test neighboring routes before usage-based merger decisions |
| EV-03 · P2 · B | Text grading does not prove artifact existence or usability | First source-candidate export has per-case content contracts and real local verification; model-generated outputs and full business acceptance NOT_RUN | High-risk generation samples check persisted structure and usability; text-only generation claims must fail. Report text/artifact checks separately |
| EV-04 · P2 · B | Contradictory functional-testing grading | Bounded contract and selected bilingual model cases PASS; free-form semantics UNASSESSED | Reject original contradiction; accept correct Markdown table and checked ID: DECISION; facts explanations. Do not ignore other prose or treat the case as a full-report semantic score |
| EV-05 · P2 · B | Benchmark switches lack current paired evidence | Open; depends on frozen samples and model authorization | Reconcile enabled settings with current with/without evidence; mark gaps NOT_RUN or change switches with reasons. Preserve old runs without claiming uplift |
| EV-06 · P2 · B | Model identity, judge thresholds and validator-version drift | Configuration provenance and pinned-version guard fixed; 42 thresholds explicit; real identity still requires per-run observation | Record requested/observed models, package hashes and runner versions; check required thresholds and missing-field rejection. Do not upgrade CI solely from the old recommendation |
| BI-01 · P2 · B | Semantic coverage for the original 42-pair/78-case assertion differences | First two Skill pairs and three paired cases reviewed for bounded facts; original 78 assertion differences still require item-level closure | Reconcile required semantics against original findings; reject missing behavior and accept equivalent complete answers. Record reasons rather than compare token counts mechanically |
| BI-02 · P2 · B | Original 15-package/64-example differences and dangling troubleshooting references | First bilingual real export example passed; historical 15-package/64-example inventory remains open | Reuse examples or retire references with reasons; verify leaf-relative links and needed examples instead of blindly copying 64 files |
| BI-03 · P3 · C | English quick-start loses operational detail | Pending review; depends on Chinese sources and practical scenarios | Retain tool choice, commands, prerequisites and success criteria per applicable package; verify key steps rather than apply one generic template |
| DT-03 · P2 · B | Older Python lacks a clear quality-gate diagnostic | Implementation and native 3.9 rejection regression complete; entry points require >=3.12 | State supported versions; older versions produce clear nonzero diagnostics and supported versions pass. Do not claim untested 3.9 compatibility |
| BI-04 · P2 · B | llm-multi-turn-evaluation timeout differs (ZH 600s, EN 900s) | Both languages aligned to 600 seconds; runtime budget adequacy unverified | Compare equivalent inputs, document a justified difference or align defaults and retest timeouts |
| BI/IS-05 · P2 · B | Portability of localized references | Machine paths removed from six reference stubs in favor of canonical names; independence and full gate passed | Map canonical sources, replace machine paths, check standalone copies and paired versions |
| E02/E03 · P1 · B | High-risk W1 behavior | Unstarted, needs E01 and authorization | Sample once by mechanism and language, log denominators, hashes, failures and missing reports, limit claims to sample |
| D01/E04/E05 · P1 · B | Correct failures and regress graders | Triggered by reproducible failures | Demonstrate failure then success on same input, reject wrong answers, accept equivalent answers, separate replay from model runs |
| E06/R03/R04 · P1 · B | M6 scoring and release review | Partial, needs R01/R02 and evaluation reconciliation | Use native SkillEvaluator static baselines without new nine-dimensional assignment; independently verify behavior evidence, CI, risks and release decisions |
| S01 · P2 · B | [Distribution fallback](../reviews/2026-12-19-skill-distribution-performance-review_EN.md) increases install time | Probe implemented, upstream fix unverified | Compare leaf and repository under matched source, version and network, keep traces, failures and duration, separate clone from install |
| D02 · P2 · C | Eight W2 MERGE decisions to prevent duplicates | Pending R01 | Record each target or deferral, test bilingual routing and standalone install for approved changes |
| X01 · P3 · C | External listings #62, #68, #72 to reduce overlap | Needs clarification, license and maintenance evidence | Apply [submission rules](../contributing/EXTERNAL_SKILL_SUBMISSION_EN.md) to provenance, license, overlap and links, explain decisions, defer dependencies |

**Exit criteria and dependencies** · Close post-v2.3 fixes with passing quality, CLI, security and Windows checks on the target commit, no unaddressed P0 and documented limits. A defines the next version. Require traceability, disagreements, risk samples and bilingual host results. Keep blocked items visible. B uses A’s samples and disagreements, closes failures and requires R04 before a release decision. C starts per dependency and closes each item with a decision and applicable regressions. Version and dates remain open.

E01/E02 carry forward the original priority samples for API tools, performance and advanced case writing/review. D01/E04 distinguish prompt defects from weak or overly strict graders. Keep regression assertions and record unrun model cases separately.

## Current phase closeout boundary

This phase finishes the current remediation and makes PR #74 reviewable. Freeze new scope after source-candidate export contracts, effective-test cost rules, bilingual status and necessary documentation cleanup. Further enhancements move to the iterations below. This boundary does not establish repository-wide quality, real host behavior or model effectiveness.

Required closeout conditions follow.

- Apply the parsed-text hash assertion correction to develop. The helper already documents its hash semantics; distinguish original-file and parsed-text hashes.
- Preserve JSON content contracts, duplicate-field controls, real local exports, denominator boundaries and all historical failures. Keep machine-readable quality evidence under evidence/skill-quality/.
- Merge the duplicate cleanup report and fix references. Retain audit ID crosswalks, business snapshots, frozen annotations and validation evidence.
- After applying the cleanup patch, run the full quality gate, CLI, bilingual and focused checks. Once the PR is updated, verify that commit's CI, existing comments and open risks. Earlier CI does not cover this patch. Models stay NOT_RUN without new model review.
- Mark this phase's static remediation complete only after those checks. Merge and release follow user authorization. The future backlog is not a requirement to complete in full for this phase.

## Subsequent iteration order

The table reuses the sources, value and IDs in the backlog above. Owners are roles, without claiming assigned individuals. Prefer 3–5 package pairs per iteration and preserve unresolved prerequisite status.

| Iteration / priority | IDs / source and value | Dependencies / owner | Scope | Acceptance and verification |
| --- | --- | --- | --- | --- |
| Next / P1 | EV-03, BI-01, BI-02, artifact and bilingual validity | Current contracts and original difference inventory; Skill maintainers | Extend from the current two pairs to 3–5 representative pairs; map and close individual historical assertion/example items | Correct content passes; missing files, wrong sources/states/denominators and duplicate fields fail. Independent copies, bilingual versions and gates pass. No unauthorized model run. |
| Following / P1 | R05/E01, D01/E04/E05, historical rejections | 211 gate triages and report hashes; eval maintainers | Review the remaining 205 detailed outputs by shared cause; add controls for reproducible current defects; distinguish old contracts, model errors and environment failures | Each group has original input/output, package hash, mechanism and review result. Missing tokens alone cannot promote a case to PASS; preserve unknowns and failures. |
| Following / P1/P2 | R01, CA-03, D02, capability boundaries | Current MATCH/ENHANCE/DEFER and original designs; governance maintainers | Accept the implemented cost enhancement; specify reopening conditions for 26 deferred items; decide eight MERGE items and neighboring responsibilities before directory changes | Each item has sources, primary Skill, differences, scope and acceptance. Missing originals keep historical acceptance open; merges require bilingual routing and independent-install regressions. |
| Independent preparation / P1 | EV-02, R02, trustworthy judging | Frozen pilot/holdout, rubric and independent annotators; eval coordinator | Approve rules, distribute separate unlabeled packets, annotate independently and adjudicate; no model calls yet | Traceable identities and chronology, justified gold/disagreements, no tuning on holdout. Model calibration requires separate authorization. |
| After authorization / P1 | H01, E02/E03, EV-01 and new workflows, real behavior | Frozen risks, available hosts and model authorization; testing maintainers | Bilingual natural routing without explicit IDs, 20 risk samples and representative new workflows | Record host, actual model, input/package fingerprints, output directory, failures and artifacts. Conclusions cover only executed samples. |
| After evidence / P1–P3 | E06/R03/R04, EV-05, BI-04, S01, BI-03, X01 | Current execution and user-value evidence; governance/distribution maintainers | Formal scoring/release review, paired uplift, timeout budget, distribution performance; practical English guidance and external listings as needed | Missing evidence stays UNASSESSED/NOT_RUN. Static checks do not establish effectiveness, licensing or release approval. |

Each iteration's DoD requires scoped original IDs, necessary positive/negative controls, synchronized languages and versions, traceable results, explicit unexecuted checks and applicable quality gates. Dates and release versions remain unset until justified.

## Historical and quality evidence

- Keep the [original audit crosswalk](../reviews/2026-12-19-v22-audit-remediation_EN.md) and [business snapshots](../reviews/2026-12-20-v22-business-eval-batches_EN.md) for context and execution evidence.
- The [documentation cleanup ledger](DOCUMENTATION_POLICY_EN.md#cleanup-ledger) owns retirement rationale. This roadmap no longer accumulates stage logs.
- The [existing detailed protocol](V39_RC_FOLLOWUP_PLAN_EN.md) retains acceptance methods without becoming a parallel current-status list.
- Separate [committed multi-turn/artifact validation](../../evidence/skill-quality/multiturn-artifact-followup/validation.json), [this batch's records](../../evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json) and [closeout validation](../../evidence/skill-quality/artifact-cost-batch1/validation.json). A patch not yet applied cannot claim final gate success.

## Deferred scope and historical constraints

- Keep `xxx-plus` to mode migration, server-side semantic routing, automatic target execution, multi-agent orchestration and usage analytics for future scope review after H01 and real-project evidence. No architecture expansion in this phase.
- This cleanup does not change prior Project version resequencing or card decisions. [Phase 1](PHASE_1_REQUIREMENTS_QUALITY_EN.md), [Phase 3](PHASE_3_V3_V4_EN.md), [project-context review](PHASE_1_MATCH_REVIEW_EN.md) and Git retain historical implementations and limits. Done does not establish model or production acceptance.
