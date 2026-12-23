# EKTA Engineering Toolchain Orchestration

## DAG execution model

A workflow is a directed acyclic graph of typed task nodes. Each node declares input artifact types, output artifact types, adapter ID, resource profile, permission class, timeout, retry policy and evidence requirements. Graph validation rejects missing dependencies, cycles, incompatible artifact types and privilege escalation.

## Standard stages

`INTAKE → POLICY_CHECK → SOURCE_RESOLUTION → ENVIRONMENT_PREPARE → EXECUTE → OUTPUT_VALIDATE → EVIDENCE_CAPTURE → PACKAGE → REVIEW`

A blocked policy check terminates before execution. A failed stage preserves logs and intermediate artifacts in the run workspace and marks downstream nodes as not run.

## Domain routing

- CAD/drafting jobs route to CAD and drafting adapters.
- CAE jobs route to meshing and solver adapters after geometry and units checks.
- CAM jobs route to export-only toolpath preparation; machine control remains approval-gated.
- Reverse-engineering jobs route through capture, registration, reconstruction and dimensional validation.
- Linux build jobs run in isolated workspaces with pinned dependencies.
- Kali assessment jobs require an authorization artifact, target allowlist, time window and isolated environment.

## Reliability

Use content-addressed inputs, deterministic configuration, bounded retries, cancellation propagation, resource quotas and explicit cache invalidation. Do not retry non-idempotent physical or security actions automatically. Adapter output is treated as untrusted until validated.

## Operational rollout

1. Catalog and documentation (implemented in this slice).
2. Read-only adapter discovery and version probes.
3. Managed local workspace and artifact manifest.
4. CAD file inspection and format conversion in sandbox.
5. Non-physical CAE demonstration with a reference case.
6. Reverse-engineering validation with known calibration geometry.
7. CAM export and simulation only; machine connection remains blocked.
8. Authorized Kali lab pipeline with synthetic or owned targets.
9. Approval-gated write/device/physical adapters after separate safety review.
