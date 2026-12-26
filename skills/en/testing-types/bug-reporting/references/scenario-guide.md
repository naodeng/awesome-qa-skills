# bug-reporting · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Verify a fix or reopen

Use identical data to record reproductions and attempts on the old and fixed builds. Check adjacent entry points and the rollback build. Recommend closure only with matching target build, environment and original assertion. Reopen with fresh evidence on recurrence. Mark environment mismatch blocked.

## Workflow record

1. Pin the affected build, environment and minimal reproduction.
2. Design the original scenario, neighboring condition and negative control.
3. Compare identical inputs and side effects before and after the fix, recording every attempt.
4. Review regression cases and justify closure, reopening or blocking.

Example entry · BUG-7 / 2 failures in 3 attempts on original build / fixed build untested / keep open

## Reusable examples

Use the [synthetic record](../examples/bug.json) and [JSON Schema](../examples/bug.schema.json) for required structure. Check target fields, enums and permissions before importing and reading back one trial record.

The [single-record XML](../examples/bug.xml) and [XSD](../examples/bug.xsd) illustrate flat exchange. Use JSON for nested batches.

## Defect submission template

Use [Markdown](../output-templates/template-markdown.md) for environment, minimal steps, expected and actual results, frequency, impact and redacted attachments. Label GitHub issues by component and reproducibility. Use private channels for sensitive reports. In Jira summarize impact in Summary, separate Severity and Priority, and link the build and case after checking duplicates.

## Bug Reporting Methodology

### 1. Bug Identification Principles

- **Objectivity Principle:** Describe problems based on facts, avoid subjective judgments
- **Completeness Principle:** Provide complete problem information and context
- **Accuracy Principle:** Ensure accuracy of problem descriptions and reproduction steps
- **Reproducibility Principle:** Ensure problems can be stably reproduced

### 2. Bug Classification System

- **Functional Bugs:** Functions not conforming to requirements or design
- **UI Bugs:** User interface display or interaction issues
- **Performance Bugs:** System performance not meeting standards
- **Compatibility Bugs:** Cross-platform or environment compatibility issues
- **Security Bugs:** Security vulnerabilities or privacy issues
- **Data Bugs:** Data processing or storage issues

### 3. Bug Severity Levels

- **Critical:** System crashes, data loss, security vulnerabilities
- **Major:** Core functions unusable, serious performance issues
- **Minor:** Partial function abnormalities, minor performance issues
- **Trivial:** Interface aesthetics, text errors, improvement suggestions

### 4. Bug Priority Levels

- **Urgent:** Blocking release, affecting core business
- **High:** Important function issues, serious user experience impact
- **Medium:** General function issues, partial user impact
- **Low:** Edge function issues, minor impact

## Bug Report Categories

### 1. Functional Bug Reports

- **Business Logic Errors:** Incorrect execution of business rules
- **Data Processing Errors:** Data calculation, conversion, validation errors
- **Interface Call Errors:** API interface returning exceptions or errors
- **Workflow Errors:** Business process execution abnormalities

### 2. Non-Functional Bug Reports

- **Performance Issues:** Response time too long, resource usage too high
- **Stability Issues:** System crashes, memory leaks, deadlocks
- **Usability Issues:** Poor user experience, complex operations
- **Reliability Issues:** System instability, data inconsistency

### 3. Environment-Related Bug Reports

- **Compatibility Issues:** Browser, operating system compatibility
- **Configuration Issues:** Function abnormalities caused by environment configuration
- **Integration Issues:** Inter-system integration interface problems
- **Deployment Issues:** Problems caused by deployment environment

### 4. Security-Related Bug Reports

- **Permission Issues:** Unauthorized access, permission bypass
- **Data Leakage:** Sensitive information leakage risks
- **Injection Attacks:** SQL injection, XSS attack vulnerabilities
- **Authentication Issues:** Identity authentication mechanism defects

## Quality Requirements

### 1. Description Accuracy Requirements

- **Objective Phenomenon Description:** Describe problem phenomena based on facts, avoid subjective speculation
- **Detailed Step Description:** Reproduction steps detailed and specific, anyone can reproduce following steps
- **Clear Result Description:** Expected and actual results clearly described, easy to compare
- **Accurate Impact Assessment:** Accurately assess problem impact on business and users

