# ADR-UAPGE-0001 — Cross-Platform Application Engineering Boundary

- **Status:** PROPOSED
- **Date:** 2026-12-10
- **Decision owners:** EKTA project owner
- **Scope:** UAPGE and JARYAN Android Forge

## Context

EKTA already contains JARYAN Android Forge (JAF), a local-first Android-specific application engineering subsystem with its own project manifest, CLI, engine contract and partial runtime implementation. UAPGE introduces broader project intake, pack composition, target routing and distribution requirements across Web/PWA, Android, Windows, ZIP and portable outputs.

Implementing UAPGE as an independent Android builder would duplicate JAF's schemas, CLI, runtime and evidence handling. Replacing JAF with a cross-platform engine would also create unnecessary migration risk.

## Proposed decision

1. Establish UAPGE as the cross-platform application packaging and generation subsystem.
2. Preserve JAF as the Android-specialist subsystem and delegate Android project/build operations through a versioned adapter.
3. Reuse EKTA's existing taxonomy, schemas, runtime conventions, provenance, evidence, validators and CI.
4. Keep UAPGE-specific pack and cross-platform project contracts under `schemas/` and subsystem documentation under `docs/UAPGE/`.
5. Do not refactor or relocate JAF implementation without a separate approved ADR and regression tests.
6. Keep process execution, dependency installation, signing, device installation and publishing behind explicit approval gates.

## Consequences

- UAPGE can grow to additional targets without creating a second Android implementation.
- JAF retains its current identity and Android-specific authority.
- UAPGE adapters can be implemented incrementally and independently.
- Initial integration is documentation/schema-first; executable UAPGE runtime integration remains pending.

## Alternatives considered

- **Independent UAPGE Android implementation:** rejected due to duplicate Android manifest, CLI and runtime responsibilities.
- **Rename/replace JAF with UAPGE:** rejected due to migration risk and loss of Android-specialist boundary.
- **Import the prior prototype unchanged:** rejected because review identified destructive output replacement, source mutation during archive generation and incomplete process-execution controls.

## Acceptance

The decision becomes accepted only after owner review. Until then, it is a proposed integration boundary, not authorization for runtime refactoring or release operations.
