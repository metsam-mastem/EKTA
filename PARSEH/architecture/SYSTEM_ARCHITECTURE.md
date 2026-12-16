# System Architecture

## Architecture style
A modular, local-first application with explicit domain contracts. The system separates presentation, application orchestration, domain logic, data validation, persistence and platform adapters.

## Logical layers
1. Presentation: RTL interface, responsive layouts, graph/table/tree projections.
2. Application: commands, queries, navigation state, workflows and use cases.
3. Domain: concepts, labels, domains, classifications, relations, evidence and learning entities.
4. Engines: search, graph traversal, pathfinding, classification assistance, review scheduling and analytics.
5. Data: versioned JSON registries, schemas, indexes and migration definitions.
6. Persistence: IndexedDB for structured local data; localStorage only for small preferences.
7. Platform adapters: PWA, browser, file system export/import, optional server and external services.

## Dependency direction
Presentation → Application → Domain.
Engines depend on domain contracts.
Persistence implements repository interfaces defined by the application/domain boundary.
Platform adapters must not leak into domain entities.

## Canonical data flow
Ingest → normalize → validate → classify → editorial review → publish to canonical registry → index → project into UI → export.
The graph is derived from canonical concept and relation records.

## Runtime profiles
- Static/offline: local PWA with preloaded registries.
- Local workspace: user-edited data persisted in IndexedDB.
- Hosted collaboration: optional future profile with authentication, audit log and server-side validation.

## Resilience
The application must remain readable when graph rendering fails. Search and concept detail cannot depend on WebGL. Imports are staged and validated before replacing current data. Exports must be deterministic and include schema versions.
