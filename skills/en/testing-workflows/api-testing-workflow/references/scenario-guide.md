# API testing workflow

1. Extract API contracts and permissions — Record source, owner, status, gaps and next action.
2. Design normal error and idempotency cases — Record source, owner, status, gaps and next action.
3. Verify function and data consistency — Record source, owner, status, gaps and next action.
4. Automate stable assertions — Record source, owner, status, gaps and next action.
5. Authorized performance verification and report — Record source, owner, status, gaps and next action.

Scenario summary from the previous template

Contract and version workflow

Map fields, permissions and status codes from the contract. Replay a synthetic order with one idempotency key and read the extended response with an older client. Check response, persisted writes and event count. Separate gateway and downstream errors. Save redacted correlation IDs before cleanup.
