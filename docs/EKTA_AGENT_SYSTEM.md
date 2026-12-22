# EKTA Agent System

**Status:** PROPOSED architecture and operating contract. Related: docs/EKTA_UNIVERSE/ARCHITECTURE.md and docs/EKTA_STUDIO/ARCHITECTURE.md.

## Purpose
Coordinate specialist work over canonical engineering knowledge. The first release is a governed plan-and-review workflow, not an assertion that autonomous execution exists.

## Roles
| Agent | Responsibility | Output |
|---|---|---|
| Coordinator | classify request, build DAG, route work | traceable plan |
| Researcher | inspect primary sources and extract claims | source register / findings |
| Architect | map requirements, interfaces and risks | architecture proposal / ADR draft |
| Builder | prepare additive code and documentation changes | patch / staged worktree |
| Tester | define and run approved checks | test evidence |
| Reviewer | inspect scope, security and regressions | review report |
| Librarian | maintain IDs, taxonomy and navigation | catalog / provenance updates |

## Task contract
Every task carries task_id, agent_id/version, schema_version, objective, canonical repository revision, source references, inputs, outputs, acceptance criteria, allowed/denied capabilities, risk class, approval reference, timeout, correlation/idempotency IDs, status, outcome and evidence references.

## Lifecycle
REQUEST → CLASSIFY → RETRIEVE → PLAN → REVIEW_PLAN → APPROVE → EXECUTE → VERIFY → HUMAN_REVIEW → HANDOFF.
A plan is not execution. A successful process exit is not proof of correctness. Record command, environment, revision, output and evidence for each PASS.

## Capability boundaries
Initial allowlist: read canonical files, search local knowledge, draft plans/ADRs/docs/patches, inspect test definitions. Deny by default: arbitrary shell, secret access, unrestricted network, protected-branch writes, merge/release, publication, USB/serial/GPIO or physical actuation. Unknown capability means denied.

Human approval is required before repository writes, dependency installation, untrusted code execution, external network writes, publication, merge/release and hardware access. Approval binds to exact action, target, revision, scope and expiry.

## Provenance and failure handling
Canonical knowledge remains in Git. Agent memory, caches, vector indexes and job state are derived data. Findings cite exact source paths/revisions. Use explicit states QUEUED, PLANNED, AWAITING_APPROVAL, RUNNING, SUCCEEDED, FAILED, CANCELLED and BLOCKED. Retry only idempotent operations or those with documented compensation.

## Implementation boundary
Current runtime provides read-oriented knowledge services and staged workspace operations. This change does not add an autonomous execution engine, plugin sandbox, credential broker, durable agent queue or hardware control. Those remain NOT IMPLEMENTED pending separate design, tests and review.
