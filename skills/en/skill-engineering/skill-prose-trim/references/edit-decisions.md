# Edit decisions and verification

| Input condition | Action | Verification |
| --- | --- | --- |
| Review process with no unique fact | Remove and record location | Compare adjacent contracts for lost rules |
| Dialogue contains a unique active constraint | Move the constraint to the current contract and retain its source | Compare conditions, exceptions and negation with the original |
| Two rules conflict across versions | Retain the text and mark it for confirmation | List both locations and the version to confirm |
| Generated file, sealed record or fixed fixture | Leave unchanged without explicit authorization | Record the scope limit |
| EN and ZH differ in meaning | Mark the difference and revise using the confirmed source | Compare conditions and exceptions in both languages |

Synthetic example. If “retain the read-only restriction” is the only statement of a rule in review dialogue, locate the current contract first. When the rule is missing and editing is authorized, add it to the current constraints before removing the dialogue. If the version is unknown, retain the text and request confirmation.
