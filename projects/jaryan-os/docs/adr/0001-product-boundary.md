# ADR-0001: Product boundary and host strategy
- **Status:** Accepted for foundation planning
- **Date:** 2026-12-07

## Context
The vision spans OS-level resource management, spatial interfaces, mathematics, workflows, runtimes, tools and agentic orchestration. Building a new kernel first multiplies risk and delays validation. EKTA already contains mathematical and visual engineering foundations, but its canonical identity is an engineering knowledge atlas.

## Decision
1. EKTA hosts an isolated projects/jaryan-os product workspace for initial specification and engineering artifacts.
2. JARYAN OS is a distinct product with its own IDs, schemas, roadmap, tests and release lifecycle.
3. Initial implementation targets a user-space environment on an existing host OS; Linux is the first reference host.
4. Kernel replacement is deferred until a demonstrated requirement cannot be met through host OS interfaces.
5. EKTA foundations (MUA, VEL, VES, UMSF, USDO) may be referenced through explicit adapters/contracts; they are not silently absorbed or made runtime dependencies.
6. Product is multi-paradigm: 2D, optional 3D, graph, command and agent interfaces share typed project state.
7. Capabilities and workflows are primary compositional units; applications remain supported as packaged experiences.

## Consequences
Earlier prototyping and smaller trusted computing base; host OS security remains in threat model; future dedicated distribution can reuse user-space services; EKTA taxonomy and governance remain unchanged.
