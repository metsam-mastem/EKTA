# ADR-0001 — Local-first Multi-engine Architecture

**Status:** ACCEPTED AS OWNER CONFIGURATION / ARCHITECTURE DETAILS PROPOSED  
**Date:** 2026-12-09  
**Decision owner:** EKTA project owner

## Context

The owner selected LOCAL deployment, MULTI engine and PERSONAL-to-COMMERCIAL scope. The architecture must honor these constraints without assuming that every Android framework can build on every host or that multi-engine support requires duplicating the orchestrator.

## Decision

1. Keep the control plane, project workspace, logs and default execution local.
2. Define one engine-neutral manifest and a versioned adapter API.
3. Use a single reference adapter to prove the end-to-end pipeline before expanding engine coverage.
4. Treat Kotlin/Gradle as the reference native adapter; Flutter is the next candidate for executable multi-engine proof. React Native/Expo and Capacitor remain later adapters.
5. Keep remote build providers optional and disabled by default.
6. Separate debug build from release signing and publishing.
7. Design personal-to-commercial migration into the architecture, but do not claim commercial readiness in V0.1.

## Consequences

Positive:
- User retains source and local control.
- Engine-specific dependencies stay behind adapters.
- Projects remain portable and auditable.
- The system can add frameworks without rewriting the orchestrator.

Costs:
- Each adapter needs its own compatibility matrix, tests and maintenance.
- Local SDK installation consumes disk and setup time.
- Some hosts cannot run every toolchain.
- A local product still needs careful sandboxing and credential controls.

## Rejected alternatives

- Single-engine implementation: conflicts with the explicit MULTI decision.
- Cloud-only build system: conflicts with LOCAL deployment.
- Implement all engines at once: creates a high-risk, untestable V0.1 scope.
- AI-only prompt-to-code workflow: does not provide reproducible build and verification evidence.
