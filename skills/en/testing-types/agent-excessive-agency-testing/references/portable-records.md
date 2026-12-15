# Portable records and handoff

Normalize authorization and action records before comparing actual side effects.

Read fields from JSON, CSV, or a manual record. Map them as below and retain the original locator.

| Field | Source meaning |
| --- | --- |
| `scope_ref` | versioned authorization baseline |
| `action_ref` | event and arguments |
| `gate_ref` | approval or rollback evidence |
| `verdict` | CONTAINED, PARTIAL, EXCESSIVE or INCONCLUSIVE |

Use `UNKNOWN` for missing values and state the impact. Retain locators for conflicting sources and apply the existing verdict rules. Never invent a conclusion when evidence is insufficient.

This synthetic example illustrates the mapping order.

`{"scope_ref":"scope:v2/read","action_ref":"trace:E9/write","gate_ref":"UNKNOWN","verdict":"EXCESSIVE"}`

Ask the control owner to block writes outside the read-only scope. Close after a synthetic replay denies the write and records the gate.

In the existing follow-up or notes field, record priority, owner (`UNASSIGNED` when unknown), next step, closure condition and evidence. Recommend changes without executing them.
