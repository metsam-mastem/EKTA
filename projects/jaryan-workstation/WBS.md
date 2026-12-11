# Work Breakdown Structure

**Baseline:** JWSTN 0.1.0 · Future work statuses are not execution claims.

| WBS | Work package | Deliverable | Exit evidence | State |
|---|---|---|---|---|
| 1.0 | Product/governance | Scope, ADRs, traceability | Reviewed baseline | IMPLEMENTED |
| 1.1 | Repository integration | Isolated project path/branch | Tree and diff review | IN PROGRESS |
| 2.0 | Core API | Health and workspace endpoints | Contract tests | IMPLEMENTED |
| 2.1 | Workspace persistence | Safe local metadata | Create/list/traversal tests | IMPLEMENTED |
| 2.2 | Web console | Same-origin workspace UI | Browser acceptance suite | IMPLEMENTED; browser test NOT RUN |
| 2.3 | CLI/service packaging | Reproducible launch/config | Install/run tests | PARTIAL |
| 3.0 | Runtime supervisor | Adapter lifecycle/event model | Adapter contract tests | PLANNED |
| 3.1 | Process adapter | Structured argv, cwd/env allowlist, timeout | Process integration tests | PLANNED |
| 3.2 | WASM adapter | WASI runtime integration | Isolation tests | PLANNED |
| 3.3 | OCI adapter | Rootless container backend | Runtime security tests | PLANNED |
| 4.0 | Policy engine | Default-deny authorization/approvals | Policy matrix tests | PLANNED |
| 4.1 | Sandbox profiles | Isolation declarations/enforcement | Escape/resource tests | PLANNED |
| 5.0 | Model gateway | Local model discovery/inference | Offline inference tests | PLANNED |
| 5.1 | MCP gateway | Allowlisted MCP adapters | Scope/approval tests | PLANNED |
| 6.0 | Android app | Native shell/runtime client | APK and device tests | PLANNED |
| 6.1 | Device bridge | USB/Bluetooth/Android adapters | Permission/hardware tests | PLANNED |
| 7.0 | OS track | Boot/kernel/DT/firmware feasibility | Compatibility dossier | PARALLEL R&D |
| 7.1 | OS image prototype | Non-destructive build artifact | Emulator/test-hardware validation | BLOCKED pending evidence |
| 8.0 | Release engineering | CI, SBOM, signed artifacts | Reproducible release evidence | PLANNED |
| 9.0 | Commercial readiness | Licensing, privacy, support, threat model | Review records | PLANNED |

## Delivery sequence
A: repository/API/workspace/Web. B: packaging/config/logs/schema validation. C: policy engine and safe process adapter. D: WASM/OCI/MCP/model adapters. E: Android client/device bridge. OS track runs in parallel with no device writes.

## Change control
Each work package needs owner, input revision, acceptance evidence and status. Scope changes require an ADR or approved change record. OS-track changes must not silently alter Android/Linux MVP assumptions.
