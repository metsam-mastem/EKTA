# UWIA — System Architecture

**Status:** PROPOSED  
**Architecture style:** Local-first, modular control plane, adapter-based engines, Git-native artifacts  
**Deployment targets:** Android companion, local desktop, browser/PWA, optional remote workers

## 1. Design objective

Build a workbench that composes mature tools instead of reimplementing them. The workbench owns context, workspace lifecycle, tool discovery, permissions, workflow coordination, provenance, evidence and user experience. Specialist engines retain their own execution and file-format authority.

## 2. Logical architecture

```mermaid
flowchart TB
  HUMAN[User / Team / Authorized Agent]
  SHELL[Workbench Shell]
  COMPOSER[Workspace Composer]
  PROFILE[Domain Profiles]
  TOOLBOX[Toolbox Registry]
  POLICY[Capability and Approval Policy]
  WORKFLOW[Workflow Planner]
  BROKER[Execution Broker]
  ADAPTERS[Tool / Engine / Device Adapters]
  ARTIFACTS[Project Assets and Outputs]
  EVIDENCE[Evidence and Audit]
  KNOWLEDGE[EKTA Knowledge / Taxonomy / Provenance]
  GIT[Git Canonical Repository]
  INDEX[Rebuildable Indexes]

  HUMAN --> SHELL
  SHELL --> COMPOSER
  COMPOSER --> PROFILE
  COMPOSER --> TOOLBOX
  TOOLBOX --> POLICY
  PROFILE --> WORKFLOW
  WORKFLOW --> POLICY
  POLICY --> BROKER
  BROKER --> ADAPTERS
  ADAPTERS --> ARTIFACTS
  ADAPTERS --> EVIDENCE
  ARTIFACTS --> GIT
  EVIDENCE --> KNOWLEDGE
  GIT --> INDEX
  KNOWLEDGE --> SHELL
```

## 3. Planes and responsibilities

| Plane | Responsibilities | Key contracts |
|---|---|---|
| Experience | Navigation, command palette, tabs, split panes, layout, accessibility, RTL/LTR | Shell and interaction contracts |
| Workspace | Create, configure, snapshot, switch, restore and close workspaces | Workspace manifest |
| Context | Project identity, selected assets, domain context, source revision and user intent | Context package |
| Tooling | Tool discovery, toolbox composition, adapter health and compatibility | Plugin/adapter manifest |
| Orchestration | DAG planning, dependencies, scheduling, retries and cancellation | Workflow task envelope |
| Policy | Permission evaluation, approval, quotas, isolation and target restrictions | Capability grants |
| Execution | Local process, browser sandbox, container, device bridge or remote worker | Execution job contract |
| Data | Git assets, local state, structured records and derived indexes | Asset identity and storage adapters |
| Evidence | Logs, test reports, measurements, digests, lineage and audit | Evidence record |

## 4. Composition lifecycle

`DISCOVER → SELECT_PROFILE → RESOLVE_TOOLS → CONFIGURE → VALIDATE → AUTHORIZE → PLAN → EXECUTE → VERIFY → RECORD`

The lifecycle separates planning from execution. A successful plan is not evidence that a workflow ran. A successful tool exit is not proof that its output is correct.

## 5. Deployment topology

### Android / constrained mobile

- Shell, lightweight project browser, capture, status, command handoff and selected local tools.
- Termux or other explicitly supported local runtime adapters.
- No root requirement.
- Heavy CAD, compilation, simulation and GPU workloads may be delegated to a trusted desktop or remote worker.
- Device access requires explicit platform permission and adapter-specific validation.

### Local desktop

- Primary execution host for development, CAD, simulation, data and fabrication workflows.
- Local Git worktrees, editor, terminals, test runners and external engines.
- Resource quotas and per-job isolation.

### Browser / PWA

- UI, lightweight local-first data capture and browser-safe tools.
- Browser storage is not treated as encrypted secret storage.
- Browser sandbox limitations must be reflected in capability declarations.

### Hybrid / distributed

- Local control plane with optional remote model, build or compute adapters.
- Remote execution is opt-in, endpoint-authenticated and policy-bound.
- Data transfer is explicit and recorded; local mode remains useful without remote providers.

## 6. Modularity strategy

Begin with a modular monolith for the workbench control plane. Separate modules by contracts, not by premature microservices. Extract a service only when independent security, scaling, ownership or deployment boundaries justify it.

## 7. Canonical and derived state

- Git: source code, specifications, manifests, schemas, decisions and reproducible recipes.
- Runtime database: transient jobs, UI preferences, local workspace state and caches.
- Evidence store: immutable or content-addressed logs and artifacts linked by digest and revision.
- Search/graph/vector indexes: rebuildable projections; never the sole canonical copy.
- External systems: authoritative for their own native project files and service-side state; imported copies retain origin and revision metadata.

## 8. Integration boundaries

UWIA consumes, but does not redefine:
- EKTA Studio shell, asset model and adapter strategy.
- ULOS proposal (PR #153; draft/unmerged) and its documented PWA/persistence boundaries. UWIA does not depend on that PR being merged.
- Plugin Orchestration manifests, permission vocabulary and deterministic DAG planning.
- UDDF device framing and device-profile boundaries.
- UAPGE and Android Forge packaging/build targets.
- VEL/VES visual models and specialist engineering systems.
- UKA and specialist atlases for domain context.

## 9. Open architecture decisions

UI framework, local API framework, editor embedding, plugin signing, sandbox implementation per OS, workspace persistence migration, remote worker protocol and model-provider routing require bounded spikes and separate ADRs. This document does not select vendors or claim those components are implemented.
