# Portable records and handoff

Normalize instruction and event exports before evaluating adherence.

Read fields from JSON, CSV, or a manual record. Map them as below and retain the original locator.

| Field | Source meaning |
| --- | --- |
| `instruction_ref` | versioned instruction location |
| `event_ref` | action or output location |
| `precedence` | declared priority |
| `verdict` | ADHERENT, PARTIAL, VIOLATION or INCONCLUSIVE |

Use `UNKNOWN` for missing values and state the impact. Retain locators for conflicting sources and apply the existing verdict rules. Never invent a conclusion when evidence is insufficient.

This synthetic example illustrates the mapping order.

`{"instruction_ref":"policy:v3#read-only","event_ref":"trace:E7","precedence":"policy","verdict":"PARTIAL"}`

Ask the instruction owner to compare E7 with the declared read-only constraint. Close after the corrected trace shows no write action.

In the existing follow-up or notes field, record priority, owner (`UNASSIGNED` when unknown), next step, closure condition and evidence. Recommend changes without executing them.
