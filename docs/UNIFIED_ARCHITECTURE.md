# EKTA Unified Architecture

**Document ID:** EKTA-ARCH-UNIFIED-0001  
**Status:** PROPOSED — integration architecture baseline  
**Created:** 2026-12-08  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Scope:** repository-wide architecture and subsystem integration

## 1. Purpose

This document establishes one navigable architecture for EKTA without replacing its existing subsystems. It connects the current taxonomy, canonical knowledge, evidence, graph, schemas, runtime, user workspaces, orchestration, governance, and continuity into one system model.

It is an integration map and governance contract, not a claim that every target capability is implemented. Existing subsystem specifications remain authoritative for their own details.

## 2. Product identity

EKTA (Engineering Knowledge & Techniques Atlas) is an evidence-backed, Git-native engineering knowledge environment. It turns engineering questions and source material into governed knowledge, typed relationships, decisions, repeatable practices, and verifiable implementation evidence.

The end-to-end value stream is:

`Discover → Capture → Normalize → Classify → Model → Source → Review → Decide → Execute → Verify → Learn`

The four user-facing workspaces are:
- **DISCOVERY** — research, source intake, claims, questions, and candidate knowledge.
- **ENCYCLOPEDIA** — canonical concepts, methods, techniques, architectures, standards, tools, systems, and typed relations.
- **DECISION LAB** — alternatives, criteria, constraints, trade-offs, risks, ADR/RFC records, and decision outcomes.
- **EXECUTION LAB** — governed playbooks, procedures, experiments, implementation tasks, tests, and evidence.

These are product workspaces, not a requirement that every workspace be a separate runtime service or top-level directory.

## 3. Unified system model

```mermaid
flowchart TB
  U[Users: Researcher / Engineer / Reviewer / Maintainer]
  subgraph UX[Experience Workspaces]
    D[DISCOVERY]
    E[ENCYCLOPEDIA]
    L[DECISION LAB]
    X[EXECUTION LAB]
  end
  subgraph CORE[Shared Knowledge Control Plane]
    I[Identity and Registries]
    T[Taxonomy and Schemas]
    S[Sources / Claims / Provenance]
    G[Typed Knowledge Graph]
    V[Validation / Evidence / Status]
    P[Policy / Governance / Decisions]
  end
  subgraph PLATFORM[Platform and Delivery]
    R[Repository Facade and Runtime]
    API[Read APIs / CLI]
    W[Web Workbench]
    O[Orchestration and Workflows]
    CI[Validators / Tests / CI]
  end
  U --> UX
  D --> CORE
  E --> CORE
  L --> CORE
  X --> CORE
  CORE --> PLATFORM
  PLATFORM --> UX
  CI --> V
  O --> P
```

The **shared control plane** is a logical architecture, not a newly introduced hosted service. Canonical data remains in Git. Runtime indexes, API responses, search results, graph exports, and browser views are derived projections.

## 4. Architecture layers and responsibilities

| Layer | Responsibility | Current canonical locations |
|---|---|---|
| Product and workspaces | User journeys and workspace boundaries | `README.md`, `docs/PROJECT_OVERVIEW.md`, `decision-lab/`, `workflows/`, `execution-lab/` |
| Identity and continuity | Project identity, stable IDs, handoffs, recovery | `docs/PROJECT_CONTINUITY/`, `docs/CONTEXT_CONTINUITY.md`, `upds/` |
| Classification | Territories, domains, layers, knowledge types, predicates | `taxonomy/` |
| Knowledge records | Canonical concepts and specialist atlases | `encyclopedia/`, selected canonical docs in `docs/` |
| Evidence and sources | Research, references, provenance and source registers | `research/`, `references/`, subsystem source registers |
| Semantic contracts | JSON schemas, YAML contracts, subsystem models | `schemas/`, `architecture/umsf/`, subsystem-local schemas |
| Graph and maps | Typed relationships, exports and navigational maps | `runtime/ekta_runtime/graph.py`, `maps/`, `tools/build_graph.py` |
| Runtime and interfaces | Local-first services, search, API and RTL workbench | `runtime/`, `scripts/` |
| Decisions and execution | ADRs, workstreams, playbooks, workflows and projects | `decision-lab/`, `orchestration/`, `projects/`, `workflows/`, `execution-lab/` |
| Quality and delivery | Validators, tests, CI and release evidence | `tools/`, `tests/`, `projects/ves/tests/`, `.github/workflows/` |
| Governance and operations | Contribution, security, licensing, roadmap and state | `GOVERNANCE.md`, `CONTRIBUTING.md`, `docs/`, `LICENSE-STATUS.md` |

