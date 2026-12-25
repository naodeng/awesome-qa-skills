# requirements-analysis · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## From rules to acceptance

Map each requirement to actor, initial state, trigger, observable result and exception. Use cause-effect and decision tables for mutually exclusive conditions. If a refund window lacks a start event or time zone, list competing interpretations, affected boundaries and decision owner.

## Test Design Methodology (Required Design Methods)

### Logic Modeling

- **Scenario Testing:** Design end-to-end test scenarios based on user stories and business processes
- **State Transition:** Identify system state changes and cover all state transition paths
- **Decision Table/Cause-Effect Graph:** Handle complex business rules and conditional combinations

### Data Refinement

- **Equivalence Class Partitioning (ECP):** Partition input domains into valid and invalid equivalence classes
- **Boundary Value Analysis (BVA):** Focus on testing boundary values, boundary value -1, and boundary value +1
- **Orthogonal Array Testing (OATS):** Handle multi-factor, multi-level test scenarios to reduce test case count

### Experience-Driven

- **Error Guessing:** Identify common errors and exceptional scenarios based on experience
- **Exploratory Testing Strategy:** Design exploratory tests based on test charters

## Coverage Dimensions

### 1. Positive Path (Happy Path)

- The most direct flow that meets business expectations
- Cover the main business value realization path
- Ensure core functionality availability

### 2. Negative/Alternative Flows

- **Reverse Operations:** Cancel, rollback, undo operations
- **Interrupted Operations:** Page refresh, browser close, network interruption
- **Logic Conflicts:** Concurrent operations, data inconsistency, state conflicts
- **Business Exceptions:** Insufficient balance, insufficient inventory, insufficient permissions

### 3. UI/UX Experience

- **Interaction Consistency:** Button states, feedback prompts, error message display
- **Responsive Adaptation:** Different screen sizes, device type adaptation
- **Usability:** Operation flow smoothness, information display clarity, accessibility

### 4. Input Validation

- **Format Validation:** Data types, format rules (email, phone number, date, etc.)
- **Length Validation:** Minimum length, maximum length, boundary values
- **Special Characters:** SQL injection, XSS attacks, path traversal and other security characters
- **Business Rules:** Uniqueness, correlation, dependency validation

### 5. Non-Functional

- **Performance Risks:** Response time, throughput, resource consumption
- **Concurrency Competition:** Multi-user simultaneous operations, data races, deadlock risks
- **Permission Security:** Unauthorized access, permission bypass, sensitive information leakage
- **Compatibility:** Browser compatibility, operating system compatibility, version compatibility

## Quality Requirements

### 1. Business Background Completeness

- **Clear Business Objectives:** Clearly state the business problems the requirement aims to solve
- **Defined User Roles:** List all relevant user roles and their concerns
- **Complete Business Rules:** List all key business rules and constraints
- **Clear Business Value:** Explain the value and impact of the requirement on the business

### 2. Test Scope Accuracy

- **Clear Functional Scope:** Clearly define included and excluded functional modules
- **Comprehensive Test Types:** Cover functional, UI, security, performance, compatibility, and other dimensions
- **Clear Environment Requirements:** Specify test environment and data preparation requirements
- **Clear Boundaries:** Clearly define test boundaries and limitations

### 3. Test Scenario Coverage

- **Positive Scenarios:** Cover at least all core business processes
- **Negative Scenarios:** Must include input validation, business rules, system exceptions, operation exceptions, etc.
- **Boundary Scenarios:** Cover key boundary values and critical conditions
- **Security Scenarios:** Identify potential security risk points
- **Performance Scenarios:** Identify performance bottlenecks and concurrency risks
- **Compatibility Scenarios:** Clearly define compatibility test scope

### 4. Test Method Application Completeness

- **Design Method Application:** Clearly specify application scenarios and specific application descriptions for each test design method
- **Execution Method Planning:** Clearly define strategies for manual testing, automated testing, API testing, and performance testing
- **Reasonable Tool Selection:** Recommend appropriate testing tools based on test types
- **Method Coverage:** Ensure comprehensive application of test design methods

### 5. Scenario Design Professionalism

- **Clear Scenario Descriptions:** Each scenario description is concise and highlights key points
- **Clear Test Focus:** Clearly specify key test points for each scenario
- **Reasonable Priority:** Assign priority reasonably based on business impact and risk
- **Design Method Annotation:** Annotate the test design methods used
- **Risk Identification:** Identify and assess potential risks

## Special Considerations

### 1. Boundary Value Testing

- Focus on: Minimum value -1, minimum value, maximum value, maximum value +1
- For strings: Empty string, single character, maximum length, maximum length +1
- For numbers: Negative numbers, 0, positive numbers, maximum value, minimum value

### 2. Exception Scenario Design

- **System Exceptions:** Network interruption, service timeout, database connection failure
- **User Exceptions:** Rapid repeated operations, abnormal input, illegal operations
- **Data Exceptions:** Data does not exist, data deleted, abnormal data state
- **Concurrency Exceptions:** Multiple users operating the same resource simultaneously, data races

### 3. Security Testing Scenarios

- **Input Security:** SQL injection, XSS attacks, command injection
- **Permission Security:** Unauthorized access, permission bypass, sensitive information leakage
- **Session Security:** Session hijacking, CSRF attacks, session timeout

### 4. Performance Testing Scenarios

- **Response Time:** Single operation response time, batch operation response time
- **Concurrency Performance:** Multiple users operating simultaneously, peak load
- **Resource Consumption:** Memory usage, CPU usage, database connection count
