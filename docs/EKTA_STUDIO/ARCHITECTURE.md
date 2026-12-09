# EKTA Studio — System Architecture

**Status:** PROPOSED  
**Architecture style:** Local-first, modular core, adapter-based tools, Git-native source of truth  
**Target deployment:** Local desktop first; web UI and Android companion; optional remote workers

## 1. Architectural principle

Do not build one enormous monolith that reimplements VS Code, Blender, CAD, Android Studio and simulation software. Build an **Engineering Workbench Shell** around EKTA's knowledge core. Integrate mature open-source engines through explicit adapters. Own the knowledge model, provenance, project context, orchestration, policy, evidence and user experience that make those engines coherent.

## 2. Logical architecture

```mermaid
flowchart TB
  U[Human / Team / AI Agent] --> UI[EKTA Studio Shell]
  UI --> WS[Workspaces: Knowledge / Code / 2D / 3D / Simulation]
  WS --> API[Studio API + Command Bus]
  API --> CORE[EKTA Core: Identity / Taxonomy / Graph / Provenance]
  CORE --> GIT[Git-native Canonical Assets]
  CORE --> IDX[Rebuildable Indexes: FTS / Symbol / Vector]
  API --> ORCH[Agent Orchestrator + Policy Engine]
  ORCH --> CTX[Context & Retrieval Engine]
  CTX --> CORE
  ORCH --> AD[Tool Adapter Registry]
  AD --> CODE[Code Runtimes]
  AD --> VIS[2D / 3D Engines]
  AD --> SIM[Simulation / Notebook Engines]
  AD --> BUILD[Build / Test / Package]
  CODE --> EVID[Evidence & Artifact Store]
  VIS --> EVID
  SIM --> EVID
  BUILD --> EVID
  EVID --> CORE
  CORE --> OBS[Audit / Metrics / Change Lineage]
```

## 3. Planes

### A. Knowledge plane
- Canonical files in Git: Markdown, YAML, JSON, source code, diagrams and reproducible project assets.
- Stable IDs and typed relationships.
- Taxonomy, source registry, evidence, decisions and revision history.
- Read-only indexing projections: full-text, symbols, dependency graph and optional semantic embeddings.
- Import staging with preview, duplicate detection and explicit promotion.

### B. Experience plane
- Global command palette and project switcher.
- Left navigation: project tree, taxonomy, sources, graph, tools and tasks.
- Main work area: tabs, split panes, editor, preview, terminal, notebook and visual canvas.
- Context inspector: selected file/concept, relationships, provenance, tests, ownership and impact.
- Bottom panel: terminal, problems, test results, logs and evidence.
- Persian-first RTL shell with technical identifiers, code and paths rendered in correct LTR contexts; English localization remains supported.

### C. Execution plane
- Adapter-managed runtimes and tools.
- Sandboxed processes, container/VM or OS-level isolation according to platform.
- Explicit file-system mounts and network policy.
- CPU, memory, disk, time and process limits.
- Reproducible environment manifests and lockfiles.
- No arbitrary command execution by an agent outside a granted execution capability.

### D. Intelligence plane
- Retrieval from canonical documents, source code, symbols, graph and evidence.
- Context packages with exact file paths, line ranges, revisions and citations.
- Agent roles: researcher, architect, implementer, tester, reviewer, auditor and librarian.
- Plan → propose → review → execute → verify → handoff.
- Human approval for high-impact actions.

## 4. Deployment topology

**Phase 1 — Local desktop:** UI + local API + Git workspace + SQLite metadata/index + existing tool processes.  
**Phase 2 — Local hybrid:** local engines plus optional cloud model APIs and remote build workers.  
**Phase 3 — Team:** authenticated multi-user service, shared Git and artifact storage, role-based access and audit.  
**Phase 4 — Edge/Android companion:** project status, knowledge capture, lightweight edits, local scripts and remote execution handoff.

The Android companion is not initially expected to host heavyweight desktop IDEs or 3D engines. It should delegate resource-intensive jobs to the desktop/local server or a remote worker.

## 5. Modular monolith first

Start with a modular monolith for the Studio control plane. Separate modules by stable contracts:
- catalog and asset registry;
- knowledge and graph;
- repository and source analysis;
- workspace/session manager;
- adapter registry;
- execution broker;
- agent orchestration;
- evidence and audit;
- search/indexing;
- UI/API.

Extract services only when independent scaling, security boundaries, ownership or deployment needs justify it. Microservices are not a goal by themselves.

## 6. Canonical vs. derived data

| Data | Authority |
|---|---|
| Source code, docs, schemas, decisions, manifests | Git repository |
| Git history and review events | Git provider |
| Runtime job state and UI preferences | Local runtime DB |
| Search index, symbol graph, embeddings | Rebuildable derived data |
| Build outputs and test logs | Evidence/artifact store, linked by digest |
| External references | Source registry with URL, version and access metadata |

A failed index rebuild must never destroy canonical files. A missing cache must be recoverable from the repository.

## 7. API boundaries

Initial internal API groups:
- `/api/v1/assets` — list, inspect, stage, diff and promote assets.
- `/api/v1/knowledge` — concepts, taxonomy, graph and provenance.
- `/api/v1/repositories` — tree, file, symbols, history and impact.
- `/api/v1/workspaces` — create, inspect, snapshot and close workspace.
- `/api/v1/adapters` — capabilities, health, versions and configuration.
- `/api/v1/jobs` — submit, cancel, inspect and stream execution state.
- `/api/v1/agents` — plans, context packages, proposals and review.
- `/api/v1/evidence` — reports, logs, artifacts and verification records.

All write endpoints require authorization, expected revision or optimistic concurrency, validation and an audit record.

## 8. Security boundaries

- Treat repository content and external sources as untrusted input.
- Separate model context from secrets and credentials.
- Require explicit capability grants for file writes, network, shell, package installation, device access and publishing.
- Use disposable worktrees or snapshots for agent changes.
- Enforce path allowlists and prevent traversal/symlink escapes.
- Verify plugin/adapter origin, version, license and permissions.
- Keep a complete action log with actor, tool, arguments summary, target revision and outcome.
- Require review before merging to protected branches or releasing artifacts.

## 9. Architecture decisions still open

- UI framework and editor embedding strategy.
- Local API framework and DB migration path.
- Canonical asset metadata schema and identity namespace.
- 2D/3D engine priority and supported exchange formats.
- Execution isolation implementation per OS.
- Local model serving and provider abstraction.
- Plugin signing, distribution and compatibility policy.

These require ADRs after a bounded technical spike; no single vendor/tool is selected by this document.
