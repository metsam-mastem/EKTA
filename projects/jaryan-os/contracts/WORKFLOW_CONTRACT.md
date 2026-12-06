# Workflow Contract
**Contract:** JOS-CON-WORKFLOW-0001 | **Version:** 0.1.0 | **Status:** PROPOSED

A workflow is a versioned directed graph containing typed capability nodes and explicit control nodes. Each node has stable ID, input/output port schemas, retry policy, timeout, resource budget and failure policy.

## Node classes
Trigger/Input/Output; capability invocation; agent task; condition/switch; map/reduce/parallel group; approval gate; wait/event subscription; validation/assertion; compensation/cleanup.

## Graph rules
- Every edge connects compatible typed ports.
- Required inputs supplied or declared defaults.
- Cycles rejected in DAG mode; state-machine workflows declare loop bounds and termination rules.
- Side effects labeled with idempotency and compensation behavior.
- Secrets flow only through secret references, never ordinary text payloads.
- Each node has explicit retry and timeout semantics; non-idempotent operations are not blindly retried.
- Workflow and capability versions pinned for reproducible runs.

## Lifecycle
DRAFT → VALIDATED → APPROVED (when required) → QUEUED → RUNNING → SUCCEEDED | FAILED | CANCELLED | BLOCKED. Resume requires compatible checkpoint and policy re-evaluation.

## Evidence
Record workflow ID/version, input hashes, node attempts, capability/runtime versions, principal, policy decisions, approvals, output/artifact hashes, validation results and terminal status. Redact secrets and sensitive payloads.

## Safety
Human approval required for destructive changes, external publication, financial transactions, production deployment, physical device actuation, security-sensitive changes and safety-relevant engineering decisions. A workflow cannot approve its own approval gate.
