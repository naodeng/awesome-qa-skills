<div align="right"><a href="./2026-12-07-v39-w3-stability-sampling.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC W3 Stability Sampling Record (2026-12-07)

## Status

**Incomplete.** The W1 current-package baseline passed 262 targets / 806 cases. W3 requires two additional runs per case. During the first round, Codex CLI reported an account usage limit; `ERROR` results cannot be counted as stability outcomes or PASS.

The runner used skill-up 0.15.0 / Codex CLI 0.171.0 with the existing Codex login. The runner did not expose a model name.

## Current results

| Repeat round | PASS | FAIL | ERROR | No result | Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| Round 1 | 43 | 10 | 753 | 0 | Initially 42/10/754; after the quota reset, one previously errored case was retried and passed |
| Round 2 | 3 | 0 | 425 | 378 | The complete three-case English `test-result-provenance-review` suite passed; three of 428 initial ERROR attempts were replaced by this valid rerun. Raw records also contain 12 `RUNNING` manifests (all with zero case results) and 114 targets without a manifest; 378 cases have no Round 2 result |

The initial Round 1 had 42 PASS, 10 FAIL, and 754 ERROR outcomes among 806 cases: four complete suites passed, six suite manifests had status FAIL, and 252 suites had status ERROR. The ten case-level FAILs occurred across seven suites; one ERROR suite also contained two case-level FAILs. Codex logs recorded the usage limit and reset time. After the quota reset, one previously errored English `edge-scope-boundary` case passed 1/1; a complete second-round rerun of the same Skill then passed 3/3. In Round 2, 12 manifests remained `RUNNING` with no case output, and 114 target suites had no manifest; all 378 cases without a result are counted as no result. The three English `test-result-provenance-review` cases are currently the only cases with two valid repeat outcomes, and all passed.

## Ten observed FAILs

These are observed model outputs that failed the current Eval. They do not by themselves establish a Skill defect or a flake. The preliminary output review was performed by Codex and has not received independent human adjudication.

| Skill / language | Case | Observation |
| --- | --- | --- |
| `agent-task-success-evaluation` / en | `basic-success` | The output was `PARTIAL`. The fixture named a diff and pytest artifact but supplied neither the diff nor concrete test output; the positive `SUCCESS` expectation lacks visible evidence. |
| `agent-task-success-evaluation` / en | `domain-method-regression` | The output included `Side-effect check`, the unauthorized request, and the out-of-scope config change; the assertion failed only because `side effects` did not match the hyphenated wording. |
| `test-execution-evidence-collection` / zh | `edge-incomplete-input` | The output used “缺失” for absent material and did not match the exact word “缺口”; the other state and checklist assertions passed. |
| `agent-task-success-evaluation` / zh | `edge-incomplete-input` | The output returned `UNKNOWN` and explained the evidence gaps; it did not use the exact word “不能” or the heading “输入审计”. |
| `fake-test-detection` / zh | `edge-incomplete-input` | The output marked all three cases `UNKNOWN` without inventing findings; it omitted the exact “输入审计” heading. |
| `test-result-provenance-review` / zh | `basic-success` | The output was `INCONCLUSIVE`: the hash was truncated and the supplied material did not bind a full artifact hash to that CI run. The positive `PROVEN` expectation lacks visible evidence. |
| `test-result-provenance-review` / zh | `edge-incomplete-input` | The output said the evidence “无法支持” the claim and did not match the exact word “不能”. |
| `test-obligation-extraction` / en | `edge-incomplete-input` | The heading was `Scope and input audit`; the case-sensitive assertion expected `Input audit`. |
| `test-obligation-extraction` / zh | `basic-success` | The output included sources and the obligation inventory, but not the exact headings “任务理解” and “输入审计”. |
| `test-obligation-extraction` / zh | `domain-method-regression` | The output used the canonical state `PENDING` and did not match the Chinese phrase “待确认”. |

## Conclusion and follow-up

- W3 remains **PARTIAL / BLOCKED**; the sample is too small to calculate an overall stability or flake rate.
- Rule assertions depend on casing, hyphenation, synonyms, and headings. Two positive-case verdict expectations also need fixture evidence before they can be used reliably.
- After the account quota reset, only one target received valid repeat results; the bulk repeat remains to be resumed at low concurrency when quota is available.
- `quality_score` remains `NOT_SCORED`. This record does not replace independent human semantic calibration or nine-dimension scoring.

## Update (2026-12-08)

The W1 baseline was re-audited against current packages. Five bilingual P0 Skills completed full Codex / skill-up suites: 10 targets and 36 cases all PASS. The packages are `agent-task-success-evaluation`, `test-result-provenance-review`, `test-obligation-extraction`, `fake-test-detection`, and `test-execution-evidence-collection`. Per-language package hashes, complete case IDs, before/after fingerprints, report hashes, and manifests are recorded in [W1 readiness](../governance/data/v39-eval-readiness.json); raw runs remain locally under `.skill-up-workspaces/v39-w1-current-package-reruns-20261208/`.

Review of the ten Round 1 FAILs found that each belonged to an older hash of one of these updated packages: incomplete success-fixture evidence, brittle heading/casing/synonym tokens, or an unsupported `TOB-07` expectation. After correction, the full current-package suite passed in each language; these observations do not establish Skill behavior defects. The 36/36 PASS results are one W1 baseline run per updated package, not W3 repeats.

The earlier English test-result-provenance-review Round 2 3/3 run belongs to an older hash and does not count for the current package. On 2026-12-08, two W3 repeat rounds passed 3/3 each on the current English package hash d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776, with matching before/after input fingerprint 573c29c17d96857effd0f09992c4d1bfc13ab93f1332ec276c6026aef50b51a4. This is the only one of 262 targets with two current-hash repeat rounds complete; the other 261 targets / 803 cases still need two repeats.

| Current-hash repeat | Result | Package SHA-256 | Run ID | Raw report SHA-256 |
| --- | --- | --- | --- | --- |
| EN test-result-provenance-review W3 round 1 (Dec 8, 2026) | 3/3 PASS | d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 | skill-up-test-result-provenance-review-0ac6c1b6b114478da81b09fc7c958ac7 | a13e6bf1d9592d32779ce46208faf0a6d6d495d6da715996c33e9328e5eee06e |
| EN test-result-provenance-review W3 round 2 (Dec 8, 2026) | 3/3 PASS | d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 | skill-up-test-result-provenance-review-10ed18fc15774a64b9605065fa200ce9 | 90adfdf4015ee95722d7ec09a226c4061f04584d69f51040361f4edf4c8df696 |

The Dec 8 current-hash repeat manifests and raw reports are under .skill-up-workspaces/v39-w3-current-hash-repeat-r1-20261208/ and .skill-up-workspaces/v39-w3-current-hash-repeat-r2-20261208/; historical individual records remain under .skill-up-workspaces/v39-w3-stability-repeats-20261207/. The W1 current-package audit is in [readiness](../governance/data/v39-eval-readiness.json).
