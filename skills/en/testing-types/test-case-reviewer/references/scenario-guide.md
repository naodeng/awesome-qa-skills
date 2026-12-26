# test-case-reviewer · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Close the review loop

Trace a high-risk requirement back to setup, data, steps and observable results. Classify findings as blocking, major or advisory. Record issue, counterexample, correction, owner and recheck status. Separate missing scenarios from redundant coverage.

## Review Dimensions

### 1. Business Perspective

- **Business Logic Correctness:** Whether test cases comply with business rules and processes
- **Business Scenario Completeness:** Whether all key business scenarios are covered
- **Business Value Priority:** Whether test priority matches business value
- **Business Exception Handling:** Whether business exceptions and special cases are considered

### 2. Technical Perspective

- **Technical Implementation Feasibility:** Whether test steps are technically feasible
- **System Integration Points:** Whether system integration and dependencies are considered
- **Data Flow Verification:** Whether data flow between systems is complete
- **Technical Boundary Conditions:** Whether technical boundaries and limitations are covered

### 3. User Experience Perspective

- **User Operation Flow:** Whether test flow matches actual user operation habits
- **Interaction Experience Verification:** Whether user interaction friendliness is verified
- **Error Message Clarity:** Whether error messages are clear and understandable
- **Usability Considerations:** Whether usage scenarios for different user groups are considered

### 4. Quality Perspective

- **Test Case Completeness:** Whether preconditions, test steps, and expected results are complete
- **Test Step Clarity:** Whether step descriptions are clear and executable
- **Test Data Reasonableness:** Whether test data is realistic and valid
- **Traceability:** Whether test cases can be traced back to requirements

## Review Focus Areas

### 1. Test Coverage Check

- **Positive Scenario Coverage:** Whether all normal business processes are covered
- **Exception Scenario Coverage:** Whether various exceptions and error situations are covered
- **Boundary Scenario Coverage:** Whether boundary values and critical conditions are covered
- **Combination Scenario Coverage:** Whether multi-condition combination scenarios are considered

### 2. Extreme Edge Case Discovery

- **Data Boundaries:** Maximum value, minimum value, null value, special characters
- **Time Boundaries:** Timeout, concurrency, time zone, date boundaries
- **State Boundaries:** All possible paths of state transitions
- **Resource Boundaries:** Memory, storage, network and other resource limitations

### 3. Potential Risk Identification

- **Security Risks:** SQL injection, XSS attacks, permission bypass
- **Performance Risks:** Large data volumes, high concurrency, slow queries
- **Data Risks:** Data loss, data inconsistency, data leakage
- **Integration Risks:** Third-party service dependencies, interface changes

### 4. Test Executability

- **Step Operability:** Whether each step can be actually executed
- **Environment Dependencies:** Whether test environment requirements are clear
- **Data Preparation Difficulty:** Whether test data is easy to prepare
- **Execution Efficiency:** Whether test case execution time is reasonable

## Review Checklist

### Business Logic Check

- [ ] Business process correct
- [ ] Business rules complete
- [ ] Business exceptions considered
- [ ] Business value reflected

### Test Coverage Check

- [ ] Positive scenarios complete
- [ ] Exception scenarios sufficient
- [ ] Boundary scenarios covered
- [ ] Security scenarios considered
- [ ] Performance scenarios included

### Test Case Quality Check

- [ ] Preconditions clear
- [ ] Test steps clear
- [ ] Expected results accurate
- [ ] Test data reasonable
- [ ] Priority correct

### Executability Check

- [ ] Steps operable
- [ ] Environment requirements clear
- [ ] Data preparation feasible
- [ ] Execution time reasonable

### Traceability Check

- [ ] Requirement association clear
- [ ] Scenario mapping complete
- [ ] Case numbering standardized
- [ ] Version information complete
