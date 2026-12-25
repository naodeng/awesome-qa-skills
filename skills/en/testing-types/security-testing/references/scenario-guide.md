# security-testing · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Control verification

In an authorized isolated environment map roles, resources and permitted operations. Use synthetic samples to check denials, audit records and masking. Retain redacted evidence, risk owner and remediation retest conditions. Stop at the authorization boundary.

## Workflow record

1. Document authorizer, target assets, data classification and stop criteria.
2. Review role permissions, settings and dependencies to define expected controls.
3. Check controls and redacted audit events only within approved scope.
4. Record impact, evidence, owner, remediation deadline and recheck outcome.

Example entry · Read-only role / write should be denied / audit event pending / unassessed

## Review checklist

- Map assets, owners and excluded systems to data classes, identity boundaries and trust relationships.
- Track static code and dependency checks, configuration reviews, controls in test environments and review of existing logs separately. Record gaps for each.
- For sessions, check logout invalidation, expiry messaging and auditability. For personal data, check minimization, transport protection, storage permissions and deletion policy.
- Register affected versions, impact, existing controls, severity rationale, owner and retest window. Keep missing evidence unassessed and avoid unsupported compliance claims.
