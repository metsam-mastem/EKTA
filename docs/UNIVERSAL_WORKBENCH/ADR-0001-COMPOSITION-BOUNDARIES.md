# ADR-0001 — Universal Workbench Composition and Ownership Boundaries

**Status:** PROPOSED  
**Date:** 2026-12-11  
**Decision owners:** EKTA maintainers  
**Context:** Multiple EKTA projects already provide workbench, local runtime, tool orchestration, domain-specific engines and packaging foundations.

## Context

A new universal toolbox/workspace architecture could duplicate EKTA Studio, the proposed Universal LocalOS workstream (PR #153), Plugin Orchestration, UAPGE, Android Forge, VES and specialist engineering workstreams if introduced as a standalone platform with its own registries and execution engines.

## Decision

Define UWIA as a cross-domain composition and integration contract, not a competing runtime or product registry.

Reuse the following authorities:
- EKTA Studio owns the engineering workbench experience and asset/context integration direction.
- ULOS PR #153 proposes a bounded local-first PWA; it remains a separate draft workstream and is not a prerequisite for UWIA.
- Plugin Orchestration owns plugin metadata, capability policy and deterministic workflow planning.
- Specialist projects own their domain models, engines, native assets and validation.
- Canonical EKTA registries own taxonomy, stable identities, evidence and governance.
- UAPGE and Android Forge own their application packaging and Android build boundaries.

UWIA owns only the cross-domain profile composition rules, workspace lifecycle semantics, toolbox composition guidance, integration map and acceptance framework.

## Consequences

Positive:
- Reduces duplicate code, registries and authority conflicts.
- Allows one workspace shell to compose different specialist tools.
- Supports local-first, hybrid and distributed deployment without requiring all tools to share a runtime.
- Preserves independent project evolution.

Costs and constraints:
- Integration depends on stable contracts from existing subsystems.
- Some adapters remain proposed or unavailable.
- The initial profile catalog is descriptive until manifests and validators are implemented.
- Cross-domain workflows require domain-specific evidence; no aggregate score may hide critical failures.

## Rejected alternatives

1. **One monolithic universal application:** rejected because it would reimplement mature tools and create unnecessary resource and maintenance cost.
2. **A new parallel plugin/workflow registry:** rejected because Plugin Orchestration already owns these responsibilities.
3. **One runtime for every platform:** rejected because browser, Android, desktop and remote execution have materially different capabilities and isolation models.
4. **Automatic integration of all open-source tools:** rejected because licensing, provenance, version, security and platform compatibility require review.

## Revisit conditions

Revisit only when implementation spikes expose a concrete gap in an existing authority, or when a platform/security boundary requires a separately owned service. Any such change requires a new ADR and compatibility plan.
