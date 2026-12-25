# cross-system-e2e-testing · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Cross-system journey

Trace a synthetic order across creation, payment, inventory and notification. Record correlation ID, idempotency key, state, deadline and evidence per hop. Model delayed notification and check retries do not double charge. Verify compensation after timeout and reconcile ledger and stock independently of UI success. Clean up in reverse dependency order.

## Workflow record

1. Map journey boundaries and agree owners, states and deadlines per hop.
2. Prepare isolated tenants, disposable data and trace IDs.
3. Cover success, partial failure, retries, compensation and eventual consistency.
4. Reconcile the business ledger, clean up and record unreached steps.

Example entry · Order O1 / payment confirmed / stock reserved / notification timeout / check compensation
