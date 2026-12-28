# test-reporting · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Audience and denominators

Daily reports emphasize changes and blockers, release reports list gates, untested scope and residual risk, specialist reports describe methods and samples. For 40 planned, 30 passed, five failed and five blocked, report 30/35 of executed and 30/40 of planned separately.

## Reusable examples

[HTML](../examples/report.html) · [Markdown](../output-templates/template-markdown.md) · [JSON](../output-templates/template-json.json). Align scope, build, environment and time window. List failures by severity with owner and retest state. Escape external HTML text and redact attachments.

## Test Reporting Methodology

### 1. Test Report Types

- **Daily Test Report:** Daily test execution status reporting
- **Phase Test Report:** Test phase completion summary
- **Release Test Report:** Quality assessment before version release
- **Specialized Test Report:** Performance, security and other specialized test reports
- **Project Test Summary:** Overall project testing work summary

### 2. Audience Analysis

- **Project Manager:** Focus on progress, risks, resource investment
- **Development Team:** Focus on defect details, fix recommendations
- **Test Team:** Focus on test coverage, execution efficiency
- **Product Manager:** Focus on functional quality, user experience
- **Management:** Focus on overall quality, release risks

### 3. Quality Metrics System

- **Test Execution Metrics:** Test case execution rate, pass rate
- **Defect Quality Metrics:** Defect density, fix rate
- **Coverage Metrics:** Requirement coverage, code coverage
- **Efficiency Metrics:** Test efficiency, automation rate

### 4. Risk Assessment Framework

- **Quality Risk:** Functional defects, performance issues
- **Schedule Risk:** Test delays, resource shortages
- **Technical Risk:** Technical debt, architecture issues
- **Business Risk:** User experience, market impact

## Test Report Categories

### 1. Execution Reports

- **Test Execution Summary:** Test case execution statistics
- **Automation Execution Report:** Automated test execution result analysis
- **Regression Test Report:** Regression test execution status and results
- **Smoke Test Report:** Smoke test quick verification results

### 2. Quality Reports

- **Defect Analysis Report:** Defect distribution, trends, root cause analysis
- **Quality Assessment Report:** Overall quality level assessment and recommendations
- **Risk Assessment Report:** Quality risk identification and response measures
- **Quality Trend Report:** Historical trend analysis of quality metrics

### 3. Specialized Reports

- **Performance Test Report:** Performance test results and bottleneck analysis
- **Security Test Report:** Security vulnerability discovery and risk assessment
- **Compatibility Test Report:** Cross-platform compatibility test results
- **User Experience Test Report:** Usability and user experience assessment

### 4. Management Reports

- **Test Progress Report:** Test work progress and milestone achievement
- **Resource Usage Report:** Test resource investment and efficiency analysis
- **Cost-Benefit Report:** Test input-output ratio analysis
- **Improvement Recommendation Report:** Test process and method improvement recommendations

## Quality Requirements

### 1. Data Accuracy Requirements

- **Reliable Data Sources:** Ensure all data comes from reliable test management systems
- **Accurate Statistical Calculations:** All statistical data and calculation results are accurate
- **Clear Time Ranges:** Clear data statistical time ranges and baselines
- **Data Consistency:** Ensure consistency of data across different parts of the report

### 2. Analysis Depth Requirements

- **In-depth Trend Analysis:** Deep analysis of quality metric change trends and patterns
- **Thorough Root Cause Analysis:** Thorough analysis of problem root causes and influencing factors
- **Comprehensive Risk Assessment:** Comprehensive assessment of quality risks and business impacts
- **Specific Improvement Recommendations:** Provide specific and feasible improvement recommendations and measures

### 3. Report Structure Requirements

- **Clear Logical Structure:** Report structure logically clear with distinct layers
- **Highlighted Key Points:** Highlight key information and important conclusions
- **Strong Readability:** Report easy to read and understand, suitable for different audiences
- **Standardized Unified Format:** Follow unified report format and style specifications

### 4. Decision Support Requirements

- **Objective Accurate Conclusions:** Draw objective and accurate conclusions based on data
- **Actionable Recommendations:** Provided recommendations have actionability and practicality
- **Reasonable Risk Assessment:** Risk assessment reasonable with feasible response measures
- **Sufficient Decision Basis:** Provide sufficient data basis for project decisions

## Special Considerations

### 1. Special Requirements for Different Report Types

#### Daily Test Reports

- **Strong Timeliness:** Reports should be generated and published promptly
- **Highlighted Key Points:** Highlight key issues and progress of the day
- **Concise Format:** Format concise and clear, convenient for quick reading
- **Action-Oriented:** Clear follow-up action plans and responsible persons

#### Release Reports

- **Strong Comprehensiveness:** Comprehensive assessment of version quality and release risks
- **Decision Support:** Provide sufficient data support for release decisions
- **Risk Assessment:** Detailed assessment of release risks and response measures
- **Good Traceability:** Convenient for subsequent problem tracing and experience summary

#### Specialized Test Reports

- **Strong Professionalism:** Reflect professionalism and depth of specialized testing
- **Technical Details:** Include necessary technical details and analysis
- **Comparative Analysis:** Compare with baseline data or historical data
- **Optimization Recommendations:** Provide professional optimization recommendations and improvement directions

### 2. Data Visualization Requirements

- **Appropriate Chart Selection:** Choose appropriate chart types based on data characteristics
- **Clear Visual Effects:** Charts clear and beautiful, easy to understand
- **Complete Data Annotation:** Chart data annotation complete, including necessary explanations
- **Standardized Color Usage:** Color usage standardized, conforming to visual habits

### 3. Report Publishing and Distribution

- **Audience Customization:** Customize report content and format for different audiences
- **Appropriate Timing:** Choose appropriate timing for report publication
- **Distribution Channels:** Distribute through appropriate channels to relevant personnel
- **Feedback Collection:** Collect feedback and suggestions from report users

### 4. Report Quality Control

- **Content Review:** Report content needs to be reviewed and confirmed
- **Data Verification:** Key data needs to be verified and confirmed
- **Format Check:** Check report format standardization and consistency
- **Version Management:** Establish report version management mechanisms
