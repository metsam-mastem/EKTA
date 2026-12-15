# ADR-0001: Shared Knowledge Core with Independent Runtime Modes

- **Status:** PROPOSED
- **Date:** 2026-12-15
- **Decision owners:** EKTA project governance
- **Scope:** Offline, Online and Hybrid execution profiles

## Context

EKTA needs local-first operation, optional online intelligence and multi-device/remote execution without creating separate, inconsistent knowledge systems. Existing repository components already include Runtime, Workspace, JBR, Plugin Orchestration and Android Forge at different maturity levels.

## Decision

Adopt one canonical knowledge core with independently selectable runtime profiles:
- OFFLINE: local-only operations, external egress denied by default.
- ONLINE: explicitly authorized remote services and APIs.
- HYBRID: local-first execution plus approved remote operations and revisioned synchronization.

All profiles reuse canonical IDs, schemas, taxonomy, provenance and governance. Provider selection occurs through declared adapters and policy checks. Derived indexes remain rebuildable. Local databases are node-owned and are not replicated as live files.

## Alternatives considered

1. Separate offline and online repositories — rejected due to divergence and duplicate governance.
2. Cloud-first runtime — rejected because core knowledge operations must remain locally available.
3. Generic file sync of all application state — rejected due to database corruption, secret leakage and silent conflict risks.
4. Unrestricted remote agent execution — rejected due to security, integrity and hardware safety risks.

## Consequences

Positive:
- One knowledge identity model across environments.
- Cloud services remain optional.
- Local operation can continue during network outages.
- Providers and hardware can be upgraded independently.

Trade-offs:
- Requires explicit state ownership and synchronization contracts.
- Local and remote provider capabilities may differ.
- Offline data freshness must be visible.
- Authentication and execution isolation add implementation cost.

## Security requirements

No silent cloud fallback for restricted data. No manifest-based self-authorization. No public exposure of the current unauthenticated Runtime. High-impact operations require separate approvals and bounded targets.

## Validation

This ADR is a proposed architecture decision and requires project review. It does not claim implementation or test completion. Acceptance criteria are defined in [Acceptance Test Plan](../ACCEPTANCE_TEST_PLAN.md).
