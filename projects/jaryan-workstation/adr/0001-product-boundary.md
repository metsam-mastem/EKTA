# ADR-0001: JARYAN Workstation Product Boundary

- Status: Accepted for implementation baseline
- Date: 2026-12-11
- Decision owner: Repository owner
- Scope: projects/jaryan-workstation

## Context

EKTA already contains the independent JARYAN OS project, whose scope is a broad computational environment and runtime fabric. The new JARYAN Workstation product targets a practical local-first engineering workstation delivered across repository, Web, Android, Linux Runtime and a parallel OS track. Creating overlapping product roots without an explicit boundary would duplicate runtime and governance concepts.

## Decision

1. Establish projects/jaryan-workstation as the productized workstation/control-plane implementation.
2. Preserve projects/jaryan-os as an independent computational-environment project.
3. Treat the OS delivery target as a parallel research and engineering track; it is not an MVP prerequisite.
4. Reuse JARYAN OS concepts only through pinned, versioned contracts and explicit adapters.
5. Keep Android, Web and Linux clients independent deployable targets over shared API contracts.
6. Keep local-first operation as the default. Remote execution/model services are optional adapters.
7. No device wipe, unlock, flash, partition write or firmware operation is authorized by this ADR.

## Consequences

- Workstation can ship a useful local API/Web MVP without waiting for custom OS support.
- JARYAN OS remains free to evolve its broader runtime and computational abstractions.
- Cross-project integration requires compatibility tests and provenance.
- Duplicate implementation is prohibited unless a separate ADR explains the boundary and value.

## Rejected alternatives

- Rename or absorb JARYAN OS into Workstation: rejected because the projects have distinct scope and lifecycle.
- Make custom OS a prerequisite for Workstation MVP: rejected due to device-support and recovery risk.
- Build separate platform-specific business logic: rejected in favor of shared versioned contracts.
