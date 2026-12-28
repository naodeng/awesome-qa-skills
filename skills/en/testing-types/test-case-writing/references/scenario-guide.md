# test-case-writing · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## One decision per case

Specify identity, balance and order state as preconditions. Number steps and expected outcomes in pairs with observable fields and units. Split acceptance and rejection at the boundary. Include cleanup, requirement ID and failure evidence location.

## Reusable examples

Use the [synthetic record](../examples/testSuite.json) and [JSON Schema](../examples/testSuite.schema.json) for required structure. Check target fields, enums and permissions before importing and reading back one trial record.

The [single-record XML](../examples/testSuite.xml) and [XSD](../examples/testSuite.xsd) illustrate flat exchange. Use JSON for nested batches.

## Import mapping

[Sample configuration](../examples/output-config.yaml) · [Spreadsheet CSV](../examples/cases.csv) · [YAML](../examples/testSuite.yaml) · [Markdown](../output-templates/template-markdown.md)

| Target | Mapping and readback |
| --- | --- |
| Jira | Map title to Summary, urgency to Priority and tags to Labels. Use project-specific test fields for actions and outcomes. |
| TestRail | Group by Section, map actions and outcomes to Steps and Expected Result and retain external case IDs. |
| Azure DevOps | Set Work Item Type to Test Case. Verify Area Path, step order and requirement links. |

Import UTF-8 with text IDs. Quote newlines and commas and guard against user data being interpreted as formulas. Deduplicate by external ID and compare counts and first and last records after import.

## Test Case Design Principles

### 1. Executability Principle

- **Clear Steps:** Each test step should be specific and actionable, avoiding vague descriptions
- **Specific Data:** Test data should be explicit, including specific input values and expected outputs
- **Clear Environment:** Clearly define test environment requirements and prerequisites

### 2. Traceability Principle

- **Requirement Association:** Each test case should be traceable to specific requirements or user stories
- **Scenario Mapping:** Test cases should completely cover all paths of test scenarios
- **Risk Coverage:** Prioritize coverage of high-risk and core business functions

### 3. Maintainability Principle

- **Modular Design:** Break complex test flows into reusable test steps
- **Data Separation:** Separate test data from test logic for easier maintenance and updates
- **Version Management:** Test cases should support version control and change tracking

### 4. Completeness Principle

- **Positive Testing:** Cover normal business processes and expected user behaviors
- **Negative Testing:** Cover exceptional situations, error inputs, and boundary conditions
- **Integration Testing:** Consider system integration and data flow

## Test Case Categories

### 1. Functional Test Cases

- **Business Process Testing:** End-to-end business process validation
- **Feature Testing:** Detailed testing of individual functional modules
- **Interface Testing:** API interface input/output validation
- **Data Validation Testing:** CRUD operations validation

### 2. UI Test Cases

- **Page Element Testing:** Page layout, control states, interaction effects
- **Responsive Testing:** Adaptation to different screen sizes and devices
- **Browser Compatibility:** Compatibility validation across different browsers
- **User Experience Testing:** Usability and consistency of operation flows

### 3. Data Test Cases

- **Input Validation Testing:** Data format, length, type validation
- **Boundary Value Testing:** Maximum, minimum, boundary value testing
- **Special Character Testing:** SQL injection, XSS attacks, and other security testing
- **Data Integrity Testing:** Data consistency and integrity validation

### 4. Exception Test Cases

- **Error Handling Testing:** System exception handling validation
- **Network Exception Testing:** Network interruption, timeout scenarios
- **Concurrency Testing:** Multi-user simultaneous operation scenarios
- **Resource Limitation Testing:** Memory, storage resource limitation scenarios

## Quality Requirements

### 1. Completeness Requirements

- **Complete Steps:** Test steps should completely cover the entire process from start to finish
- **Complete Data:** Test data should include valid, invalid, boundary, and special cases
- **Complete Results:** Expected results should cover functional, data, interface, and message aspects

### 2. Accuracy Requirements

- **Accurate Steps:** Each test step should accurately describe specific operations
- **Accurate Data:** Test data should accurately reflect actual business scenarios
- **Accurate Results:** Expected results should accurately describe expected system behavior

### 3. Executability Requirements

- **Clear Operations:** Test steps should be clear and specific, executable by anyone
- **Specific Data:** Test data should be specific and explicit, avoiding vague descriptions
- **Verifiable Results:** Expected results should be verifiable through specific validation methods

### 4. Maintainability Requirements

- **Clear Structure:** Test case structure should be clear, easy to understand and maintain
- **Standard Numbering:** Test case numbering should follow unified naming conventions
- **Version Control:** Test cases should support version control and change tracking

## Special Considerations

### 1. Data-Driven Test Cases

- **Parameterized Design:** Parameterize test data to support batch testing with multiple data sets
- **Data File Management:** Test data should be managed independently for easy maintenance and updates
- **Data Relationships:** Consider relationships and dependencies between test data

### 2. Automated Test Cases

- **Automation-Friendly:** Test steps should be easy to implement in automation
- **Element Locators:** UI elements should have clear locating methods
- **Assertion Design:** Expected results should be easy to verify with automated assertions

### 3. Cross-Platform Test Cases

- **Platform Differences:** Consider differences and specificities of different platforms
- **Compatibility Validation:** Include cross-platform compatibility validation points
- **Environment Adaptation:** Test environment should support multi-platform testing

### 4. Security Test Cases

- **Sensitive Data:** Test cases involving sensitive data should be specially marked
- **Permission Validation:** Include detailed permission validation steps
- **Security Risks:** Assess security risks that test execution may bring
