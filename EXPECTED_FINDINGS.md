# Expected findings

705 planted items in 42 categories. Each item has its ID on its own line in the code.
File and line of every item: `expected_findings.json`.

| Code | What is planted | Items | Metrics |
|---|---|---|---|
| KF-NAM | Function names that break the naming rule | 30 | Semantic Consistency Score |
| KF-FMT | Lines longer than 100 characters | 30 | Syntactic Uniformity Score |
| KF-ARG | Functions with ten arguments (the limit is nine) | 15 | Structural Threshold Monitoring |
| KF-ERR | Names that are used but never defined | 15 | Impact Prioritization, Aggregated Risk Assessment |
| KF-SUP | Lint warnings switched off in the code | 15 | Accuracy Tuning |
| KF-RUL | Lint rules of the project itself | 15 | Project-Specific Enforcement |
| KF-OPT | Lint options that do not exist (of 30 options) | 15 | Environment Standardization |
| KF-JOB | CI jobs that check style without pylint (of 30 jobs) | 15 | Automated Gatekeeping |
| KF-SEC | Practices that break a security rule | 15 | Best Practice Compliance |
| KF-INP | Inputs that reach open() without a check (of 30) | 15 | Entry Point Sanitization, Exploit Surface Identification |
| KF-LEK | Secrets that are printed (of 30) | 15 | Sensitive Information Tracking |
| KF-ACC | File deletions without a permission check (of 30) | 15 | Access Control Verification |
| KF-VUL | Packages with a known weakness (of 60) | 15 | Supply Chain Security, Known CVE Count, Mitigation Effort Ranking |
| KF-OLD | Packages without a release for more than two years (of 60) | 15 | Community Vitality Tracking |
| KF-LAG | Packages with a newer version (of 60) | 30 | Version Lag Assessment |
| KF-HSH | Lock entries without a hash (of 60) | 30 | Trust Integrity Verification |
| KF-NEV | Functions that no test calls | 15 | Test Case Granularity |
| KF-UNR | Statements after a return | 15 | Unreachable Logic Identification, Ghost Code Discovery |
| KF-TST | Tests that check nothing | 15 | Surface-Level Correctness |
| KF-BND | Limits tested on one side only (of 30) | 15 | Boundary Failure Identification |
| KF-PTH | Independent paths that no test runs | 15 | Path Coverage %, Full Logic Validation, Gap Identification, Automated Quality Enforcement |
| KF-DEP | Ways out of a third-level decision that no test takes | 15 | Deep Logic Probing |
| KF-LOP | Loops never tested with no item or one item | 15 | Iterative Route Analysis |
| KF-HND | Error handlers that no test enters (of 30) | 15 | Error Flow Verification |
| KF-CAL | Calls between functions that no test runs | 15 | Cross-Component Mapping |
| KF-CON | Conditions whose own effect no test shows | 15 | Total Logical Combinatorial Coverage |
| KF-MUT | Limits whose exact value no test checks (of 30) | 15 | Logic Error Sensitivity, Boundary Mutant Analysis, Weak Spot Localization, Test Rigor Assessment, Discovery Power Assessment, Change Resilience Testing, Ripple Effect Mapping |
| KF-NUL | Empty start values whose use no test reaches | 15 | Null and Boundary Flow Analysis |
| KF-MUL | Uses with two possible sources, one untested | 15 | Ambiguity Resolution, All-Uses Coverage %, Comprehensive Data Proofing, Data Flow Gap Analysis |
| KF-DEC | Values that decide a branch, one way out untested | 15 | Logic Influence Assessment |
| KF-DUP | Values with two routes to their use, one untested | 15 | DU-Path Validation |
| KF-SHR | Module values whose use in a function no test reaches | 15 | Inter-procedural Tracking |
| KF-COR | Values changed in place before they are used | 15 | Path Correlation Mapping |
| KF-INT | Values read in an error handler | 15 | Data Integrity Audit |
| KF-NST | Loops nested three levels deep | 15 | Nested Loop Depth Count |
| KF-QRY | Database queries that run once per item | 15 | N+1 Query Anti-Pattern Count |
| KF-ALC | Lists that grow inside a double loop | 15 | Large Allocation in Loop Count |
| KF-THR | Threads started in a loop | 15 | Race Condition Risk Count |
| KF-IMP | Imports that nothing uses | 30 | Unused Import Count |
| KF-CYC | Pairs of modules that import each other | 15 | Circular Dependency Count |
| KF-PCV | Untested lines in performance-critical code | 15 | Performance Test Coverage % |
| KF-NEW | New functions in the last commit that came without a test | 15 | Coverage Delta %, Deployment Readiness Guard, Structural Health Benchmarking, Code Churn Score |

## Notes

- One item can count for more than one metric.
- The changes since the tag `baseline` are the fifteen limits (KF-MUT) and `new_code.py` (KF-NEW).
- Package facts (known weaknesses, newer versions) were read on 30 December 2026 and change over time.
- Quality Audit Trail, Audit Trail Verification and Path Execution Trace count what the tools record, so they read 100% and no planted item lowers them.
- Hidden Relationship Mapping reads 45 indirect packages for 15 direct ones. Real-Time Alerting reads `renovate.json`.
