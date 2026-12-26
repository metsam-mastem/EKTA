# AERIS Verification, Validation & Assurance Plan

**Document ID:** AERIS-VV-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Reference basis

This plan adapts relevant engineering practices from:
- NASA NPR 7150.2D — NASA Software Engineering Requirements.
- NASA-STD-8739.8B — Software Assurance and Software Safety.
- NASA-HDBK-2203 — NASA Software Engineering Handbook.
- NASA Systems Engineering Handbook, Revision 2.
- EKTA `docs/REFERENCE_ASSURANCE/ASSESSMENT_PROTOCOL.md`.
- OpenSSF Scorecard and SLSA supply-chain guidance.
- Nature research on reproducible computational systems and software review.

This is a tailored engineering process for AERIS, not a claim of NASA compliance, certification or endorsement. Applicability and tailoring must be documented for each product risk class.

## 2. Independent assurance

Implementation and assurance are separate responsibilities. A reviewer who authored a change cannot be its sole independent acceptance authority. When an independent specialist or runtime is unavailable, the result must be marked NOT RUN or BLOCKED rather than simulated as an independent review.

## 3. Traceability chain

Every requirement must map bidirectionally:

`Stakeholder Need → System Requirement → Architecture Element → Interface/Schema → Code Change → Test Case → Evidence → Release`

Requirements without a source or explicit derived rationale are rejected as untraced. Tests without a requirement or risk rationale are reviewed for necessity. A requirement without a verification method is incomplete.

## 4. Two independent feedback loops

### Verification loop
Question: Was the system built according to its specified requirements?

Methods: schema validation, unit tests, property tests, integration tests, static analysis, security tests, performance tests, recovery drills and exact-commit CI.

### Validation loop
Question: Does the delivered system solve the intended operational problem in its target environment?

Methods: representative user tasks, real source collections, clean-environment reproduction, workload benchmarks, usability checks and operational acceptance.

Neither loop substitutes for the other.

## 5. Required quality gates

| Gate | Required evidence | Failure disposition |
|---|---|---|
| G0 — Scope | charter, context, non-goals, risk class | BLOCKED |
| G1 — Requirements | atomic requirements, traceability, acceptance rules | FAIL/BLOCKED |
| G2 — Architecture | ownership crosswalk, interfaces, ADRs, threat model | FAIL |
| G3 — Implementation | code review, static checks, dependency/license review | FAIL/NOT RUN |
| G4 — Verification | unit, property, integration, security and contract tests | FAIL/NOT RUN |
| G5 — Recovery | restart, crash, duplicate delivery, timeout and cancellation tests | FAIL/NOT RUN |
| G6 — Validation | representative end-to-end task and clean environment | FAIL/NOT RUN |
| G7 — Release | immutable artifact, SBOM, provenance, digest, release notes | BLOCKED |
| G8 — Operations | monitoring, rollback, incident and maintenance plan | BLOCKED |

No gate is passed by a documentation statement alone.

## 6. Test strategy

Use test-first implementation:
- RED: add a test that demonstrates the missing or incorrect behavior.
- GREEN: implement the smallest behavior that satisfies the test.
- REFACTOR: simplify without changing externally observable behavior.
- Re-run focused tests after each behavioral change.
- Run the repository's full applicable suite before release.

Test distribution should favor fast unit/property tests, with fewer integration tests and a small set of critical end-to-end tests. Avoid mock-heavy tests that verify call sequences rather than outcomes.

## 7. Reliability and fault injection

Mandatory scenarios:
- process termination between state write and event append;
- event append failure and disk full;
- corrupted/truncated journal;
- stale RUNNING lease after worker crash;
- duplicate task delivery;
- duplicate side-effect request;
- worker timeout and cancellation race;
- network partition and reconnection;
- source mutation during scan;
- symlink/path traversal and archive bomb;
- malformed adapter output;
- secret-bearing task payload;
- quota exhaustion;
- concurrent writes to shared canonical resources.

## 8. Reproducibility

Every verification bundle records:
- exact commit and source revision;
- OS, architecture and runtime versions;
- dependency lockfiles and package versions;
- exact command and parameters;
- input fixture hashes;
- environment profile;
- logs, outputs and exit status;
- test IDs and requirement IDs;
- reviewer and timestamp.

Run critical workflows in a clean, reproducible environment. Containers are a reproducibility tool, not a complete security boundary.

## 9. Metrics and thresholds

Do not invent numeric thresholds before measuring a representative workload. Baseline latency, throughput, memory, CPU, disk use, recovery time and error rates. Set acceptance thresholds from explicit product requirements and risk analysis, then freeze them before the qualification run.

## 10. Corrective action

Each deviation receives an ID, severity, affected requirement, evidence, owner, root-cause analysis, correction, regression test and retest record. Preserve failed evidence; never overwrite it with a later pass.
