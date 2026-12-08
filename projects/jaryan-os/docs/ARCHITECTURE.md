# JARYAN OS — System Architecture
**Document:** JOS-ARCH-0001 | **Version:** 0.1.0 | **Status:** PROPOSED

## 1. Architectural stance
JARYAN OS is a federated, multi-paradigm computing environment. It separates experience, capability contracts, execution backends, data plane and governance plane. A shared experience does not require one implementation language, renderer, runtime or deployment topology.

## 2. Logical planes
1. **Experience:** classic desktop, responsive web, spatial 3D, graph canvas, command interface and agent console. All views address the same typed workspace/project state.
2. **Workspace:** projects, sessions, artifacts, layouts, task boards, context bundles and snapshots.
3. **Capability:** registry, discovery, manifests, compatibility resolution, lifecycle, installation and invocation.
4. **Orchestration:** workflow DAG/state machine, event bus, scheduler, retries, resumability, approvals and compensation.
5. **Agent:** identity, role, goals, plans, tool selection, memory scopes, delegation and evaluation.
6. **Runtime:** process, web, WASM, container, language, GPU, simulation and model runtimes behind adapters.
7. **Mathematical/spatial:** typed quantities, units, coordinate frames, geometry, transformations and graph algebra.
8. **Data/knowledge:** files, object metadata, relational data, graph relations, indexes and provenance.
9. **Integration:** APIs, MCP, events, device bridges, network protocols and external application adapters.
10. **Governance:** identity, authorization, policy engine, sandboxing, secrets, audit, budgets and approval.
11. **Resource:** CPU, GPU, RAM, storage, network, battery, thermal state and quotas.
12. **Host/kernel:** existing OS kernel, drivers, filesystem, process isolation, graphics and device services.

## 3. Core entities
- Workspace: user-defined environment with layout, capabilities, policies and project bindings.
- Project: isolated context, source-of-truth references, artifacts, tasks and lifecycle.
- Object: typed data with stable identity, schema, version and provenance.
- Capability: invocable operation with declared inputs, outputs, permissions and runtime requirements.
- App: packaged user experience composing capabilities; not the only unit of execution.
- Runtime: execution backend with lifecycle and isolation semantics.
- Workflow: versioned graph/state machine of capability invocations and control nodes.
- Agent: principal that plans and invokes authorized capabilities.
- Evidence: immutable record of inputs, tool/runtime versions, outputs, checks and timestamps.
- Policy: machine-evaluable rules for identity, scope, resources and approval.

## 4. Capability invocation lifecycle
Discover → Resolve version → Check compatibility → Authenticate principal → Authorize scopes → Allocate budget → Prepare sandbox → Validate inputs → Execute → Validate outputs → Record evidence → Release resources.
Failure at any gate returns a typed error and must not silently continue. Long-running invocations expose progress, cancellation and resumability where supported.

## 5. Runtime adapter model
An adapter implements probe, prepare, launch, inspect, stream, cancel, terminate, collect-artifacts and cleanup. It declares supported platforms, isolation level, resource controls and limitations. Initial targets: host process, web, WASI/WASM and Python/Node development environments. OCI containers and GPU execution follow after security and resource tests.

## 6. Data and identity
Canonical project artifacts remain portable files where practical. SQLite stores local indexes, sessions and operational metadata, not the only copy of user-authored knowledge. Every object has a stable ID, schema version, owner/project scope and provenance. Graph edges are typed and must resolve or be explicitly marked unresolved.

## 7. Mathematical and spatial semantics
Quantities carry dimensions and units; coordinate values reference declared frames; geometry declares coordinate system, units, precision and handedness. A visual UI position is never implicitly a physical engineering coordinate. Computation outputs retain solver version, assumptions, tolerances and input hashes.

## 8. Security boundaries
Default-deny invocation; no ambient agent access to host shell, filesystem or network; per-capability and per-project grants; short-lived credentials; isolation selected by threat model; secrets redacted from logs; human approval for destructive, external, financial, publication, device-control or safety-relevant operations; append-only audit events. Untrusted manifests and plugins are data, not instructions.

## 9. Deployment profiles
Local-first: one device and local services. Hybrid: local UI/execution plus optional remote models/services. Distributed: multiple execution nodes with explicit trust, identity and scheduling. Enterprise: centrally governed registry, identity, policy, audit and deployment. These are deployment profiles over shared contracts.

## 10. Quality attributes
Interoperability, portability, isolation, observability, recoverability, accessibility, low-resource operation, offline capability, deterministic validation, extensibility and backward-compatible contracts.
