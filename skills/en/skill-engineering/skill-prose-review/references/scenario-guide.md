# skill-prose-review · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Tutorial and troubleshooting templates

Structure tutorials around audience, prerequisites, isolated setup, minimal input, actions, expected output, verification and cleanup. Add an advanced variation. For troubleshooting include symptom, affected versions, minimal reproduction, read-only diagnostics, cause-specific fixes, rollback, retest and escalation owner. Check placeholders, example links and log redaction.

## Tutorial review example

1. Record versions and minimal inputs in an empty directory and state connectivity requirements.
2. Provide a reproducible action, expected artifact and assertion, then demonstrate invalid input.
3. Describe restoration and limit cleanup to files created by the example.

## Troubleshooting record

| Category | Inspect first | Verify after correction |
| --- | --- | --- |
| Environment or configuration | Versions, effective settings, paths and read access | Rerun the minimal example |
| Execution or performance | First error, exit code, duration and volume | Compare at the same baseline load |
| Integration | Interface version, fields and redacted request ID | Read back a handoff result |

Escalate with reproduction steps, expected and actual outcomes, redacted logs and ruled-out causes.
