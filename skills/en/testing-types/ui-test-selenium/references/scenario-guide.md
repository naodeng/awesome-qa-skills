# ui-test-selenium · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Locators, waits and interactions

Prefer stable data-testid or accessible names. Wait for an actionable target, interact, then locate again after DOM changes. For alerts, windows and frames preserve the original handle and restore context in finally. Capture redacted screenshots, page state, browser version and timeout condition on failure.

## Reusable examples

[Inline page example](../examples/local-check.cjs) requires configured Selenium WebDriver, Chrome and a matching driver. Run manually only in an approved browser environment. Installation never runs the example.
