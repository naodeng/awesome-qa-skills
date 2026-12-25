# End to end testing workflow

1. Bound cross-system journeys and dependencies — Record source, owner, status, gaps and next action.
2. Prepare accounts data and correlation IDs — Record source, owner, status, gaps and next action.
3. Verify each hop state and side effects — Record source, owner, status, gaps and next action.
4. Verify failures compensation and retries — Record source, owner, status, gaps and next action.
5. Clean data and hand off chain evidence — Record source, owner, status, gaps and next action.

Scenario summary from the previous template

Cross-system journey

Trace a synthetic order across creation, payment, inventory and notification. Record correlation ID, idempotency key, state, deadline and evidence per hop. Model delayed notification and check retries do not double charge. Verify compensation after timeout and reconcile ledger and stock independently of UI success. Clean up in reverse dependency order.
