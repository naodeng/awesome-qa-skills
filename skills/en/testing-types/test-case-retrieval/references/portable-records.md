# Portable records and handoff

Map a catalog export to candidate records. Preserve the source query and page boundaries.

Read fields from JSON, CSV, or a manual record. Map them as below and retain the original locator.

| Field | Source meaning |
| --- | --- |
| `case_id` | source ID |
| `location` | catalog path or record locator |
| `expected` | asserted behavior |
| `rank` | source rank if supplied |

Use `UNKNOWN` for missing values and state the impact. Retain locators for conflicting sources and apply the existing verdict rules. Never invent a conclusion when evidence is insufficient.

This synthetic example illustrates the mapping order.

`{"case_id":"TC-A1","location":"catalog/auth/TC-A1","expected":"lock after five failures","rank":2}`

Keep CANDIDATES_ONLY. Ask the test owner to verify the lockout threshold against the current requirement. Close when the linked assertion and requirement agree.

In the existing follow-up or notes field, record priority, owner (`UNASSIGNED` when unknown), next step, closure condition and evidence. Recommend changes without executing them.
