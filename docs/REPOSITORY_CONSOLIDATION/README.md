# Unified Repository Consolidation

**Program ID:** EKTA-RC-0001  
**Status:** IMPLEMENTED — additive governance and architecture foundation; repository migration NOT_RUN  
**Owner authorization:** 2026-12-11  
**Target repository:** `metsam-mastem/EKTA`

## Objective

Consolidate the user's Git repositories into **one integrated product and one canonical Git repository: EKTA**, using a modular-monorepo architecture. This is a real consolidation target, not a dashboard that merely links repositories and not a loose federation of separately deployed products.

The target product is an integrated engineering platform in which software engineering, AI/agents, engineering knowledge, hardware/electronics, design/media, research/content, and commercial workflows operate as coordinated modules under shared platform contracts.

The existing EKTA project identity, knowledge assets, stable identifiers, schemas, tests, history, and subsystem boundaries are preserved. Existing content is extended or mapped; nothing is deleted as part of this program.

## What this implementation adds

- A governed consolidation program and accepted scope decision.
- A machine-readable inventory of 25 repositories visible through the connected GitHub account at inventory capture.
- A modular-monorepo target architecture and module ownership rules.
- A migration sequence with audit, licensing, provenance, dependency, test, and rollback gates.
- An explicit prohibition on destructive migration and blind repository copying.

## Target repository structure

The structure below is a target architecture. Directories are introduced only when an audited module is ready to migrate; this document does not claim that all modules already exist.

```text
EKTA/
├── apps/                 # User-facing integrated applications
│   ├── web/
│   ├── android/
│   ├── desktop/
│   └── studio/
├── platform/             # Shared runtime and cross-cutting services
│   ├── identity/
│   ├── authorization/
│   ├── module-registry/
│   ├── api-gateway/
│   ├── event-contracts/
│   ├── storage/
│   └── orchestration/
├── domains/              # Bounded engineering/product domains
│   ├── knowledge/        # Existing EKTA canonical knowledge
│   ├── ai-agents/
│   ├── software-factory/
│   ├── hardware-fab/
│   ├── design-media/
│   ├── research-content/
│   └── commerce/
├── packages/             # Shared libraries, schemas, SDKs and UI contracts
├── integrations/         # External tools and compatibility adapters
├── data/                 # Non-sensitive seed data and rebuildable indexes only
├── infra/                # Local runtime, CI, packaging and deployment profiles
├── governance/           # ADRs, policies, evidence, migration manifests
├── tools/                # Auditors, validators, importers and migration tooling
└── tests/                # Cross-module contract and integration tests
```

Existing EKTA paths remain canonical until an individual migration is reviewed and accepted. This target tree does not authorize moving current `taxonomy/`, `encyclopedia/`, `runtime/`, `schemas/`, or other established directories.

## Architectural model

- **One product:** one integrated engineering platform and user experience.
- **One repository:** EKTA is the canonical source after migration.
- **Modular monolith first:** modules share a controlled runtime; no premature microservices.
- **Bounded contexts:** each domain retains explicit responsibilities, schemas, tests, and internal ownership.
- **Shared contracts:** identity, permissions, provenance, evidence, event envelopes, API conventions, observability, and lifecycle status.
- **Adapters at boundaries:** incompatible or third-party systems are integrated through versioned adapters rather than copied blindly.
- **Local-first:** core workflows remain operable locally where practical; cloud services are optional and replaceable.
- **Preserved history:** use Git subtree/history-preserving migration where feasible; otherwise retain source commit references and a migration manifest.

## Repository inventory

See [repository-inventory.yml](repository-inventory.yml). The 25 entries represent repositories visible in the connected GitHub account at capture time, not proof that this is the complete set of repositories owned by the user. Repositories mentioned by the owner but not visible in the current connection are recorded as discovery candidates, not silently treated as audited sources.

## Migration state model

`DISCOVERED → AUDIT_PENDING → AUDITED → CLASSIFIED → MIGRATION_APPROVED → MIGRATED → INTEGRATION_VALIDATED`

Exceptional states: `BLOCKED`, `LICENSE_BLOCKED`, `DUPLICATE_REVIEW`, `DEFERRED`, `NOT_APPLICABLE`.

A repository cannot advance to `MIGRATION_APPROVED` until its contents, license/rights, dependencies, secrets, build/test process, history requirements, and canonical ownership have been inspected.

## Initial delivery sequence

1. **Inventory and audit:** enumerate all repositories and inspect trees, manifests, languages, workflows, dependencies, licenses, and active branches/PRs.
2. **Capability classification:** identify bounded contexts, reusable components, duplicate candidates, and shared contracts.
3. **Canonical ownership:** select one authoritative implementation per capability without deleting competing source material.
4. **Migration preparation:** generate a path-level manifest, dependency map, history strategy, test parity plan, and rollback plan.
5. **Additive migration:** import approved content into EKTA without overwriting existing paths.
6. **Integration:** connect modules through shared contracts and adapters; validate end-to-end workflows.
7. **Cutover:** only after parity and recovery evidence, designate EKTA as the operational canonical repository for migrated modules. Preserve original repositories as read-only archival sources unless the owner separately directs otherwise.

## Current acceptance status

| Criterion | Status | Evidence |
|---|---|---|
| Consolidation scope recorded | PASS | This program and ADR |
| Existing EKTA preservation rules inspected | PASS | `AGENTS.md`, `docs/PROJECT_CHARTER.md` |
| Visible repository inventory created | PASS | `repository-inventory.yml` |
| Full source repository audit | NOT_RUN | Requires per-repository tree and file inspection |
| License and rights review | NOT_RUN | Repository-by-repository review required |
| Duplicate/capability analysis | NOT_RUN | Depends on source audit |
| Source code migration | NOT_RUN | Must follow approval gates |
| Cross-module integration tests | NOT_RUN | No modules migrated in this foundation change |

**Important:** this first implementation establishes the executable governance and architecture path. It does not claim that 25 repositories have already been merged or that all their code has been audited.
