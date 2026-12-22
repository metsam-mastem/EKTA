# ADR-EKTA-RC-0001 — Consolidate First-Party Git Repositories into EKTA

- **Status:** ACCEPTED — owner-directed scope decision
- **Date:** 2026-12-11
- **Decision owner:** Repository owner
- **Scope:** First-party repositories owned/controlled by the user and explicitly selected for integration
- **Target:** `metsam-mastem/EKTA`

## Context

EKTA previously described an ecosystem model in which adjacent platforms could remain independently operable and connect through contracts. The owner has now explicitly directed that all of their Git repositories be combined into one project and that implementation be added to EKTA without deleting existing content.

This is a change in the target consolidation model. It is not permission to copy unknown code blindly, discard competing implementations, or redistribute third-party material.

## Decision

Adopt **one integrated product in one modular-monorepo repository**, with EKTA as the canonical target.

- Preserve EKTA's current repository structure, stable IDs, schemas, source records, history, and subsystem ownership.
- Consolidate audited first-party capabilities into bounded modules inside EKTA.
- Share platform services and contracts where justified.
- Keep separate applications as deployable packages inside the same repository when their runtime boundaries require it.
- Use adapters for third-party services and external tools.
- Preserve original source repositories and their history; do not delete, archive, or make them read-only automatically.
- Treat migration as a sequence of reviewed, reversible batches.

## Consequences

**Positive**
- One canonical development and integration surface.
- Shared identity, knowledge, evidence, testing, security and release controls.
- Reduced duplicated infrastructure and easier cross-domain workflows.
- A unified product can compose engineering knowledge, software development, AI agents, hardware, design, research and commercial capabilities.

**Costs and risks**
- Larger repository and more demanding CI/build orchestration.
- Dependency and release coupling if module boundaries are weak.
- License, secret, data-rights and history risks during import.
- Existing projects may have incompatible runtimes or assumptions.
- Migration requires audit and test parity; this is not a one-commit operation.

## Alternatives considered

1. **Federated repositories with a portal:** rejected as the final target because it does not satisfy the owner's one-project consolidation request. It may be used temporarily during migration.
2. **Single undifferentiated codebase:** rejected because it destroys domain boundaries and creates uncontrolled coupling.
3. **Premature microservices:** rejected due to operational cost and lack of measured need.
4. **Blind bulk copy:** rejected due to licensing, security, duplication, provenance and breakage risks.

## Migration constraints

- Additive-only by default: no deletion, overwrite, silent rename, or history rewrite.
- Existing paths are immutable unless a separate reviewed migration explicitly maps old and new locations.
- Every imported file must have source repository, source commit, source path, destination path, rights status, and migration batch recorded.
- Any path collision blocks the batch until resolved without loss.
- No repository is marked migrated until build/test parity and acceptance evidence are recorded.
- Third-party code is not vendored until license and security review.
- The owner retains final authority over cutover, release, and any source-repository lifecycle change.

## Supersession

This ADR supersedes the **federated target as the final consolidation outcome** described in the proposed EKTA Universe operating model. Existing federation/adapters remain valid as transitional integration mechanisms and as boundaries for third-party systems. No prior document or implementation is deleted.

## Acceptance

The owner request dated 2026-12-11 authorizes this target architecture and the additive foundation work. This ADR does not certify that source audits, code migration, tests, or operational cutover have been completed.
