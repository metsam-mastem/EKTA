# Unified Monorepo Target Architecture

**Architecture ID:** EKTA-RC-ARCH-0001  
**Status:** APPROVED TARGET — implementation staged behind migration gates  
**Related:** [Consolidation program](README.md), [ADR](ADR-EKTA-RC-0001-monorepo-consolidation.md)

## 1. System boundary

The target is one integrated product in one Git repository. The product is modular; its modules are not independent top-level repositories after successful migration.

```mermaid
flowchart TB
  U[User / Engineer / Researcher / Operator]
  subgraph APPS[Experience Applications]
    WEB[Web Workbench]
    AND[Android Client]
    DESK[Desktop Client]
    CLI[CLI / Automation]
  end
  subgraph PLATFORM[Shared Platform Runtime]
    ID[Identity and Authorization]
    REG[Module and Capability Registry]
    API[API and Event Contracts]
    ORCH[Workflow Orchestration]
    STORE[Storage and Index Projections]
    OBS[Audit and Observability]
  end
  subgraph DOMAINS[Integrated Domain Modules]
    KNOW[EKTA Knowledge and Evidence]
    AI[AI and Agent Engineering]
    DEV[Software Engineering Factory]
    HW[Hardware / Electronics / Fab]
    DESIGN[Design and Media]
    RESEARCH[Research and Content]
    COM[Commerce and Product Operations]
  end
  U --> APPS
  APPS --> PLATFORM
  PLATFORM --> DOMAINS
  DOMAINS <--> API
  DOMAINS --> OBS
  KNOW --> STORE
```

## 2. Architectural layers

| Layer | Responsibility | Rules |
|---|---|---|
| Experience | Web, Android, desktop, CLI and studio workflows | No independent canonical data or policy bypass |
| Application | User journeys, project workspaces, task execution and review | Compose domain capabilities through contracts |
| Platform runtime | Identity, authorization, registry, API, events, storage facade, orchestration, audit | Shared implementation; least privilege; modular monolith initially |
| Domain modules | Knowledge, AI, software, hardware, design, research, commerce | Bounded contexts with owned schemas, tests and interfaces |
| Shared packages | SDKs, UI primitives, contracts, utilities | No domain-specific policy hidden in generic libraries |
| Integration adapters | External services, upstream projects, hardware/vendor tools | Version-pinned, replaceable, permission-scoped |
| Infrastructure | Local runtime, CI, packaging, optional deployment | Reproducible; deployment is not implied by repository integration |

## 3. Module contract

Every module must declare:
- stable module ID and semantic version;
- bounded-context owner and canonical source paths;
- purpose, non-goals, and capability list;
- public interfaces and schema references;
- internal dependencies and allowed dependency direction;
- data classification, read/write/execute permissions;
- configuration and secret requirements;
- lifecycle and compatibility policy;
- tests, quality gates, and evidence references;
- license and third-party notices;
- operational and recovery constraints.

Modules may not write directly into another module's canonical data. Cross-module changes use an owned API, explicit event contract, or reviewed migration.

## 4. Dependency direction

Preferred dependency direction:

`apps → platform interfaces → domain interfaces → shared packages`

Domain modules may depend on approved shared contracts and selected platform interfaces. Circular domain dependencies are prohibited. Cross-domain workflows belong in application/orchestration composition, not hidden imports between domain internals.

The initial deployment topology is a modular monolith. Split a module into a separate process only when measured requirements justify independent scaling, isolation, release cadence, or failure containment.

## 5. Data and identity

- Preserve EKTA's existing canonical knowledge IDs and taxonomy identifiers.
- Assign stable module IDs to migrated repository capabilities; do not reuse repository names as module IDs without review.
- Keep source repository, source commit, original path, license, and migration batch in every migration manifest.
- Treat generated indexes, caches, vector stores, graph projections, and UI state as rebuildable derived data.
- Keep secrets, private user data, and large generated binaries out of the public Git repository.
- Do not merge unrelated identity namespaces without an explicit crosswalk and collision analysis.

## 6. Repository integration patterns

| Source type | Preferred pattern | Required controls |
|---|---|---|
| First-party code owned by user | History-preserving subtree/import where feasible | Audit, license check, path collision scan, tests, source SHA |
| Existing EKTA subsystem | Keep in place; add cross-links/contracts | No move/rename without separate ADR |
| Third-party open-source code | Adapter or dependency first; vendor only when necessary | License compatibility, notices, security and update policy |
| Binary/model/dataset assets | External artifact store or release assets with manifest | Rights, hashes, size, provenance and retention |
| Secret/configuration material | Secret manager or local ignored configuration | Never commit credentials |
| Duplicate implementation | Preserve all candidates; select canonical implementation after comparison | Decision record, parity tests, successor mapping |

## 7. Runtime and platform selection

The current EKTA Python runtime remains the initial platform baseline. This architecture does not authorize replacing it with a new framework or adding a database, message broker, vector service, or cloud dependency without a measured requirement and an ADR.

The first useful product slice should integrate the existing EKTA knowledge runtime with audited software-factory and AI-agent capabilities behind stable contracts. Hardware, design/media, research/content, and commerce modules follow their own readiness and rights gates.

## 8. Security and safety

Default deny for capabilities. Read access does not imply write access; write access does not imply execute access; execute access does not imply release authority.

Consequential actions require scoped approval: repository writes, merges, releases, external publishing, credential use, builds that incur cost, device access, firmware flashing, and physical actuation. All actions require actor, target, revision, inputs, outcome, and evidence logging.

## 9. Integration acceptance

A migrated module is accepted only when:
1. source origin and commit are recorded;
2. license and third-party obligations are resolved;
3. no existing EKTA path was overwritten or removed;
4. module manifest and contracts validate;
5. dependency direction has no prohibited cycle;
6. tests/builds are run or explicitly marked NOT_RUN/BLOCKED;
7. operational instructions and recovery steps exist;
8. the migration manifest maps every imported source path to its target path;
9. reviewers can inspect the complete diff and provenance.