A document may be physically stored in a subsystem directory while being discoverable from several workspaces. Cross-links and stable IDs provide integration; physical duplication is not the integration mechanism.

## 5. Canonical authority and data flow

Authority order:
1. Approved governance and project decisions.
2. Canonical taxonomy registries and machine-readable schemas.
3. Canonical knowledge records and source/evidence records.
4. Subsystem specifications and implementation.
5. Generated indexes, graph exports, API responses, UI state, and reports.
6. Chat history and temporary agent context (non-canonical).

Data flow:
1. Discovery captures source metadata and candidate claims.
2. Normalization identifies duplicates, aliases, versions, rights, and provenance without deleting source material.
3. Classification applies independent territory, domain, layer, and knowledge-type axes.
4. Modeling assigns stable identity and typed relationships.
5. Review checks evidence, schema, source quality, and status.
6. Decision records preserve alternatives, constraints, rationale, and approval.
7. Execution binds a procedure or implementation to inputs, outputs, tests, and evidence.
8. Verification records exact revision, environment, commands, results, and limitations.
9. Learning updates canonical records through reviewed, traceable changes.

## 6. Knowledge model

The existing classification axes remain orthogonal:
- Territory: portfolio/navigation grouping.
- Domain: operational engineering discipline.
- Layer: system or abstraction layer.
- Knowledge type: semantic kind of the record.

Do not conflate territory with domain, or layer with a graph relationship. Preserve current registry identifiers and values.

The knowledge graph must distinguish node identity from edge semantics. Each edge should eventually carry at least subject ID, predicate, target ID or unresolved target label, source record, provenance, status, and applicable context. An unresolved edge is visible debt, not a silently discarded relation.

UMSF is a governed semantic-coordinate subsystem under `architecture/umsf/`; it extends the current graph/taxonomy and does not replace them. MUA, VEL, VES, ECPS, EID, USDO, UPDS, GTCSA, NCEA, and other specialist workstreams remain separately scoped subsystems with explicit contracts and crosswalks.

## 7. Subsystem integration rules

- **MUA / Mathematical Universe:** mathematical objects, coordinate frames, geometry and validation contracts; connect through typed concept and schema references.
- **UMSF:** semantic coordinates and view-relative decomposition; no coordinate-distance inference for graph semantics.
- **VEL / VES:** visual/engineering language and semantic validation; keep model/schema/runtime/test boundaries explicit.
- **ECPS:** projection contracts; generated projections remain non-canonical.
- **EID:** electronics identification and evidence; preserve ambiguity and safety boundaries, no identity promotion without convergent evidence.
- **USDO:** descriptive facets; do not replace canonical EKTA taxonomies.
- **UPDS / continuity:** document identity, handoff and recovery contracts; current read-only/partial status remains explicit.
- **GTCSA / NCEA / semiconductor atlas:** specialist knowledge workstreams; preserve their local provenance, scope, and licensing gates.
- **Orchestration:** tracks workstreams and dependencies; orchestration metadata does not grant authority to merge or publish.

## 8. Runtime boundary

The current runtime is local-first and read-oriented, with bounded staging/draft and backup/restore-preview workflows. Canonical Git promotion is not implied by local draft storage.

The runtime must not be described as production-ready or multi-user. Before network exposure, require a threat model and explicit authentication, authorization, CSRF, rate/size limits, auditability, retention, isolation, and deployment controls. Before canonical writes, require immutable revisions, optimistic concurrency, audit events, review/approval, rollback, and provenance.

## 9. Search and graph coverage

Current lexical document search includes selected Markdown/YAML/JSON files under `docs`, `maps`, `references`, `research`, `taxonomy`, `schemas`, `templates`, `decision-lab`, `workflows`, and `encyclopedia`, plus selected root documents. It excludes hidden/build directories and canonical concept records from the generic document index (concepts have a separate path). It does not index all `projects/`, `runtime/`, `architecture/`, `integrations/`, `orchestration/`, `upds/`, `tools/`, or source code.

The current typed graph is built from canonical concept records in `encyclopedia/concepts/`, not every specialist document or project artifact. It is not a complete repository-wide ontology.

Coverage must be measurable. Future coverage reports should publish included roots, excluded roots, record counts, indexed revision, node/edge counts, resolved/unresolved edges, and generation timestamp. Never label search or graph coverage “complete” without a defined denominator and passing coverage criteria.

## 10. Repository structure contract

