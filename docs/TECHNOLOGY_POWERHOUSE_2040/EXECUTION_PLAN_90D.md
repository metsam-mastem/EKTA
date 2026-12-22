# TP2040 — First 90-Day Execution Plan

**Document ID:** EKTA-TP2040-EXEC-0001  
**Version:** 0.1.0  
**Status:** PROPOSED execution backlog; no task is marked complete

## Operating constraints

- Work in a reversible, low-cost sequence.
- No unapproved purchase, subscription, hiring, cloud spend, deployment or physical actuation.
- Use available equipment and open-source tools after license/security review.
- Keep ACNF and Hybrid Fabric Lab independent.
- Record evidence and blockers; do not report assumed success.
- Prefer one customer segment and one workload over broad platform claims.

## Work packages

| ID | Window | Work package | Deliverable | Acceptance |
|---|---|---|---|---|
| WP-01 | Days 1–7 | Baseline capability and asset inventory | Capability baseline | Each item has status, evidence and owner |
| WP-02 | Days 1–15 | Vendor/competitor landscape | Source-backed comparison | Claims separated by evidence type |
| WP-03 | Days 5–20 | Customer discovery preparation | Interview protocol and segment list | Questions test current behavior and budget |
| WP-04 | Days 15–30 | Customer interviews | Interview synthesis | Repeated pain and buyer evidence recorded |
| WP-05 | Days 20–35 | Product hypothesis selection | Decision record | Weighted criteria with evidence and unknowns |
| WP-06 | Days 30–45 | Technical architecture | Requirements, interfaces and threat model | Reviewable architecture and test plan |
| WP-07 | Days 40–65 | Software prototype | Resource inventory and workload runner | Reproducible on stated environments |
| WP-08 | Days 50–70 | Benchmark harness | Workload suite and result schema | Raw results, configuration and limitations |
| WP-09 | Days 65–80 | User evaluation | Usability/value findings | User task and baseline comparison |
| WP-10 | Days 70–85 | Cost and commercial model | Unit economics and pricing hypotheses | Assumptions explicit; downside modeled |
| WP-11 | Days 85–90 | Continue/pivot/stop review | Gate decision and next backlog | Evidence-linked decision signed by owner |

## Suggested interview questions

1. What task are you trying to complete and how often?
2. What tools and hardware do you use today?
3. Where does time, money, reliability or energy get lost?
4. What workaround exists and what does it cost?
5. Who owns the budget and approval?
6. What would a successful pilot have to demonstrate?
7. What would prevent adoption?
8. What data, security, deployment or support constraints apply?
9. Have you paid for a solution or attempted to build one?
10. What would make you reject the proposed approach?

Avoid leading questions such as asking whether the customer likes the idea. Seek evidence of past behavior, budget and consequences.

## Prototype acceptance contract

The first demonstrator should:
- Run locally on documented supported hardware.
- Inventory only explicitly supported resources and avoid unsafe privileged probing.
- Record OS, driver, runtime, tool and hardware versions.
- Execute at least two documented workloads appropriate to the selected segment.
- Record input, output, configuration, duration and error state.
- Report latency/throughput and memory use; power only when measured with a stated instrument/method.
- Preserve raw output and generate a reproducible report.
- Fail clearly when a device or metric is unsupported.
- Make no universal compatibility or performance claim.

## TEIR evidence loop

Baseline → Test → Evaluate → Identify deviation → Correct → Retest → Final validation.

Each test record must include test ID, requirement, revision, environment, command/procedure, expected result, actual result, evidence path, status (PASS/FAIL/NOT RUN/BLOCKED), reviewer and timestamp.

## Current execution status

All work packages: NOT_STARTED. No customer interviews, prototype execution, benchmark, cost validation or commercial pilot are evidenced by this package.
