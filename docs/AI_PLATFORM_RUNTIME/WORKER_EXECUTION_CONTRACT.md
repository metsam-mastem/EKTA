# Worker Execution Contract

**Document ID:** EKTA-AIPR-WORKER-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## Responsibility boundary

A worker is an isolated execution endpoint for a typed task. It is not synonymous with an agent, model, tool, workflow or scheduler.

- Model: generates or transforms inference output.
- Agent: applies a bounded control loop using model, state and authorized tools.
- Tool: one declared capability operation.
- Workflow: dependency graph and task coordination.
- Worker: execution process/runtime that accepts and performs a task.
- Scheduler: chooses when and where a task runs.
- Broker: enforces grants, isolation and execution policy.

EKTA's Plugin Orchestration remains the authority for tool manifests, capability grants and workflow planning. This contract defines the worker boundary only.

## Required worker manifest

| Field | Requirement |
|---|---|
| worker_id / version | Stable identifier and semantic version |
| runtime / platform | Runtime family, OS and architecture |
| accepted_task_types | Explicit allowlist |
| input_schema / output_schema | Versioned schema references |
| capabilities | Declared, never self-granted |
| permissions | Filesystem, network, process and device scopes |
| isolation | In-process trusted, subprocess sandbox, container, remote worker or manual handoff |
| resource_budget | CPU, memory, GPU, disk, tokens and wall-clock |
| lifecycle | queued, starting, running, cancelling, succeeded, failed, cancelled, timed_out |
| idempotency | Key and duplicate-submission behavior |
| cancellation | Cooperative signal and hard timeout policy |
| evidence | Input digest, worker revision, logs, output digest and validation result |
| health | Ready, degraded, unavailable |

## Execution sequence

SUBMIT → VALIDATE → AUTHORIZE → SCHEDULE → START → EXECUTE → COLLECT → VERIFY → RECORD

A failure at validation or authorization must prevent execution. Retries are allowed only when the task is idempotent or has an explicit compensation strategy. Shared mutable resources require locks or serialized execution.

## Security requirements

- Deny by default; grant least privilege per task and resource.
- Never pass raw secrets through model context or task logs.
- Treat task payloads, model-generated arguments, files and worker outputs as untrusted.
- Enforce filesystem allowlists, path containment, network egress policy and resource limits outside the worker.
- Require explicit human approval for publishing, deployment, merge, deletion, payment, credential mutation and device actuation.
- Record approval scope, actor, target, expiry and policy revision.
- No dynamic code loading from registry metadata.

## Initial deployment profiles

1. local_inline: deterministic, bounded, trusted internal function; no external process.
2. local_subprocess: isolated local process with explicit path and environment allowlists.
3. container: immutable image digest, restricted mounts, non-root user and bounded network.
4. remote_worker: authenticated mutually trusted endpoint with signed task envelope and replay protection.
5. manual_handoff: instructions and artifacts for a human-operated external application.

## Acceptance criteria

A worker integration is not AVAILABLE until schema validation, authorization-denial tests, timeout/cancellation tests, duplicate/idempotency tests, isolation tests, provenance capture and exact-revision CI are complete. Documentation or manifest registration alone is not executable capability.
