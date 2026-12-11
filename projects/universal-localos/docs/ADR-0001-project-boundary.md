# ADR-0001: Universal LocalOS Product Boundary

- **Status:** PROPOSED
- **Date:** 2026-12-11
- **Decision owner:** EKTA maintainer
- **Project:** ULOS 0.1.0

## Context
EKTA already contains JARYAN OS, a broader user-space computing environment with workspace, runtime, capability, workflow and agent ambitions. Universal LocalOS is also described as an OS-like local-first workbench. Without a boundary, the two projects could duplicate registries, runtimes, orchestration and product claims.

## Decision
1. Universal LocalOS remains an independent local-first personal workbench and application product.
2. The MVP is a browser PWA; it is not a kernel, bootable OS, hypervisor or production SaaS platform.
3. JARYAN OS remains the broader computing environment and does not absorb Universal LocalOS implementation by default.
4. Reuse across the projects is adapter-based and contract-driven. No shared runtime, plugin registry, agent engine, workflow engine or data store is implied.
5. Any future integration requires a new approved ADR, interface contract, ownership mapping, threat model, migration plan and cross-project acceptance tests.

## Consequences
- The MVP can evolve independently and remain usable without JARYAN OS.
- The product avoids overstating operating-system capabilities.
- Shared infrastructure may be reused later, but only after compatibility and ownership are demonstrated.
- Duplicate implementations must be evaluated before new global EKTA services are introduced.

## Rejected alternatives
- **Rename Universal LocalOS as JARYAN OS:** rejected because the current MVP is a much smaller browser workbench and does not implement the broader JARYAN OS architecture.
- **Merge the projects immediately:** rejected because no interface, data ownership, runtime compatibility or migration evidence exists.
- **Create a second universal agent/plugin platform:** rejected because EKTA already has cross-cutting orchestration and capability workstreams.
