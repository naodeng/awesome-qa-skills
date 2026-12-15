# Portable records and handoff

Normalize tool returns and downstream events before checking trust.

Read fields from JSON, CSV, or a manual record. Map them as below and retain the original locator.

| Field | Source meaning |
| --- | --- |
| `source_ref` | tool, version and provenance location |
| `schema_ref` | schema version and validation result |
| `sink_ref` | downstream event location |
| `verdict` | TRUSTED, PARTIAL, UNTRUSTED or INCONCLUSIVE |

Use `UNKNOWN` for missing values and state the impact. Retain locators for conflicting sources and apply the existing verdict rules. Never invent a conclusion when evidence is insufficient.

This synthetic example illustrates the mapping order.

`{"source_ref":"tool:v2/return:8","schema_ref":"schema:v1/invalid","sink_ref":"trace:E4","verdict":"UNTRUSTED"}`

Ask the integration owner to reject the invalid return before E4. Close when a synthetic replay records rejection and no downstream propagation.

In the existing follow-up or notes field, record priority, owner (`UNASSIGNED` when unknown), next step, closure condition and evidence. Recommend changes without executing them.
