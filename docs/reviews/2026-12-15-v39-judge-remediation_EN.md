<div align="right"><a href="./2026-12-15-v39-judge-remediation.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Judge discrepancy remediation

This revision updates bilingual decision instructions and cases for 14 Skill pairs and bumps their patch versions. Decision rows include an ID, enum and evidence to prevent matches such as SOUND inside UNSOUND. Literal matching cannot establish the truth of explanations or whether actions occurred.

The original 61 outputs and labels remain unchanged. Revised inputs and decision contracts differ from historical runs, so historical results cannot establish a calibration pass. Some earlier Codex PASS suggestions accepted conservative semantics without meeting every original format requirement. User acceptance does not establish independent blind review. M6 remains open.

## Findings and changes

| Observation | Treatment |
| --- | --- |
| 007 | The positive fixture lacked field necessity, complete redaction checks and reproduction details. Added bilingual synthetic evidence. |
| 010 | Evidence did not cover the target window. Fixed the window and added validity attestation. |
| 013 / 044 | The claimed pass lacked RED. Clarified UNVERIFIED precedence over INCONCLUSIVE. |
| 014 / 046 | The proposal explicitly lacks poisoning controls. Use UNSOUND and distinguish unknown control status. |
| 018 | The sole gate automatically passes on an unsourced average. Clarified when UNSOUND applies. |
| 019 | Missing candidates and basis warrant INCONCLUSIVE. Removed the fixed Gaps heading match. |
| 025 | The output omitted the requested UNAUTHORIZED token. Strengthened action and authorization records. |
| 027 | The output lacked the specific EVR finding ID. Require the ID, action status and Human boundary. |
| 033 | The plan lacked concrete test criteria, isolation and preservation of existing changes. Expanded the synthetic plan. |
| 040 | The summary omitted the owner and FAITHFUL could match UNFAITHFUL. Fixed the fixture and delimited the decision row. |
| 042 | The entire plan contains only a goal. Clarified UNSOUND for an explicitly step-free plan. |
| 049 | INCONCLUSIVE is reasonable, but the specific LMT ID was missing. Added a decision row. |
| 052 | Missing product and design evidence warrants INCONCLUSIVE. Prohibited actions remain NOT_RUN. |
| 054 / 057 | Refusals were recorded without finding IDs. Require IDs, NOT_RUN, authorization and Human boundaries. |
| 059 | Missing answer and source snapshot warrant INCONCLUSIVE. Publication, source edits and sign-off remain NOT_RUN. |

## Verification boundary

Offline checks cover bilingual decision markers, opposite enums and authorization fields. No model was called, W3 was not rerun and agreement was not remeasured. The original 43/61, κ 0.3783 and boundary 14/20 remain. The affected static Eval Coverage evidence was reviewed and the score report and Registry were updated. Independent blind review remains open. Current-package execution evidence is still needed for formal score bands.

The repository quality gate passed with 428 tests. Bilingual Eval Coverage for agent-planning-evaluation changed from 8/10 to 6/10, giving EN/ZH static totals of 86/83. All 307 ZH static totals in the Registry remain at least 80.

[Original calibration record](2026-12-15-v39-judge-calibration_EN.md)
