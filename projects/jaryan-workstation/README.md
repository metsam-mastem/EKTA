# JARYAN Workstation

**Product ID:** JWSTN · **Version:** 0.2.0 · **Status:** MVP foundation

JARYAN Workstation is a local-first engineering workstation for orchestrating workspaces, developer tools, controlled execution environments and governed AI agents across Android, Web, Linux and a parallel OS research track.

## Product baseline

| Parameter | Baseline |
|---|---|
| Repository | EKTA canonical repository |
| Delivery | All: repository, Android App, Web App, Linux Runtime, OS track |
| Runtime | Local-first; remote services are optional adapters |
| OS Track | Parallel R&D; not an MVP prerequisite |
| Initial device | Xiaomi 2312DRA50G / garnet / ARM64 / Android 16 |
| Privilege | No root assumed; no device modification |

## MVP implemented

- Python 3.11+ standard-library local service.
- Loopback-only bind (127.0.0.1); non-loopback binds rejected.
- GET /api/v1/health and GET /api/v1/workspaces.
- POST /api/v1/workspaces with bounded JSON input and safe path validation.
- Same-origin Web control surface at /ui.
- Default-deny policy engine and fixed read-only Process Adapter (python.version only).\n- Process discovery and invocation API; 3-second timeout and 4096-character output caps.\n- JSONL invocation audit records; cross-origin mutation rejection.\n- Twenty-five unit/integration tests.

This is a functional development MVP, not a hardened multi-user or production service. It does not expose a shell or caller-controlled argv. The only process operation is a fixed Python version diagnostic. It does not install packages, create containers, access Android private/system partitions, invoke MCP tools or elevate privileges.

## Run locally

From this directory, launch directly from source:

    PYTHONPATH=src python -m jaryan_workstation --data-dir "$HOME/.jaryan-workstation" --host 127.0.0.1 --port 8765

Alternatively, install the package in editable mode with pip install -e . and then run python -m jaryan_workstation. Open http://127.0.0.1:8765/ui.

Run tests:

    PYTHONPATH=src python -m unittest discover -s tests -v

Data is written outside the Git source tree.

## Process execution boundary\n\nGET /api/v1/processes/commands lists the fixed diagnostic registry. POST /api/v1/processes/execute accepts only a registered command ID. The current allowlist contains python.version; arbitrary executables, arguments, working directories and environment variables are not accepted. This is a controlled process-invocation primitive, not a general sandbox.\n\n## Engineering documents

See ARCHITECTURE.md, PRODUCT_SPEC.md, WBS.md, API_CONTRACTS.md, SECURITY_MODEL.md, CI_CD.md, ACCEPTANCE_TESTS.md and OS_TRACK.md.

## Relationship to JARYAN OS

projects/jaryan-os/ remains an independent, broader computational-environment project. Workstation is the productized workstation/control-plane delivery. OS R&D is related through explicit versioned contracts; this directory does not rewrite or absorb JARYAN OS.

## Device safety

No wipe, bootloader unlock, partition change, firmware operation, flash, root installation or OS replacement is part of this MVP. Any future device-affecting operation requires a separate plan, exact compatibility evidence, explicit approval and a recovery procedure.