### 2. Information Completeness Requirements

- **Complete Environment Information:** Provide complete test environment and configuration information
- **Complete Error Information:** Include all relevant error information and logs
- **Sufficient Context Information:** Provide sufficient problem context and background information
- **Complete Attachment Materials:** Provide necessary screenshots, logs, and test data

### 3. Reproducibility Requirements

- **Executable Reproduction Steps:** Reproduction steps clear and executable with high reproduction rate
- **Clear Prerequisites:** Clear prerequisites required for problem reproduction
- **Available Test Data:** Provide test data required for problem reproduction
- **Clear Environment Requirements:** Clear environment requirements for problem reproduction

### 4. Communication Efficiency Requirements

- **Concise Clear Title:** Bug title concise and clear, easy to understand quickly
- **Accurate Reasonable Classification:** Bug classification and priority setting accurate and reasonable
- **Standardized Unified Format:** Follow unified bug report format specifications
- **Timely Accurate Updates:** Timely update bug status and processing progress

## Special Considerations

### 1. Special Requirements for Different Bug Types

#### Performance Bug Reports

- **Specific Performance Metrics:** Provide specific performance data and metrics
- **Detailed Test Conditions:** Detailed description of performance test conditions and environment
- **Complete Comparison Data:** Provide performance baseline and comparison data
- **In-depth Impact Analysis:** In-depth analysis of performance problem impact and causes

#### Security Bug Reports

- **Sensitive Information Protection:** Protect sensitive information, avoid expanding security risks
- **Rigorous Impact Assessment:** Rigorously assess security problem impact and risks
- **Professional Fix Recommendations:** Provide professional security fix recommendations
- **Safe Verification Methods:** Ensure verification methods don't bring new security risks

#### Compatibility Bug Reports

- **Complete Environment Matrix:** Provide complete compatibility test environment matrix
- **Clear Difference Comparison:** Clearly compare performance differences in different environments
- **Clear Impact Scope:** Clear scope of compatibility problem impact
- **Feasible Solutions:** Provide feasible compatibility solutions

### 2. Bug Report Quality Control

#### Pre-Report Checklist

- [ ] Problem phenomenon description clear and accurate
- [ ] Reproduction steps detailed and executable
- [ ] Test environment information complete
- [ ] Error information and logs complete
- [ ] Screenshots and attachments clear and effective
- [ ] Severity and priority reasonable
- [ ] Business impact assessment accurate
- [ ] Format specification compliant

#### Common Issues to Avoid

- **Avoid Duplicate Reports:** Check for same or similar issues before reporting
- **Avoid Insufficient Information:** Ensure sufficient information for developer analysis
- **Avoid Subjective Judgments:** Describe problems based on facts, avoid subjective speculation
- **Avoid Format Confusion:** Follow unified format specifications, keep reports clean

### 3. Bug Lifecycle Management

#### Status Flow Specifications

- **New → Assigned:** Initial state after bug report creation
- **Assigned → In Progress:** Assigned to developer to start processing
- **In Progress → Pending Verification:** Developer fix completed, waiting for test verification
- **Pending Verification → Closed:** Test verification passed, bug closed
- **Pending Verification → Reopened:** Test verification failed, bug reopened

#### Communication Collaboration Requirements

- **Timely Response:** Respond promptly to bug-related inquiries and discussions
- **Information Supplement:** Supplement bug-related information as needed
- **Status Updates:** Update bug processing status and progress promptly
- **Result Feedback:** Provide timely feedback on verification results and closure reasons

### 4. Bug Data Analysis and Utilization

#### Bug Trend Analysis

- **Bug Quantity Trends:** Analyze trends in bug discovery and fixing quantities
- **Bug Type Distribution:** Analyze distribution of different bug types
- **Bug Severity:** Analyze distribution and changes in bug severity
- **Fix Efficiency Analysis:** Analyze efficiency and quality of bug fixes

#### Quality Improvement Recommendations

- **Process Optimization:** Optimize development and testing processes based on bug data
- **Prevention Measures:** Develop bug prevention measures and best practices
- **Training Needs:** Identify team training needs and improvement directions
- **Tool Improvements:** Improve bug management tools and processes
