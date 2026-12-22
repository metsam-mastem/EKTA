# EKTA Engineering Fabric (EEF)

**Architecture ID:** `EKTA-ARCH-EEF-0001`  
**Version:** `0.1.0`  
**Status:** PROPOSED — architecture foundation; owner approval required  
**Scope:** cross-subsystem integration contracts for EKTA  
**Canonical source:** this repository; subsystem-owned records remain authoritative

## 1. Purpose

The EKTA Engineering Fabric (EEF) defines the shared integration contracts that allow independently governed EKTA subsystems to discover, identify, address, connect, invoke, observe, verify, and deliver capabilities without duplicating their internal implementations.

EEF is the realization path for the logical **Shared Knowledge Control Plane** already described in [Unified Architecture](../../docs/UNIFIED_ARCHITECTURE.md). It is not a second control plane, a new database, a microservice, or a replacement for the existing runtime.

**Core invariant:** integrate through explicit contracts and adapters; do not integrate by copying data, merging ownership, or creating parallel implementations.

## 2. Problem addressed

EKTA already contains taxonomies, canonical knowledge, evidence and provenance records, typed graph relations, JSON Schemas, runtime APIs, plugin and agent manifests, workstream registries, execution workflows, specialist systems, and delivery pipelines.

The architectural gap is their common operational contract. The existence of these artifacts does not by itself guarantee that one subsystem can safely discover another subsystem's capabilities, determine its authority, negotiate compatible interfaces, enforce permissions, trace dependencies, or verify an operation's result.

EEF standardizes those cross-cutting interactions while preserving each subsystem's local authority.

## 3. Position in the system

```text
Experience Workspaces
DISCOVERY | ENCYCLOPEDIA | DECISION LAB | EXECUTION LAB
                         |
             Application / Runtime Facade
                         |
             EKTA ENGINEERING FABRIC
  Identity | Registry | Contracts | Capabilities
  Dependencies | Policy | Exchange | Evidence
  State | Observability | Delivery
                         |
       Existing subsystem adapters / interfaces
                         |
 Knowledge | Search | Graph | Evidence | EID | MUA
 VEL | VES | ECPS | UAPGE | JAF | Connectors | ...
                         |
      Subsystem-owned canonical sources and stores
```

The fabric is a logical architecture and a set of machine-readable contracts. Initial implementation remains inside the existing Python Modular Monolith. Adapters may later run out-of-process when a measured isolation, scaling, or deployment requirement justifies it.

## 4. EEF contract domains

| Domain | Required responsibility | Minimum contract |
|---|---|---|
| Identity & addressing | Stable identity and namespace boundaries | participant ID, owner, canonical source, version |
| Registry & discovery | Find registered participants and their interfaces | registry entry, lifecycle status, supported interfaces |
| Interface contracts | Define compatible requests, responses, events and errors | versioned schema or API contract |
| Capability model | Describe what a participant can provide or consume | capability IDs, inputs, outputs, constraints |
| Dependency model | Declare required participants and compatibility | dependency IDs, version ranges, optionality |
| Data exchange | Transfer typed data without losing provenance | envelope, content type, source revision, correlation ID |
| Policy & authorization | Constrain operations and data access | permission declarations, policy decision, approval gate |
| Execution coordination | Invoke work through a controlled boundary | operation ID, idempotency key, timeout, cancellation semantics |
| Evidence & traceability | Connect requests, decisions, operations, tests and outputs | trace IDs, evidence references, exact revision |
| State & observability | Expose lifecycle and operational outcomes | health, readiness, timestamps, structured events |
| Delivery & compatibility | Package and evolve interfaces safely | semantic version, compatibility declaration, release evidence |

These domains are contract responsibilities, not a requirement for eleven services.

## 5. Participant model

An EEF participant may be a subsystem, runtime, interface, data store, toolchain, agent, external system, or delivery target. The participant describes an integration boundary; it does not redefine the participant's internal data model.

Each registered participant must identify:
- stable participant ID and owning subsystem;
- lifecycle and implementation status;
- canonical source and authority boundary;
- provided and consumed capabilities;
- versioned interfaces and referenced schemas;
- declared dependencies and permission requirements;
- execution modes and operational constraints;
- verification and provenance references.

Use the [participant schema](../../schemas/engineering-fabric-participant.schema.json). Existing plugin manifests, agent profiles, workstream registries, project manifests, and subsystem schemas remain authoritative for their own entity types. EEF references them rather than copying their fields into a competing registry.

## 6. Interaction contract

A cross-subsystem operation follows this sequence:

