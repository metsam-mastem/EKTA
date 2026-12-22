# HES Hardware Worker Contract

**Version:** 0.1.0  
**Status:** PROPOSED — contract only; no worker runtime is claimed  
**Related:** `schemas/agent-task.schema.json`, `schemas/plugin-manifest.schema.json`, HES Adapter Contract

## 1. Definition

A Hardware Worker is a bounded execution process that performs one declared engineering operation using an approved adapter. It is not the architect, policy authority, unrestricted shell, device daemon or autonomous operator.

## 2. Worker classes

| Worker | Input | Permitted initial mode | Output |
|---|---|---|---|
| Repository Inspector | Project path, revision, file allowlist | READ_ONLY | File inventory, metadata, hashes |
| Datasheet Extractor | Datasheet reference and extraction profile | READ_ONLY | Candidate fields with page/section provenance |
| EDA Project Inspector | Native project/export files | READ_ONLY | Project structure, layer/net/component inventory |
| Simulation Worker | Model, parameters, simulator profile | SIMULATE after approval | Run manifest, logs, raw results |
| Firmware Build Worker | Source revision, board/core and lockfile | BUILD after approval | Reproducible build record and binary hash |
| Test Data Processor | Raw measurement files and calibration metadata | READ_ONLY | Processed data, uncertainty and plots |
| Device Inventory Worker | Explicitly selected device and read-only interface | READ_ONLY | Device identity, firmware and interface inventory |

Flashing, GPIO actuation, power control, measurement instrument control and destructive operations are separate high-risk worker classes and are disabled in this baseline.

## 3. Job envelope

A job must carry:
- `job_id`, `task_id`, `worker_type`, `contract_version`.
- `requested_action` and exact `target` (repository revision, project path or device identity).
- Input artifact references with content hashes.
- Adapter identifier, version constraint and declared capability.
- Permission grant reference, approver, scope and expiry.
- Resource budget: wall time, CPU/memory, storage and network policy.
- Workspace root and allowed read/write paths.
- Preconditions, stop conditions and expected outputs.
- Acceptance criteria and evidence policy.

Missing required fields, ambiguous target, hash mismatch, expired grant or unsupported adapter capability yields `BLOCKED`.

## 4. Execution protocol

1. Validate job schema and policy.
2. Resolve and verify immutable inputs.
3. Confirm adapter identity, version, capabilities and health.
4. Confirm grant scope and expiry through the external authorization service.
5. Establish isolated workspace and resource limits.
6. Record pre-run state and manifest.
7. Execute only the declared operation.
8. Capture complete logs, exit status, timing and output inventory.
9. Hash output artifacts and validate expected output schema.
10. Run authorized postconditions and independent checks.
11. Return structured result and immutable evidence references.
12. Clean temporary resources without deleting user artifacts.

## 5. Failure behavior

- No retry for a physical side effect unless idempotency is proven and explicitly allowed.
- Retry of a deterministic read-only operation may be bounded and logged.
- Stop on scope expansion, identity mismatch, thermal/electrical limit, unexpected output, lost communications, corrupted inputs or authorization failure.
- Preserve partial outputs and mark them incomplete.
- Never translate timeout, missing log or absent measurement into PASS.

## 6. Result envelope

`status` is one of `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`, `CANCELLED`. Result includes job/task IDs, worker and adapter versions, input hashes, grant reference, start/end timestamps, exit code, outputs/hashes, logs, checks, deviations, evidence references and operator handoff.

## 7. Isolation and security

Workers run with least privilege, deny-by-default network, explicit filesystem allowlists, no ambient credentials, no privilege escalation, no dynamic code loading from untrusted artifacts and bounded resource consumption. Device identity must be rechecked immediately before any authorized device operation. Secrets never enter logs or artifacts.

## 8. Current implementation boundary

This document defines a target contract. EKTA currently has agent profiles, plugin orchestration foundations and HES read-only/behavioral components, but this document does not establish a deployed hardware worker scheduler, sandbox, permission broker or physical-device execution path.