The current physical layout is retained. The logical target is:
- `taxonomy/`: controlled classification registries.
- `encyclopedia/`: canonical knowledge and specialist atlases.
- `research/` and `references/`: external evidence and source registers.
- `schemas/`: cross-cutting machine contracts; subsystem-local schemas stay local where ownership is clearer.
- `architecture/`: cross-cutting architecture frameworks and ADRs.
- `decision-lab/`: engineering decisions and proposals.
- `execution-lab/`: navigational home for approved repeatable execution assets; existing `workflows/`, `projects/`, `tools/`, and tests are not moved.
- `runtime/`: runtime implementation and UI.
- `orchestration/`: parallel workstream registry and dependencies.
- `maps/`: human-authored and generated navigation/relationship maps.
- `templates/`: reusable record and work-item templates.
- `tools/`, `tests/`, `.github/workflows/`: validation and delivery.
- `docs/`: product, user, architecture, governance, continuity, audits and handoffs.

This contract is additive. No mass move or rename is authorized by this document.

## 11. Status and evidence model

Keep independent dimensions independent: knowledge maturity, implementation status, verification result, approval state, and source confidence are not interchangeable.

Use the repository's existing vocabulary. For test evidence use `PASS`, `FAIL`, `NOT RUN`, and `BLOCKED`. Record the exact SHA and environment. CI success is scoped to the jobs and commit it actually ran on.

## 12. Change and migration policy

Every structural change requires:
- rationale and affected paths;
- before/after path mapping where relevant;
- preservation check for IDs, records, sources, tests, and history;
- schema and validator impact;
- migration and rollback plan if anything moves or changes identity;
- CI evidence and explicit unresolved items.

No file deletion, ID recycling, taxonomy replacement, license selection, cross-project merge, production deployment, or default-branch merge is authorized by this architecture baseline.

## 13. Acceptance criteria

This architecture baseline is accepted for integration review when:
- existing subsystems remain present and separately scoped;
- the root navigation points to this document and the repository map;
- all current top-level areas are accounted for in the machine-readable map;
- the execution-lab gap is made explicit without relocating existing assets;
- search and graph coverage limitations are documented;
- agent operating rules enforce non-destructive changes and evidence-backed status;
- CI validates documentation and subsystem contracts on the proposed branch.

## 14. Related authorities

- [Project charter](PROJECT_CHARTER.md)
- [Knowledge architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Repository map](REPOSITORY_MAP.md)
- [Project state](PROJECT_STATE.md)
- [Quality and evidence](QUALITY_AND_EVIDENCE.md)
- [Governance](GOVERNANCE.md)
- [Context continuity](CONTEXT_CONTINUITY.md)
- [UMSF model specification](../architecture/umsf/MODEL_SPEC.md)
- [Latest repository audit](audits/EKTA_REPOSITORY_AUDIT_2026-12-07.md)


## HES and plugin orchestration integration boundary

HES is a specialist engineering workstream over the shared EKTA semantic, taxonomy, EID, semiconductor and evidence foundations. It does not own a parallel component identity system. Altium Designer, Proteus, Arduino and Raspberry Pi remain independent external ecosystems behind replaceable adapters.

Plugin orchestration is a separate capability-aware control plane from repository/workstream orchestration. The merged implementation provides declarative registry validation, workflow schema validation, DAG/cycle checks, deterministic parallel-wave planning and read-only inventory/plan APIs. It does not execute external code. No authenticated grant service, sandbox, persistent queue/event journal, vendor adapter execution, firmware flashing, GPIO, power control or physical measurement is currently enabled.

The HES/plugin documentation baseline was merged through PR #70 and PR #71. Exact-head CI passed for both PR heads; this does not establish post-merge main CI or production readiness. Preserve these maturity distinctions in product and operator documentation.


## 15. Engineering Fabric integration contracts

The [EKTA Engineering Fabric (EEF)](../architecture/engineering-fabric/README.md) defines the cross-cutting participant, capability, interface, dependency, data-exchange, permission, execution, evidence and delivery contracts used to connect existing subsystems.

EEF is the contract realization of this document's Shared Knowledge Control Plane. It is not a new service, database, canonical store or competing registry. The existing Modular Monolith remains the initial runtime boundary; subsystem-owned schemas and records remain authoritative. EEF adoption is incremental and adapter-based.

The EEF 0.1 participant descriptor is defined in [engineering-fabric-participant.schema.json](../schemas/engineering-fabric-participant.schema.json). Its architecture and ADR are PROPOSED pending owner approval. Schema presence does not mean participants are registered, integrated, authorized or validated.
