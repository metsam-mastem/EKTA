# JARYAN Workstation

**Product ID:** JARYAN-WORKSTATION  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — bounded local control-plane MVP; multi-target product remains staged  
**Repository:** EKTA  
**Runtime policy:** LOCAL-FIRST  
**Delivery target:** ALL  
**OS track:** PARALLEL

## Product configuration

| Parameter | Fixed value |
|---|---|
| Repository | `metsam-mastem/EKTA` |
| Delivery | Android App, Web Workbench, Linux Runtime, OS Track |
| Runtime | Local-first; remote services are optional adapters |
| OS Track | Parallel R&D; not a prerequisite for the Android-hosted MVP |
| Initial device | Xiaomi 2312DRA50G / garnet / ARM64 |
| Execution policy | Deny by default; controlled autonomy |
| Destructive device operations | Prohibited in this project scope |

## Scope boundary

JARYAN Workstation is an additive EKTA subsystem. It reuses EKTA's existing taxonomy, Android Forge, Studio adapter model, Plugin Orchestration, evidence conventions and repository governance. It does not replace them.

The product is delivered as four independently releasable targets over shared versioned contracts:

1. **Android Control App** — device status, approvals, local runtime lifecycle and secure pairing.
2. **Web Workbench** — browser-based control and observability UI. A local agent/runtime is required for device and filesystem access.
3. **Linux Runtime** — local API, workspace/process services, adapter host and optional sandbox/container backends.
4. **OS Track** — parallel kernel/boot/device-support research and eventual custom image work. No flash, wipe, bootloader unlock or partition modification is part of the current work.

## Current implementation

The V0.1 slice provides:
- local FastAPI control-plane service;
- loopback-only default CLI binding;
- read-only health and capability endpoints;
- action-plan endpoint that always denies execution until a trusted authorization broker exists;
- input validation and regression tests.

It does **not** execute shell commands, start containers, install packages, expose MCP tools, access Android private data, elevate privileges, or control physical devices. Those are future capabilities and require separate contracts, implementation and security validation.

## Architecture and delivery documents

- [System architecture](ARCHITECTURE.md)
- [Work breakdown structure](WBS.md)
- [API contracts](API_CONTRACTS.md)
- [Repository structure](REPOSITORY_STRUCTURE.md)
- [Security model](SECURITY_MODEL.md)
- [CI/CD and release](CICD.md)
- [Acceptance tests](ACCEPTANCE_TESTS.md)
- [MVP operation](MVP.md)
- [Device compatibility](DEVICE_COMPATIBILITY.md)

## Run the MVP

From the EKTA repository root, with the project dependencies installed:

```bash
PYTHONPATH=runtime python -m ekta_runtime.jaryan_workstation
```

The service binds to `127.0.0.1:8765` by default. OpenAPI is available at `http://127.0.0.1:8765/docs`.

For tests:

```bash
pytest -q tests/test_jaryan_workstation.py
```

## Maturity and evidence

| Capability | State |
|---|---|
| Product configuration and architecture | IMPLEMENTED (documentation) |
| Local API bootstrap | IMPLEMENTED |
| Default loopback binding | IMPLEMENTED |
| Read-only health/capability API | IMPLEMENTED |
| Deny-by-default action planner | IMPLEMENTED |
| Automated regression tests | IMPLEMENTED; execution evidence pending CI |
| Android application | PROPOSED |
| Web Workbench | PROPOSED |
| Linux process/sandbox/container execution | PROPOSED |
| MCP gateway | PROPOSED |
| Custom OS image / boot integration | RESEARCHED / NOT RUN |
| Device flashing or wipe | PROHIBITED |

A file or interface being specified does not mean its target capability is implemented. Status promotion requires test/build evidence.
