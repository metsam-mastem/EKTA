# EKTA Capability Continuity System (ECCS)

**Document ID:** EKTA-ECCS-README-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION IN PROGRESS  
**Scope:** Capability discovery, constraint reporting, deterministic fallback selection, and evidence-backed recovery planning.

## Objective

ECCS reduces single-tool and single-runtime dependencies. It identifies eligible alternatives for a requested capability while preserving explicit trust, permission, platform, availability, and offline constraints.

ECCS is additive to the existing Plugin Orchestration control plane and EKTA Studio adapter contracts. It does not create a parallel plugin registry.

## Current implementation boundary

Implemented in this slice:
- Pure deterministic fallback resolver in `runtime/ekta_runtime/capability_continuity.py`.
- Explicit availability, trust, capability, permission, platform, offline, exclusion, and preference checks.
- Structured resolved/blocked decision with rejection reasons.
- Unit tests for policy enforcement and deterministic selection.

Not implemented:
- Runtime health probes or automatic failure detection.
- Tool installation, dynamic code loading, process execution, or sandbox provisioning.
- Persistent job ledger, worker scheduling, retries, or distributed execution.
- Automatic permission grants or policy bypass.
- Production adapter manifests and live runtime integrations.

## Integration boundary

The existing Plugin Orchestration registry remains authoritative for plugin identity and declared capabilities. ECCS consumes normalized candidate metadata and returns a selection decision. The execution broker must independently re-check authorization immediately before any execution.

## Resolution lifecycle

`REQUEST → DISCOVER → FILTER → RANK → RESOLVE/BLOCK → AUTHORIZE → EXECUTE → VERIFY → RECORD`

The current resolver implements only FILTER, RANK, and RESOLVE/BLOCK. A resolved decision is not an execution authorization and does not prove that the selected runtime is reachable.

## Decision contract

Every candidate must declare:
- stable `adapter_id`;
- `status=available`;
- explicit `trusted=true`;
- supported capability identifiers;
- granted/declared permissions;
- supported platforms;
- offline capability where relevant;
- execution mode and optional integer priority.

The resolver is deny-by-default. Unknown trust, missing permission, unsupported platform, or unavailable status rejects a candidate.

## Acceptance criteria

1. A compatible trusted candidate is selected deterministically.
2. Untrusted, unavailable, incompatible, excluded, or permission-deficient candidates are rejected with reasons.
3. Offline requirements are enforced.
4. Explicit preferences precede priority ranking.
5. The resolver never launches tools or claims execution.
6. No candidate produces a structured `blocked` decision, not an unsafe fallback.

## Security

Treat adapter metadata and tool output as untrusted input. Never allow a manifest to grant itself permissions. The broker must enforce the intersection of operator grants, task approval, adapter declaration, and environment policy. Never use ECCS to evade provider limits, account controls, licensing, or security restrictions.

## Roadmap

- P0: architecture and contracts.
- P1: registry normalization and resolver (current initial slice).
- P2: health/constraint reports and persistent decision evidence.
- P3: execution broker integration with isolated local workers.
- P4: failure injection, recovery, cancellation, and verification.
- P5: remote/federated workers with explicit trust enrollment.
