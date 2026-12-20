# ASEA Evaluation, Verification, Validation and Assurance

## Evaluation dimensions
Select measures from actual system requirements. No single score is sufficient for all system types.

| Dimension | Candidate measures | Measurement considerations |
|---|---|---|
| Functional performance | Throughput, capacity, accuracy, response time | Workload, boundary and operating conditions |
| Timing | Latency, jitter, deadline miss rate | Clock source, sampling and percentile |
| Reliability | Failure rate, MTBF where statistically justified | Population, exposure and confidence interval |
| Availability | Uptime ratio, outage duration | Service boundary and observation window |
| Maintainability | MTTR, repair success, diagnostic coverage | Skill, tools, spares and repair conditions |
| Safety | Hazard severity, likelihood, risk controls | Applicable domain standard and competent review |
| Security | Attack surface, control coverage, vulnerability exposure | Threat model, version and test scope |
| Resilience | Recovery time, recovery point, degraded operation | Fault model and injected failure |
| Interoperability | Interface conformance, compatibility | Protocol/version/profile and test vectors |
| Resource efficiency | Energy, CPU, memory, bandwidth, material | Instrument accuracy and workload |
| Lifecycle economics | CAPEX, OPEX, TCO, cost per output | Time horizon, discounting and assumptions |
| Sustainability | Material use, repairability, reuse, end-of-life | System boundary and lifecycle assessment method |

MTBF is not a direct guarantee of an individual unit's lifetime. Availability estimates require explicit assumptions about repair, redundancy and observation conditions.

## Verification methods
Use inspection, analysis, demonstration, test, formal proof or model checking where suitable, and simulation with model credibility and validation stated.

Every verification record must link to the exact requirement, configuration, procedure, environment, expected result, observed result and evidence.

## Validation
Validation asks whether the system solves the intended problem for the intended stakeholders in the intended environment. It may include operational trials, user evaluation, field testing, representative workloads and acceptance review.

A successful unit test, integration test or conformance test does not alone validate the complete system.

## Risk and failure analysis
Use methods appropriate to context: hazard analysis, FMEA/FMECA, fault-tree analysis, event-tree analysis, threat modeling, reliability block diagrams, failure injection, recovery testing, supply-chain and obsolescence analysis.

Record scope, assumptions, severity/likelihood scales, controls, residual risk, owner and review date. Do not invent risk scores without a defined method.

## Evidence quality
Classify evidence by type: normative requirement or standard; official technical documentation; peer-reviewed research; reproducible experiment or benchmark; independent field evidence; vendor/supplier claim; expert interpretation; unverified hypothesis.

Evidence records include source identity, exact location, publication/version date, access date, claim supported, extraction method, license constraints and review status.

## Acceptance package
Include approved requirements baseline; architecture and interface baseline; risk/hazard records; configuration and bill of materials/software inventory; verification matrix and test reports; validation report and stakeholder acceptance; security/privacy assessment; operating, maintenance and recovery instructions; unresolved deviations and residual risk; release decision and accountable authority.

ASEA does not certify systems or replace qualified safety, regulatory, cybersecurity or domain assurance processes.
