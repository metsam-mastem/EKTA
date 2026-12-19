# JARYAN CRX — Architecture and Interface Boundaries

**Document ID:** JARYAN-CRX-ADR-0001  
**Version:** 0.1.0  
**Status:** PROPOSED  
**Decision:** Compose existing EKTA authorities; do not create duplicate registries or execution brokers.

## Components
1. **Request Intake:** accepts a capability ID, constraints, required permissions, platform and offline requirement.
2. **Registry Discovery:** reads canonical plugin and execution capability registries as separate data sources. Plugin records are normalized into ECCS candidates; execution capability records remain descriptive and retain their verification/approval metadata. It must not infer trust or availability from a name alone.
3. **Normalizer:** maps canonical records into the ECCS candidate shape without mutating source records.
4. **ECCS Resolver:** calls `resolve_fallback` for deterministic, deny-by-default selection.
5. **Plan Envelope:** emits a revision-bound plan with selected adapter, rejected candidates and explicit `execution_started=false`.
6. **Authorization Gate (future):** checks actor, target, operation, adapter version, grants and approval immediately before execution.
7. **Execution Broker (future):** dispatches only to bounded, isolated, supported adapters.
8. **Evidence Recorder (future):** records immutable invocation metadata, logs, output digests and verification results.

## Data flow
```text
Task contract
  -> Request schema validation
  -> Canonical registry discovery
  -> Candidate normalization
  -> ECCS compatibility resolver
  -> Plan schema validation
  -> BLOCKED | RESOLVED (planning only)
  -> [future] authorization -> isolated execution -> verification -> evidence
```

## Invariants
- ECCS remains the sole fallback-selection authority.
- Plugin Orchestration remains the canonical plugin identity and workflow authority.
- CRX plans never imply authorization or execution.
- Unknown trust, status, permissions, platform or provenance are rejected.
- Local-first is a routing preference, not a bypass of policy.
- Remote execution requires an enrolled worker and explicit data-transfer policy.
- Human approval remains mandatory for L4 promotion operations.
- No secret values may appear in request, plan, logs or fixtures.

## Threat model

| Threat | Control |
|---|---|
| Malicious or stale adapter metadata | Treat registry content as untrusted; schema and source validation |
| Self-asserted trust/permissions | Trust and grants originate outside adapter manifest; deny by default |
| Provider rate-limit evasion | Honor provider policy and Retry-After; no identity rotation |
| Path traversal / arbitrary command | No file/process execution in planning layer |
| Remote data exfiltration | Data classification, allowlisted destinations and explicit approval |
| Retry storm | Future bounded attempts, backoff, deadline and cancellation |
| False recovery claim | Separate resolved, executed, verified and recovered states |

## Decision record
The existing ECCS module already performs deterministic candidate filtering and ranking. CRX therefore adds a typed request/plan boundary around it. A separate router algorithm would duplicate policy and risk semantic drift.
