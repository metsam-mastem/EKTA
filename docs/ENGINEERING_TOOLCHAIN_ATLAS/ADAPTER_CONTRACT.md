# Engineering Tool Adapter Contract

## Required descriptor

Each adapter descriptor contains:
- Stable tool identifier and canonical software/catalog reference.
- Upstream project URL, repository URL, release/version probe and license evidence state.
- Supported operating systems, architectures and deployment modes.
- Capabilities and explicit exclusions.
- Accepted and emitted MIME types/file extensions.
- Invocation mode: CLI, library, API, GUI handoff or manual.
- Input validation and output validation handlers.
- Workspace root, read/write scope and temporary-file policy.
- Network access policy, privilege requirements and hardware/device access.
- Timeout, cancellation, CPU/memory/disk limits and log redaction.
- Provenance fields, health probe and evidence references.

## Adapter lifecycle

`UNREGISTERED → DISCOVERED → REVIEWED → ENABLED → HEALTHY`

Failure states: `UNAVAILABLE`, `INCOMPATIBLE`, `LICENSE_BLOCKED`, `POLICY_BLOCKED`, `HEALTH_FAILED`. A tool may be discovered without being enabled. Health checks must not modify user data or devices.

## Invocation model

The orchestrator submits a typed job object, not a shell command string. Arguments are constructed from schema-validated fields. Commands run without a shell by default, with a fixed executable path, controlled environment, isolated working directory and bounded output. No automatic `sudo` or privilege escalation.

## Permission classes

- P0: metadata and version inspection.
- P1: read-only project/file inspection.
- P2: isolated, reversible computation and export to a managed workspace.
- P3: writes to a user-selected project workspace; explicit approval.
- P4: host configuration, network assessment, firmware/device flashing or physical machine control; explicit approval per operation and target.
- P5: destructive, safety-critical or out-of-scope action; blocked unless a separately reviewed procedure authorizes it.

## Evidence

Adapter output is not proof of engineering correctness. Physical validity requires suitable measurement, calibration, uncertainty and independent verification. Security tool output requires scope and context review.
