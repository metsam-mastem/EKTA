# ADR-0001: Establish the EKTA Engineering Fabric

- **ID:** EKTA-ADR-EEF-0001
- **Status:** PROPOSED — owner approval required
- **Date:** 2026-12-11
- **Decision scope:** cross-subsystem integration architecture
- **Supersedes:** none

## Context

EKTA's current mainline already defines a Shared Knowledge Control Plane in `docs/UNIFIED_ARCHITECTURE.md` and contains independent contracts for taxonomy, knowledge records, graph relations, evidence, traceability, plugins, agents, workstreams, projects and runtime APIs.

These assets establish substantial foundations, but no single cross-cutting participant contract currently describes how subsystems identify themselves, publish capabilities, declare interface compatibility and dependencies, exchange provenance-bearing data, request permission, coordinate execution and return verifiable outcomes.

Creating another runtime service or registry that duplicates existing manifests would increase coupling and create competing sources of truth.

## Decision proposed

Establish **EKTA Engineering Fabric (EEF)** as the shared integration-contract architecture that realizes the existing Shared Knowledge Control Plane.

EEF is:
- a logical architecture and a versioned set of contracts;
- implemented initially inside the existing Modular Monolith;
- adapter-based at subsystem boundaries;
- compatible with local-first and Git-native canonical sources;
- designed for later process isolation only when justified by evidence.

EEF is not:
- a new database or canonical content store;
- a replacement for the Knowledge Runtime, typed graph, evidence model, plugin/agent manifests or workstream registry;
- a mandatory microservice/event-bus architecture;
- an authorization grant or automatic execution mechanism.

## Considered options

1. **Continue with point-to-point integrations only.** Lowest initial change, but repeats identity, version, permission and evidence handling across every integration.
2. **Create a new central service and registry.** Provides a single endpoint but duplicates runtime and registry responsibilities and introduces premature operational coupling.
3. **Define a shared contract fabric with adapters.** Reuses existing runtime and registries, standardizes cross-cutting behavior, and permits gradual adoption.

Option 3 is recommended.

## Consequences

### Positive
- Stable participant identity and explicit ownership boundaries.
- Reusable capability, interface, dependency and provenance contracts.
- Consistent authorization and human-approval boundaries.
- Incremental integration without restructuring specialist subsystems.
- Measurable compatibility and verification gates.

### Costs and risks
- Contract versioning and adapter maintenance become explicit responsibilities.
- Existing subsystem manifests may need reference mappings.
- A poorly governed registry could become a duplicate source of truth.
- Distributed workflows require idempotency, reconciliation and failure-state design.

### Controls
- Existing subsystem-specific schemas remain authoritative.
- EEF stores references and integration metadata, not copies of subsystem internals.
- No participant is considered compatible or validated without exact-version evidence.
- No network, execution or canonical-write capability is enabled by registration alone.
- Additive migration only; no mass moves, renames or service extraction.

## Implementation sequence

1. Approve this ADR and the EEF 0.1 architecture foundation.
2. Validate the participant schema and vocabulary in CI.
3. Map existing registries and manifests to participant references without changing their ownership.
4. Select one read-only integration pilot and define its adapter contract.
5. Add contract, permission, provenance and failure-path tests before enabling invocation.

## Reversibility

The foundation is documentation and schema-only. It can be revised without data migration. Any later runtime or registry migration requires a separate ADR, compatibility mapping, rollback plan and evidence.

## Decision record

No approval is implied by this proposal's presence in the repository. Record owner approval and date here only after an explicit decision.
