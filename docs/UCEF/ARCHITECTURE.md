# EKTA Universal Capability & Execution Fabric (UCEF)

## Purpose
UCEF unifies every EKTA engine, tool, agent, model, workflow, service and interface under one discoverable lifecycle. It is an integration layer over existing runtime modules, registries, schemas, workspaces and studios—not a replacement for them.

## Universal capability contract
Each registered item has a stable ID, name, kind, semantic version, lifecycle status, entrypoint, interfaces, domains, dependencies, permissions, memory/context/artifact/execution profiles and optional UI route. The JSON Schema is `schemas/capability-runtime.schema.json`; the initial registry is `registry/capabilities.json`.

## Five planes
1. **Control plane:** registry, lifecycle, policy, health, dependency and access decisions.
2. **Memory/context plane:** durable knowledge and metadata in SQLite; scoped context snapshots in the fabric store; existing UCM and knowledge graph remain specialized backends.
3. **Workspace/artifact plane:** isolated per-workspace directories, run-linked artifacts, temporary staging and retention/cleanup policies.
4. **Execution plane:** adapters are explicitly bound by trusted code. Registry presence never implies executable code. No arbitrary shell or dynamic import from user input.
5. **Experience plane:** Workbench, API, CLI and future mobile/offline interfaces consume the same registry and execution contracts.

## Storage layout
- `.ekta/fabric/fabric.sqlite3`: capability, context, workspace, run, artifact and event metadata.
- `.ekta/fabric/artifacts/<artifact-id>/`: durable generated outputs.
- `.ekta/fabric/tmp/`: ephemeral data; safe to clean under retention policy.
- `.ekta/fabric/contexts/`: reserved for context snapshots and exports.
- `.ekta/fabric/workspaces/<workspace-id>/`: isolated work areas.
- `registry/capabilities.json`: version-controlled canonical seed registry.

SQLite is the initial compact local-first metadata store. The API is designed so future Postgres, graph and vector adapters can be introduced without changing capability IDs or public contracts.

## Execution safety
A capability can be listed and inspected without being runnable. Only trusted adapter functions registered by the host can execute. A missing adapter returns `blocked`, not fake success. Permissions are descriptive at this stage and must be enforced by the future sandbox/worker boundary before network, filesystem or model access is granted. Do not expose this API to untrusted networks without authentication and authorization.

## Lifecycle
`planned → registered → ready → degraded → disabled → retired`. Promotion to ready requires an adapter, dependency checks, permissions review and tests. Every run receives a unique ID and status; outputs should be written as artifacts linked to that run.

## API
- `GET /api/v1/fabric/capabilities`
- `GET /api/v1/fabric/capabilities/{id}`
- `POST /api/v1/fabric/capabilities/{id}/run`
- `POST /api/v1/fabric/contexts`
- `POST /api/v1/fabric/workspaces`
- `POST /api/v1/fabric/artifacts`
- `GET /api/v1/fabric/artifacts?capability_id=...`

## Integration rule
Existing engines keep their domain-specific data models. They register a capability descriptor and expose an adapter; UCEF provides common discovery, context handoff, workspace allocation, run tracking and artifact indexing. Avoid duplicate registries for the same object; migrations should point legacy registry entries to the canonical capability ID.
