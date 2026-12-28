# test-strategy · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Adapt strategy to maturity

Early teams agree critical paths, environment, owners and exit criteria. Mature teams layer contract tests, regression and canary monitoring by service. For each risk capture signal, trigger, fallback and owner. Adjust using escapes and maintenance costs.

## Reusable examples

Use the [synthetic record](../examples/testPlan.json) and [JSON Schema](../examples/testPlan.schema.json) for required structure. Check target fields, enums and permissions before importing and reading back one trial record.

## Planning workbook

Use [Markdown](../output-templates/template-markdown.md) for inclusions, exclusions, test layers, environments, budget, milestones, defect severity, risk responses and approvers. Split the [spreadsheet](../output-templates/template-excel.tsv) into scope, schedule, risks and execution. For planned, passed, failed and blocked in columns B–E, use `=IF(B2=0,"N/A",(C2+D2)/B2)` for execution rate. Pivot by component and priority, flagging overdue blockers and zero denominators.

## Test Strategy Methodology

### 1. Test Strategy Levels

- **Organizational Strategy:** Enterprise-wide testing policies and standards
- **Project Strategy:** Test strategies and plans for specific projects
- **Product Strategy:** Test strategies and specifications for product lines
- **Team Strategy:** Testing practices and processes for teams

### 2. Strategy Development Principles

- **Goal-Oriented:** Guided by business objectives and quality goals
- **Risk-Driven:** Develop test priorities based on risk assessment
- **Value Maximization:** Maximize testing value under constraint conditions
- **Continuous Improvement:** Establish continuous improvement mechanisms

### 3. Strategy Elements Framework

- **Test Objectives:** Clear quality goals and acceptance criteria
- **Test Scope:** Test coverage of functional and non-functional requirements
- **Test Approach:** Testing methods and techniques adopted
- **Test Resources:** Resource allocation for personnel, tools, environments, etc.

### 4. Quality Assurance System

- **Quality Standards:** Quality measurement standards and evaluation systems
- **Process Control:** Test process control and management mechanisms
- **Risk Management:** Quality risk identification and response measures
- **Continuous Monitoring:** Continuous monitoring of quality metrics

## Test Strategy Categories

### 1. Project Type-Based Strategy

- **Agile Project Strategy:** Test strategies adapted to agile development models
- **Waterfall Project Strategy:** Test strategies for traditional waterfall models
- **DevOps Project Strategy:** Test strategies for continuous integration and deployment
- **Maintenance Project Strategy:** Test strategies for system maintenance and upgrades

### 2. Application Type-Based Strategy

- **Web Application Strategy:** Test strategies and methods for web applications
- **Mobile Application Strategy:** Test strategies and methods for mobile applications
- **Enterprise Application Strategy:** Test strategies for enterprise-level applications
- **Cloud-Native Application Strategy:** Test strategies for cloud-native applications

### 3. Quality Attribute-Based Strategy

- **Functional Quality Strategy:** Ensuring functional correctness and completeness
- **Performance Quality Strategy:** Ensuring system performance and scalability
- **Security Quality Strategy:** Ensuring system security and privacy protection
- **Usability Quality Strategy:** Ensuring user experience and ease of use

### 4. Maturity-Based Strategy

- **Beginner Organization Strategy:** Test capability building and basic processes
- **Intermediate Organization Strategy:** Test process optimization and tool introduction
- **Advanced Organization Strategy:** Test automation and continuous improvement
- **Excellence Organization Strategy:** Test innovation and industry-leading practices

## Quality Requirements

### 1. Strategy Completeness Requirements

- **Clear Specific Objectives:** Test objectives should be clear, specific, measurable, and achievable
- **Clear Scope Boundaries:** Test scope and boundaries should be clear and explicit
- **Scientific Reasonable Methods:** Testing methods adopted should be scientific, reasonable, and suitable for project characteristics
- **Reasonable Resource Allocation:** Personnel, tools, environment resource allocation should be reasonable

### 2. Strategy Executability Requirements

- **Feasible Implementation Plan:** Implementation plan should have operability and feasibility
- **Clear Milestones:** Key milestones and deliverables should be clear and specific
- **Clear Success Criteria:** Success criteria should be clear and verifiable
- **Sufficient Risk Response:** Risk identification and response measures should be sufficient and effective

### 3. Strategy Adaptability Requirements

- **Project Characteristic Matching:** Strategy should match project characteristics and constraint conditions
- **Organizational Capability Matching:** Strategy should match organization's testing capability and maturity
- **Technology Development Adaptation:** Strategy should adapt to technology development and changes
- **Business Requirement Response:** Strategy should respond to business requirement changes

### 4. Strategy Sustainability Requirements

- **Complete Improvement Mechanisms:** Should establish complete continuous improvement mechanisms
- **Sound Measurement Systems:** Should establish sound quality measurement systems
- **Effective Knowledge Management:** Should establish effective knowledge management and inheritance mechanisms
- **Innovation Capability Cultivation:** Should cultivate team innovation capability and learning ability

## Special Considerations

### 1. Strategy Differences for Different Project Types

#### Agile Project Strategy Characteristics

- **Iterative Testing:** Test strategies adapted to agile iterations
- **Quick Feedback:** Establish quick feedback mechanisms
- **Automation Priority:** Prioritize automated testing
- **Team Collaboration:** Strengthen cross-functional team collaboration

#### Traditional Project Strategy Characteristics

- **Phase-based Testing:** Testing according to project phases
- **Document-Driven:** Emphasize test documentation and specifications
- **Strong Planning:** Detailed test planning and control
- **Quality Gates:** Set clear quality gates

### 2. Organizational Maturity Adaptation

#### Beginner Organization Strategy Focus

- **Basic Process Establishment:** Establish basic testing processes
- **Tool Introduction:** Introduce basic testing tools
- **Personnel Training:** Strengthen personnel skill training
- **Culture Building:** Build quality awareness and culture

#### Mature Organization Strategy Focus

- **Process Optimization:** Continuously optimize testing processes
- **Automation Enhancement:** Improve automation testing levels
- **Innovation Practices:** Explore innovative testing practices
- **Value Creation:** Create greater value for business

### 3. Technical Architecture Adaptation

#### Microservices Architecture Test Strategy

- **Service-Level Testing:** Focus on service-level testing
- **Contract Testing:** Implement inter-service contract testing
- **End-to-End Testing:** Focus on business process end-to-end testing
- **Monitoring Testing:** Strengthen production environment monitoring testing

#### Cloud-Native Architecture Test Strategy

- **Containerized Testing:** Adapt to containerized deployment testing
- **Resilience Testing:** Test system resilience and recovery capabilities
- **Cloud Service Testing:** Test cloud service integration and dependencies
- **DevOps Integration:** Deep integration with DevOps processes

### 4. Quality Culture Building

#### Quality Awareness Cultivation

- **Organization-wide Quality:** Cultivate organization-wide quality awareness
- **Prevention-First:** Establish prevention-first quality philosophy
- **Continuous Improvement:** Cultivate continuous improvement culture
- **Customer-Oriented:** Establish customer-oriented quality view

#### Learning Organization Building

- **Knowledge Sharing:** Establish knowledge sharing mechanisms
- **Experience Summary:** Regularly summarize and share experiences
- **Innovation Encouragement:** Encourage innovation and experimentation
- **External Learning:** Learn industry best practices