1. **Resolve** participant identity and lifecycle status.
2. **Negotiate** interface version and validate input against its schema.
3. **Authorize** the requested capability and required permissions.
4. **Evaluate policy** including human approval where the operation is consequential.
5. **Execute** through the participant's declared adapter and isolation mode.
6. **Capture** output, errors, timing, source revision and correlation identifiers.
7. **Validate** output and required evidence against acceptance criteria.
8. **Publish** a result reference; do not silently promote canonical knowledge or merge code.
9. **Reconcile** state and emit an auditable outcome.

A failed, denied, timed-out, or unverified operation must remain distinguishable from a successful operation.

## 7. Data authority and consistency

- Git-native canonical records remain authoritative where the repository already defines them as canonical.
- A subsystem retains ownership of its own canonical records and internal state.
- Search indexes, graph exports, caches, event projections, dashboards and API views are derived unless a reviewed decision explicitly establishes otherwise.
- Cross-subsystem references use stable IDs and versioned contracts, not copied mutable records.
- Every exchanged artifact carries provenance sufficient to identify its source, revision/version, and transformation.
- No global transaction is assumed. Cross-subsystem workflows use explicit states, idempotency, retries, compensating actions where appropriate, and reconciliation.
- Unresolved references and incompatible versions are reported as explicit findings.

## 8. Security and execution boundaries

Registration does not grant permission to execute. A capability declaration is not an authorization grant.

The initial EEF foundation is metadata and contract design. It does not introduce shell execution, arbitrary file access, network exposure, secret access, device control, canonical write access, or autonomous publishing.

Before enabling an operation, the implementation must define least-privilege permissions, identity/authentication, authorization policy, input validation, resource limits, timeouts, audit events, secret handling, isolation, failure handling and human approval requirements. External participants must be treated as untrusted across the adapter boundary.

## 9. Adoption sequence

| Stage | Scope | Exit criteria |
|---|---|---|
| EEF 0.1 — Contract foundation | Architecture, participant schema, vocabulary, ADR | Owner decision; schema validator and contract tests |
| EEF 0.2 — Registry and discovery | Registry read model and participant validation | Existing participants can be represented without duplicated authority |
| EEF 0.3 — Adapter boundary | Read-only capability invocation and typed exchange | Contract, permission and provenance tests pass |
| EEF 0.4 — Governed execution | Approval gates, idempotency, audit and evidence handoff | Negative-path and recovery tests pass |
| EEF 0.5 — Delivery integration | Version compatibility and release evidence | Reproducible integration tests across selected participants |

Semantic search, a graph database, an event broker, microservices, and a global data store are not prerequisites. Each requires a separate measured need and decision.

## 10. Initial integration candidates

The following are candidate integration boundaries, not claims of EEF compatibility or readiness:

- Knowledge Runtime: repository facade, search, graph and read APIs.
- Taxonomy and schemas: shared semantic and validation contracts.
- Evidence and traceability: provenance and verification references.
- EID: bounded electronics-identification capabilities.
- MUA / UMSF / VEL / VES / ECPS: specialist modeling and validation contracts.
- Plugin and agent ecosystem: capability declarations and governed invocation.
- UAPGE and JAF: application packaging and Android-specific build capabilities.
- Social connectors and capture workflows: external-source acquisition under explicit permissions.

Each candidate requires an adapter contract, ownership mapping, compatibility review and test evidence before being marked CONTRACTED or VALIDATED.

## 11. Acceptance criteria for EEF 0.1

- EEF is explicitly subordinate to the existing Unified Architecture and Modular Monolith decision.
- No existing subsystem, schema, runtime or registry is replaced or duplicated.
- Participant identity, authority, capability, interface, dependency, permission and evidence fields are defined.
- Registration is separated from authorization and implementation readiness.
- Canonical and derived data boundaries are explicit.
- Failure, unknown, blocked and not-run states are representable.
- The participant schema validates under JSON Schema Draft 2020-12.
- No claim of runtime integration or production readiness is made by this documentation/schema foundation.

## 12. Governance

The architecture and ADR remain PROPOSED until owner approval. Implementation status is separate from architecture status. A participant may not be marked VALIDATED without exact-revision test evidence. Changes must follow `AGENTS.md`, the TEIR workflow, and the repository's non-destructive PR policy.

## Related authorities

- [Unified Architecture](../../docs/UNIFIED_ARCHITECTURE.md)
- [Runtime Architecture](../../docs/RUNTIME_ARCHITECTURE.md)
- [Knowledge Architecture](../../docs/KNOWLEDGE_ARCHITECTURE.md)
- [Traceability Model](../../docs/TRACEABILITY_MODEL.md)
- [Quality and Evidence](../../docs/QUALITY_AND_EVIDENCE.md)
- [Architecture Decision Record](ADR-0001-engineering-fabric.md)
