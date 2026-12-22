# ORCHESTRATION-ATLAS — Reference Architecture

**Document ID:** EKTA-OA-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. System context

ORCHESTRATION-ATLAS is a cross-domain architecture and knowledge layer. Runtime execution remains owned by existing EKTA services and external specialist engines. The project defines common concepts, typed contracts, integration profiles and verification criteria.

## 2. Logical planes

### 2.1 Knowledge and governance plane
- Canonical taxonomy and concept identities.
- Source provenance, licensing and evidence.
- Tool, engine, protocol and standard research records.
- Architecture decisions and compatibility constraints.
- Maturity and verification status.

### 2.2 Control plane
- Intake and task classification.
- Workflow validation and dependency planning.
- Capability resolution and policy evaluation.
- Approval and resource-lock coordination.
- Job lifecycle and state transitions.
- Audit events and evidence linkage.

The existing EKTA Plugin Orchestration subsystem is the canonical starting point for this plane.

### 2.3 Execution plane
- Local process and CLI adapters.
- In-process trusted adapters.
- Isolated subprocess/container workers.
- Remote workstation and edge workers.
- AI model and agent runtimes.
- Industrial and hardware gateways.

Execution adapters must not be loaded or invoked solely because they appear in a registry.

### 2.4 Resource plane
- CPU, GPU, NPU and accelerator inventory.
- Memory, storage and bandwidth.
- Device availability and exclusive locks.
- Power, thermal and timing budgets.
- Cost, quotas and execution budgets.

### 2.5 Observability and assurance plane
- Structured logs, metrics and traces.
- Workflow and task state history.
- Evidence artifacts and hashes.
- Test, validation and benchmark results.
- Failure classification and recovery records.

## 3. Domain decomposition

| Domain | Orchestration concern | Existing EKTA owner to reuse |
|---|---|---|
| Software | Builds, CI/CD, services, processes | Runtime, workstreams, project registries |
| AI | Models, agents, tools, inference routing | Agent Ecosystem, Plugin Orchestration |
| Data | Ingestion, ETL, lineage, indexing | Data/runtime and knowledge ingestion |
| Infrastructure | Containers, hosts, clusters, IaC | Deployment and runtime integrations |
| Network | Service discovery, messaging, routing | Network/communication knowledge |
| Hardware | Devices, compute, power, firmware | HES |
| Robotics | Sensor, perception, planning, actuation | Robotics/manufacturing domain |
| Industrial | PLC, SCADA, MES, OT protocols | HES and industrial research |
| Human operations | Approval, review, handoff, intervention | Existing governance and workstream system |

## 4. Core contracts

The reference model uses the following conceptual entities. These are not new canonical EKTA schemas until a schema review and namespace decision is completed.

- `OrchestrationDomain`
- `OrchestratorProfile`
- `EngineProfile`
- `AdapterProfile`
- `Capability`
- `WorkflowDefinition`
- `WorkflowRevision`
- `TaskDefinition`
- `Dependency`
- `ResourceRequirement`
- `ExecutionEnvironment`
- `PolicyDecision`
- `ApprovalRecord`
- `ExecutionJob`
- `ExecutionAttempt`
- `EventRecord`
- `StateSnapshot`
- `EvidenceArtifact`
- `VerificationResult`

Canonical IDs, field conventions and schemas must be reconciled with existing EKTA registries before implementation.

## 5. Workflow lifecycle

`DISCOVER → DEFINE → VALIDATE → PLAN → AUTHORIZE → DISPATCH → EXECUTE → OBSERVE → VERIFY → RECORD`

Planning must remain side-effect-free. Authorization must be evaluated at dispatch time, not inferred from a workflow manifest. Every attempt must retain immutable input references, revision, actor, policy result, resource allocation, output references and evidence.

## 6. Workflow representations

- DAG: dependency and parallel-wave planning.
- State machine: lifecycle, retries, cancellation and compensation.
- Event flow: asynchronous triggers and message-driven execution.
- Resource graph: resource requirements, contention and locks.
- Data lineage graph: input/output and transformation provenance.
- Control loop: observe, compare, decide and actuate under bounded policy.

These representations are complementary; none is a universal replacement for the others.

## 7. Deployment topology

### Local
Single host, local storage, local runtime, no network dependency for declared offline workflows.

### Workstation
Local control plane with external tools and optional accelerator/model processes.

### Edge
Gateway plus constrained worker nodes; intermittent connectivity and bounded local autonomy.

### Cloud
Remote workers, managed queues or clusters, centralized policy and observability.

### Hybrid
Local control plane with optional remote execution. Connectivity loss must not silently widen permissions or cause duplicate non-idempotent execution.

## 8. Safety and security invariants

- Deny by default.
- Least privilege and explicit capability grants.
- Human approval for repository writes, deployment, publication and privileged actions.
- Hardware control and firmware flashing require target identity, safety preconditions, interlocks and explicit approval.
- Single-writer coordination for canonical files and registries.
- Idempotency keys for retryable side effects.
- Bounded retries, timeouts, resource budgets and cancellation.
- Treat external source, model and tool output as untrusted data.
- Never store credentials in manifests or Git.
- Preserve audit and evidence records.

## 9. Architecture decisions pending

1. Reuse current plugin workflow schema or introduce a narrowly scoped extension.
2. Select a durable job ledger backend only after local-runtime constraints are measured.
3. Define resource model and lock semantics before concurrent execution.
4. Define adapter contract compatibility and semantic versioning.
5. Define local-to-remote trust and identity model.
6. Define hardware safety boundary and interlock interface before any device-control adapter.

## 10. Implementation boundary

The first runtime increment should be a deterministic, plan-only orchestration facade over existing plugin planning services, if repository inspection confirms the current API is sufficient. It must not create a second scheduler, registry, approval authority or agent execution runtime.
