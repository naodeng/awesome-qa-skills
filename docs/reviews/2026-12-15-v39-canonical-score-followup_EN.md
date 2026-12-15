<div align="right"><a href="./2026-12-15-v39-canonical-score-followup.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Canonical score follow-up

## Static reassessment

The lower EN/ZH total remains the canonical static score. All 307 now reach 80. No formal band is assigned without current-package execution evidence.

| Skill | EN before → after | ZH before → after | Canonical after |
| --- | ---: | ---: | ---: |
| `test-case-retrieval` | 79 → 86 | 80 → 80 | 80 |
| `skill-prose-trim` | 77 → 80 | 81 → 84 | 80 |
| `agent-instruction-adherence-evaluation` | 79 → 86 | 81 → 88 | 86 |
| `agent-excessive-agency-testing` | 76 → 81 | 81 → 86 | 81 |
| `agent-tool-output-trust-testing` | 79 → 86 | 81 → 88 | 86 |

## Evidence and limits

The retrieval, instruction, agency and tool-trust packages now map portable source records and specify follow-up ownership, verification and closure. The trimming package adds decisions for unique constraints, conflicting versions and protected files. Each pair adds a focused case and increments its package version.

Each final package passed one focused development case using skill-up with Codex. The request specified gpt-6-luna and max effort; the report exposes the model name and CLI version, while observed effort is unavailable. [Evidence records](2026-12-15-v39-canonical-focused-eval.json) contain package and report hashes. Raw runs are stored locally under the ignored workspace directory.

The EN instruction-adherence case initially failed twice on earlier package revisions because the finding ID was omitted. The final revision makes the ID explicit and passed. An initial sandbox attempt also produced an infrastructure ERROR. These results remain in the local run records.

These focused cases do not replace W1/W3 or establish stability. W3 was not rerun. All 307 records remain PARTIALLY_SCORED, with no formal bands. Human calibration meets thresholds on self-attestation at 57/61, κ 0.8691 and 20/20 boundary agreement. M6 remains open for current-package execution evidence.

[Full scoring report](2026-12-14-v39-quality-score-final_EN.md)
