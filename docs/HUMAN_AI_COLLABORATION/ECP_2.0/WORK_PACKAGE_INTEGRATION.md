# ECP 2.0 ↔ EKTA Agent Task Integration

**Document ID:** EKTA-ECP-INTEGRATION-0002  
**Status:** IMPLEMENTATION CONTRACT

## 1. Ownership boundary

ECP Request Contract is the interaction/intake envelope. The canonical execution task remains schemas/agent-task.schema.json. ECP does not replace the Agent Task schema and must not fork its capability vocabulary, lifecycle or evidence contract.

The ECP request retains user intent, commercial priority, scope, exclusions, constraints, assumptions, risk class and approval references. The Agent Task is a bounded execution projection carrying task identity, objective, requested capabilities, inputs, acceptance criteria, dependencies, approval ID, status and evidence.

## 2. Field mapping

| ECP request | Canonical Agent Task | Mapping rule |
|---|---|---|
| request_id | task_id | Use as stable correlation ID when no explicit task_id exists; validate canonical ID pattern. |
| task_id | task_id | Preferred execution task identifier. |
| objective | objective | Preserve verbatim; satisfy Agent Task length constraints. |
| context_refs[] | inputs[].reference | Each reference becomes a typed input with kind context_ref. |
| repository | inputs[] | Preserve repository, branch and base SHA as a revision-pinned reference. |
| allowed_actions[] | requested_capabilities[] | Map only through an explicit, reviewed capability crosswalk. Never infer capability names. |
| acceptance_criteria[] | acceptance_criteria[] | Preserve; canonical minimum length still applies. |
| dependencies[] | depends_on[] | Preserve stable task IDs. |
| single approval_refs[] item | approval_id | Only if the target workflow supports one approval ID; multiple references remain in ECP context. |
| evidence_refs[] | evidence[] | Convert to reference evidence with status NOT_RUN until independently evaluated. |
| status | status | Use the explicit status projection below. |
| risk_class, denied_actions[], commercial profile, scope/exclusions | ECP envelope / policy context | Retain alongside the task; do not silently discard or encode as capabilities. |

## 3. Status projection

| ECP | Agent Task |
|---|---|
| PLANNED | PLANNED |
| AWAITING_APPROVAL | PROPOSED |
| RUNNING | RUNNING |
| PASS | PASS |
| FAIL | FAIL |
| NOT RUN | NOT_RUN |
| BLOCKED | BLOCKED |

The canonical Agent Task uses NOT_RUN (underscore); ECP user-facing reporting uses NOT RUN (space). The projection is implemented in tools/validate_ecp.py and tested by tests/test_ecp_validation.py.

## 4. Capability safety

The Agent Task schema requested_capabilities enum is authoritative. ECP allowed_actions is an intent declaration, not a grant. A reviewed mapping is required for every action. Unknown, denied, or ambiguous actions block task projection. The registry orchestration/agents.yml and Plugin Orchestration remain authoritative for whether an agent/tool can perform a capability.

## 5. Approval semantics

ECP approval references do not themselves authorize execution. Approval must be validated against exact actor, action, target, branch/revision, scope and expiry. The existing Agent System and canonical approval gate remain authoritative.

## 6. Non-lossy handoff

A task handoff must carry both: (1) the canonical Agent Task envelope; and (2) a reference to the complete ECP request envelope and its revision. If the execution adapter cannot preserve ECP-only fields, it must retain the ECP request as a linked input/context reference. No silent lossy conversion is permitted.

## 7. Runtime projection adapter

The pure adapter is implemented in runtime/ekta_runtime/ecp_adapter.py as project_request(). It validates the ECP envelope, requires an explicit allow_actions-to-capabilities map, rejects unmapped actions and multiple approval references, projects status values, and validates the resulting task against schemas/agent-task.schema.json. It always carries the complete ECP envelope as a linked input reference so risk class, denied actions, scope and commercial metadata are not silently discarded.

The adapter only creates a typed Agent Task envelope. It does not validate approval authority, grant capabilities, invoke tools, execute tasks, or mutate repository state. Existing Agent System and Plugin Orchestration controls remain authoritative.

## 8. Verification

The CI validator checks both JSON Schemas and verifies that every ECP status maps to a status supported by the canonical Agent Task schema. Unit tests cover valid/invalid request contracts, status projection, Skill metadata/reference resolution, fail-closed capability mapping, approval cardinality and non-lossy ECP context linkage.
