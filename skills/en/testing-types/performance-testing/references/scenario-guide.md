# performance-testing · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Capacity and recovery

Run baseline, stepped load, spike and recovery phases. Record arrival rate, successful throughput, p95, p99, error denominator and saturated resources per phase. Observe queue drain and latency after load drops. With no SLA compare to baseline and leave thresholds open.

## Workflow record

1. Specify transaction mix, arrival model, duration and stop thresholds.
2. Verify data volume, warm-up, synchronized monitoring, environment differences and authorization.
3. Record requests, errors, percentiles, saturation and queues per stage.
4. Compare baseline, isolate one bottleneck hypothesis and confirm recovery.

Example entry · Search / 5 min warm-up / 15 min steady phase / illustrative, load awaiting approval

## Performance Testing Methodology

### 1. Performance Test Types

- **Load Testing:** Verify system performance under expected load
- **Stress Testing:** Determine system's maximum processing capacity and breaking point
- **Spike Testing:** Verify system performance under sudden load spikes
- **Volume Testing:** Verify system performance under large data volumes
- **Endurance Testing:** Verify system stability during long-term operation
- **Scalability Testing:** Verify system's horizontal and vertical scaling capabilities

### 2. Performance Test Strategy

- **Baseline Testing:** Establish system performance baseline
- **Comparative Testing:** Compare performance differences between versions or configurations
- **Regression Testing:** Verify performance optimization effects
- **Monitoring Testing:** Continuously monitor production environment performance

### 3. Performance Analysis Methods

- **Top-Down Analysis:** Analysis path from user experience to system resources
- **Bottom-Up Analysis:** Analysis path from system resources to user experience
- **Bottleneck Analysis:** Identify root causes of system performance bottlenecks
- **Trend Analysis:** Analyze trends and patterns in performance metrics

## Performance Test Categories

### 1. Web Application Performance Testing

- **Page Response Time Testing:** Page loading and rendering performance
- **Concurrent User Testing:** Performance with multiple simultaneous users
- **Resource Loading Testing:** Static resource (CSS, JS, images) loading performance
- **AJAX Request Testing:** Asynchronous request performance

### 2. API Performance Testing

- **API Response Time Testing:** Individual API response performance
- **API Throughput Testing:** API processing capacity testing
- **API Concurrency Testing:** Multi-user simultaneous API call performance
- **API Stability Testing:** API stability under long-term high load

### 3. Database Performance Testing

- **Query Performance Testing:** SQL query execution performance
- **Transaction Performance Testing:** Database transaction processing performance
- **Connection Pool Testing:** Database connection pool performance
- **Data Volume Testing:** Database performance under large data volumes

### 4. System Resource Performance Testing

- **CPU Performance Testing:** CPU utilization and processing capacity testing
- **Memory Performance Testing:** Memory usage and leak testing
- **Disk I/O Testing:** Disk read/write performance testing
- **Network Performance Testing:** Network bandwidth and latency testing

## Performance Metrics

### 1. User Experience Metrics

- **Response Time:** Time from user operation to system response
- **Page Load Time:** Time required for complete page loading
- **First Screen Time:** Time required for first screen content display
- **Interaction Response Time:** Response time for user interaction operations

### 2. System Throughput Metrics

- **TPS (Transactions Per Second):** Number of transactions processed per second
- **QPS (Queries Per Second):** Number of queries processed per second
- **RPS (Requests Per Second):** Number of requests processed per second
- **Concurrent Users:** Number of users the system can support simultaneously

### 3. System Resource Metrics

- **CPU Utilization:** Processor usage percentage
- **Memory Utilization:** Memory usage percentage
- **Disk I/O:** Disk read/write rate and utilization
- **Network Bandwidth:** Network transmission rate and utilization

### 4. Application Performance Metrics

- **Error Rate:** Percentage of failed requests
- **Availability:** Percentage of system uptime
- **Stability:** System stability under load
- **Scalability:** System's ability to handle load growth

## Quality Requirements

### 1. Test Scenario Realism

- **Business Scenario Alignment:** Test scenarios should align with real business usage scenarios
- **Accurate Load Models:** Load models should accurately reflect production environment user behavior
- **Realistic Data Characteristics:** Test data should have the characteristics and complexity of production data
- **Environment Consistency:** Test environment should be as close as possible to production environment configuration

### 2. Performance Metrics Completeness

- **Complete Metric System:** Cover all dimensions including user experience, system throughput, resource usage
- **Appropriate Monitoring Granularity:** Monitoring granularity should be detailed enough while avoiding over-monitoring
- **Accurate Baseline Data:** Establish accurate performance baselines for comparative analysis
- **In-depth Trend Analysis:** Deeply analyze trends and patterns in performance metrics

### 3. Bottleneck Analysis Accuracy

- **Deep Root Cause Analysis:** Thoroughly analyze root causes of performance bottlenecks
- **Accurate Impact Assessment:** Accurately assess the impact of performance issues on business
- **Actionable Optimization Recommendations:** Optimization recommendations should be actionable
- **Reasonable Effect Estimation:** Provide reasonable estimation and verification of optimization effects

### 4. Test Execution Standardization

- **Standard Test Process:** Follow standard performance testing processes and methods
- **Accurate Data Collection:** Ensure accuracy and completeness of performance data collection
- **Objective Result Analysis:** Objectively analyze test results, avoiding subjective judgments
- **Professional Report Output:** Output professional, detailed performance test reports

## Special Considerations

### 1. Test Environment Management

- **Environment Isolation:** Ensure performance test environment is isolated from other environments
- **Environment Stability:** Maintain stability and consistency of test environment
- **Environment Monitoring:** Real-time monitoring of test environment status and resource usage
- **Environment Recovery:** Promptly restore environment to initial state after testing

### 2. Test Data Management

- **Data Security:** Ensure security of test data, avoid sensitive information leakage
- **Data Consistency:** Maintain consistency and integrity of test data
- **Data Updates:** Regularly update test data to reflect business changes
- **Data Cleanup:** Promptly clean up temporary data and logs after testing

### 3. Risk Control Measures

- **Test Impact Assessment:** Assess potential impact of performance testing on the system
- **Exception Handling Plans:** Develop handling plans for test exception situations
- **Resource Protection Mechanisms:** Set resource usage limits to avoid system overload
- **Rollback Mechanisms:** Prepare quick rollback mechanisms for test failures

### 4. Result Verification and Optimization

- **Result Reproducibility:** Ensure reproducibility and consistency of test results
- **Comparative Analysis:** Compare with historical data and baseline data
- **Optimization Verification:** Verify and evaluate effects of performance optimization measures
- **Continuous Improvement:** Continuously improve testing methods and strategies based on test results
