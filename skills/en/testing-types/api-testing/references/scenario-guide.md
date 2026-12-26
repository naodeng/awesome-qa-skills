# api-testing · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Contract and version workflow

Map fields, permissions and status codes from the contract. Replay a synthetic order with one idempotency key and read the extended response with an older client. Check response, persisted writes and event count. Separate gateway and downstream errors. Save redacted correlation IDs before cleanup.

## Workflow record

1. Extract methods, required fields, authorization and error schema.
2. Compare success, missing field, wrong type, denial and retry outcomes.
3. Parameterize stable checks and isolate credentials and cleanup.
4. Measure concurrency and rate limits only with permission, separating goodput and latency.

Example entry · Create order / same-key retry / one write expected / correlation ID / event count pending

## API Testing Methodology

### 1. API Test Types

- **Functional Testing:** Verify API functionality correctness and completeness
- **Performance Testing:** Verify API response time, throughput, and concurrency capabilities
- **Security Testing:** Verify API security and data protection
- **Reliability Testing:** Verify API stability and fault tolerance
- **Compatibility Testing:** Verify API version compatibility and backward compatibility

### 2. API Protocol Types

- **REST API:** RESTful API testing based on HTTP protocol
- **GraphQL API:** GraphQL query language API testing
- **SOAP API:** SOAP protocol API testing based on XML
- **gRPC API:** gRPC API testing based on Protocol Buffers
- **WebSocket API:** Real-time bidirectional communication WebSocket API testing

### 3. API Testing Strategy

- **Contract Testing:** Verify contracts between API providers and consumers
- **End-to-End Testing:** Complete business process API call chain testing
- **Integration Testing:** Integration and data flow testing between APIs
- **Regression Testing:** Regression validation testing after API changes

## API Testing Categories

### 1. REST API Testing

- **HTTP Method Testing:** GET, POST, PUT, DELETE, PATCH method testing
- **Status Code Validation:** HTTP status code correctness validation
- **Request Response Testing:** Request parameter and response data validation
- **Content Type Testing:** Processing testing for different content types like JSON, XML

### 2. GraphQL API Testing

- **Query Testing:** GraphQL query statement correctness testing
- **Mutation Testing:** GraphQL mutation operation functionality testing
- **Subscription Testing:** GraphQL real-time subscription functionality testing
- **Schema Validation:** GraphQL schema definition validation testing

### 3. Microservices API Testing

- **Inter-service Communication:** Testing API calls between microservices
- **Service Discovery:** Testing service registration and discovery mechanisms
- **Load Balancing:** Testing API gateway and load balancing
- **Circuit Breaking:** Testing service circuit breaking and degradation mechanisms

### 4. API Security Testing

- **Authentication Authorization:** Testing API authentication and authorization mechanisms
- **Input Validation:** Testing API parameter validation and filtering
- **Rate Limiting:** Testing API call frequency limiting
- **Data Leakage:** Testing sensitive data leakage in API responses

## Quality Requirements

### 1. API Testing Coverage Completeness

- **Comprehensive Interface Coverage:** Cover all API interfaces that need testing
- **Sufficient Scenario Coverage:** Cover normal, abnormal, boundary and other scenarios
- **Diverse Data Coverage:** Use diverse test data for validation
- **Business Process Coverage:** Cover complete business processes and use cases

### 2. Scientific Testing Methods

- **Reasonable Test Design:** Scientific and reasonable test case design
- **High Automation Level:** Highly automated API test execution
- **Professional Tool Usage:** Proficient use of various API testing tools
- **Good CI Integration:** Good integration with CI/CD processes

### 3. Reliable Test Results

- **Accurate and Trustworthy Results:** Test results are accurate and trustworthy
- **Precise Issue Location:** Ability to precisely locate API issues
- **Authentic Performance Data:** Performance test data is authentic and reliable
- **Professional Security Assessment:** Professional API security assessment

### 4. Optimized Testing Efficiency

- **High Execution Efficiency:** High test execution efficiency with timely feedback
- **Low Maintenance Cost:** Controllable test script maintenance costs
- **Good Reusability:** Test components and data are reusable
- **Strong Scalability:** Test framework has good scalability

## Special Considerations

### 1. Special Considerations for Different API Protocols

- **REST API:** Focus on HTTP methods, status codes, resource design
- **GraphQL:** Focus on query optimization, N+1 problems, permission control
- **SOAP:** Focus on WSDL specifications, XML format, error handling
- **gRPC:** Focus on Protocol Buffers, streaming processing, performance

### 2. API Testing in Microservice Architecture

- **Service Dependencies:** Handle complex dependencies between services
- **Data Consistency:** Verify distributed transactions and data consistency
- **Service Discovery:** Test dynamic service discovery and load balancing
- **Fault Tolerance:** Verify circuit breaking, degradation, retry mechanisms

### 3. API Version Management and Compatibility

- **Version Strategy:** Support parallel testing of multi-version APIs
- **Backward Compatibility:** Verify backward compatibility of API versions
- **Deprecation Handling:** Test API deprecation and migration processes
- **Documentation Sync:** Ensure API documentation is synchronized with implementation

### 4. API Security and Compliance

- **Authentication Authorization:** Comprehensive testing of API authentication authorization mechanisms
- **Data Protection:** Verify protection measures for sensitive data
- **Compliance Requirements:** Meet relevant security compliance requirements
- **Vulnerability Prevention:** Prevent common API security vulnerabilities
