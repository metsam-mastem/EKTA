# JARYAN OS — Product Specification
**Document:** JOS-PRD-0001 | **Version:** 0.1.0 | **Status:** PROPOSED

## Personas
Individual makers/developers; multidisciplinary engineering teams; researchers combining mathematics, datasets and papers; enterprise operators requiring policy, audit and private deployment.

## Primary journeys
1. Create/open an isolated project and restore workspace state.
2. Discover a capability by intent, type, compatibility, license and trust.
3. Compose capabilities into a workflow and inspect its data/control graph.
4. Run locally or on a selected execution node.
5. Assign an agent a bounded task and inspect its plan, tool calls and evidence.
6. Switch the same project between 2D, 3D, graph, command and agent views without duplicating project state.
7. Export a reproducible project bundle including manifest, dependencies, workflow definitions and evidence.

## Product modules
| Module | Responsibility | Initial acceptance |
|---|---|---|
| Workspace Shell | Navigation, sessions, layouts, project switcher | Create/open/save/restore |
| Project Boundary | Isolated context, paths and metadata | No implicit cross-project reads/writes |
| Capability Registry | Search and resolve tools | Manifest validation and deterministic resolution |
| Tool Host | Invoke local capabilities | Typed I/O, timeout, cancellation |
| Runtime Manager | Select and supervise adapters | Process/WASM lifecycle logs |
| Workflow Studio | Build and inspect graphs | Validate and execute sequential workflow |
| Agent Console | Task delegation and observation | Scoped agent with allowlisted tools |
| Math & Spatial Studio | Units, frames, geometry and 3D view | Unit/frame validation |
| Data Explorer | Files, objects, graph and provenance | Inspect metadata and relations |
| Governance Console | Policies, approvals, audit | Deny unauthorized operation and record decision |
| Extension Catalog | Install/update/remove packages | Provenance and compatibility checks |
| Observability | Logs, traces, metrics and evidence | Correlate invocation to workflow |

## UX modes
2D desktop (efficient default); optional spatial 3D; graph canvas; command; agent; accessible mode with keyboard, screen reader, reduced motion and high contrast.

## Non-functional requirements
Local-first baseline; plugin failure cannot crash shell; no implicit filesystem/network access; project boundaries enforced at service layer; each execution has correlation ID, principal, capability version, runtime, timestamps and terminal status; resource budgets and cancellation; open-format data export; usable without 3D acceleration or AI model; Persian RTL and English LTR support without locale assumptions in identifiers.

## v0.1 acceptance gates
- Workspace create/save/reopen/export.
- Project A cannot access Project B through ordinary capability APIs.
- Capability manifest validated before registration.
- Invocation requires principal and policy decision.
- Workflow validator catches missing nodes, invalid edges, cycles in DAG mode and incompatible ports.
- Sample workflow runs through process adapter with timeout and cancellation.
- Agent cannot invoke capability outside its grant set.
- Evidence export is independently inspectable.
- CI tests run on exact proposed commit.

## Deferred
Custom kernel, production container orchestration, unrestricted marketplace, real-time collaboration, certified engineering solvers, full CAD/BIM authoring, automatic device flashing and autonomous privileged administration.
