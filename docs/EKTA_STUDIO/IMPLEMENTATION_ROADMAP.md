# EKTA Studio — Implementation Roadmap

**Status:** PROPOSED  
**Planning principle:** deliver a useful vertical slice early; do not build a giant shell before proving asset navigation and safe editing.

## Phase 0 — Baseline and preservation audit

Deliverables:
- Capture default branch SHA and full tracked file inventory.
- Identify existing Workspace, Runtime, API routes, UI, schemas, tests and tool entry points.
- Map existing capability to proposed Studio modules.
- Record duplicate/overlap risks and explicit non-goals.
- Establish preservation test: no unintended deletions, renames or canonical ID changes.

Acceptance:
- Existing behavior and limitations documented with source paths.
- Every planned extension has a canonical owner path.
- No existing subsystem is duplicated or replaced.

## Phase 1 — Knowledge Explorer vertical slice

Deliverables:
- Unified asset catalog across existing documents, concepts, taxonomy, schemas, source code and projects.
- File tree + search + metadata inspector.
- File preview for Markdown/YAML/JSON and safe text formats.
- Concept/source/project cross-links.
- Unclassified and orphaned asset views.
- Exportable inventory JSON/CSV.

Acceptance:
- All tracked text assets in the selected scope are discoverable.
- Each result opens the exact canonical path and revision.
- Index can be rebuilt from Git without changing source assets.
- Tests verify path safety, stable IDs and no data loss.

## Phase 2 — Safe authoring and Git review

Deliverables:
- Draft/staging area separate from canonical files.
- Editor with syntax/schema validation.
- Diff preview, optimistic concurrency and conflict handling.
- Git branch/worktree integration.
- Review queue and explicit promotion/commit operation.

Acceptance:
- No direct unreviewed agent writes to protected/default branch.
- Every promotion has before/after diff and audit event.
- Failed writes leave canonical data unchanged.

## Phase 3 — Code Studio

Deliverables:
- VS Code/Code - OSS handoff or supported embedding spike.
- Python environment manager, terminal, tests and lint adapters.
- Source symbol index and dependency navigation.
- Android SDK/Gradle adapter and build evidence.
- Per-project environment manifests.

Acceptance:
- A sample Python project can be opened, tested and traced to its documentation.
- A sample Android project can run a deterministic CLI build where SDK/toolchain are available.
- Commands, versions, exit codes and artifacts are recorded.

## Phase 4 — Visual and 3D Studio

Deliverables:
- SVG/DXF preview and edit handoff.
- FreeCAD and Blender adapters.
- Project-level 2D/3D asset catalog.
- Geometry metadata and cross-links to components, BOM and simulations.
- STEP/STL/GLB/OBJ exchange workflow as appropriate.

Acceptance:
- A sample mechanical component links CAD source, drawing, exported mesh, BOM and verification report.
- Round-trip limitations and format conversions are recorded.

## Phase 5 — Simulation and experiment

Deliverables:
- Notebook and simulation job adapters.
- Parameterized experiment manifests.
- Reproducible inputs, seeds, environment and outputs.
- Result visualization and evidence attachment.

Acceptance:
- Same inputs and pinned environment reproduce results within declared tolerance.
- Failed or incomplete runs cannot be marked validated.

## Phase 6 — Grounded AI engineering

Deliverables:
- Retrieval over file, concept, graph, symbols and evidence.
- Context package with path, revision, line ranges and source citations.
- Agent plans and proposed patches.
- Role-separated reviewer/tester/auditor agents.
- Approval gates and audit trail.

Acceptance:
- Agent answers distinguish direct evidence, inference and unknowns.
- Agent cannot access undeclared paths, secrets or network capabilities.
- Agent patch is tested in an isolated worktree and reviewed before promotion.

## Phase 7 — Controlled self-evolution

Deliverables:
- EKTA self-model generated from code, schemas, routes, tests and docs.
- Architecture drift detection.
- Change impact analysis.
- Improvement proposal queue.
- Self-test and rollback/recovery workflow.

Acceptance:
- EKTA may propose changes to itself but cannot silently approve, merge, publish or expand its own permissions.
- Every change is traceable to a requirement, evidence, test and review.
- A known-good revision can be restored.

## First 30-day execution focus

1. Inventory and preservation audit.
2. Map existing Workspace/API and identify the smallest extension point.
3. Build a read-only unified asset catalog.
4. Add exact-path preview and knowledge/source relationships.
5. Add staging-based editing with diff, validation and Git branch.
6. Demonstrate one end-to-end vertical slice: concept → source → code → test → evidence.

Time estimates are planning targets, not commitments. Hardware, current code structure, licenses and available maintainers must be assessed before locking delivery dates.
