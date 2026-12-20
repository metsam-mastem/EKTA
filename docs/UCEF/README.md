# UCEF — Universal Capability & Execution Fabric

This folder documents the shared capability layer. Start with [architecture](ARCHITECTURE.md).

## First implementation slice
- Canonical seed registry: `registry/capabilities.json`
- Contract: `schemas/capability-runtime.schema.json`
- Local SQLite + filesystem service: `runtime/ekta_runtime/capability_fabric.py`
- API: `/api/v1/fabric/*`
- Hub UI: `/capabilities`
- Tests: `tests/test_capability_fabric.py`

## Start locally
Install the project and run the existing FastAPI application as documented by the repository. Open `/capabilities` after the server is ready. The fabric initializes its local store under `.ekta/fabric/` and imports the version-controlled seed registry at startup.

## Current limits
This is a foundation, not a claim that every engine is executable. A capability without a trusted adapter is explicitly reported as `blocked`. The current temporary area has no automated TTL sweeper yet. Permissions are recorded but are not yet a complete sandbox enforcement system. Keep the service on loopback until authentication and policy enforcement are deployed.
