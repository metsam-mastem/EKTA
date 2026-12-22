# JARYAN OS Roadmap
A planned artifact is not an implemented feature.

| Phase | Deliverables | Exit criteria | Status |
|---|---|---|---|
| 0 Foundation | Product boundary, architecture, PRD, capability/runtime/workflow/agent contracts | Documents reviewed; schema parsed; dependencies mapped | IN PROGRESS |
| 1 Thin vertical slice | Local shell, project/workspace store, capability registry, process adapter | Create workspace; register tool; invoke under policy; export evidence | NOT STARTED |
| 2 Workflow runtime | Typed DAG, scheduler, events, checkpoints, approval nodes | Sample workflow validates, runs, cancels and resumes under tests | NOT STARTED |
| 3 Agent runtime | Principal identity, task planner, scoped tools, trace/evidence | Agent cannot exceed grants; denial/revocation tests pass | NOT STARTED |
| 4 Spatial/math | Units, coordinate frames, geometry objects, 3D/graph views | Frame/unit validation and 2D fallback UX pass | NOT STARTED |
| 5 Multi-runtime | WASM, web, Python/Node, OCI, GPU/model adapters | Per-adapter isolation and compatibility evidence | NOT STARTED |
| 6 Federation | Remote workers, sync, enterprise identity/policy | Trust boundaries, offline behavior and conflict recovery validated | NOT STARTED |
| 7 OS distribution | Installable Linux distribution; later Android/desktop integration | Upgrade, recovery, driver, security and hardware matrix validated | NOT STARTED |

## First vertical slice
Project → Workspace → Capability manifest → Policy decision → Runtime invocation → Output validation → Evidence record → UI inspection.

Do not start with a 3D desktop, plugin marketplace or autonomous multi-agent swarm. Those depend on the verified execution loop.
