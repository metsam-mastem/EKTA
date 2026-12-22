# ECEE Integration into EKTA Execution Environment

ECEE adds an isolated Python worker adapter to the existing execution environment. It does not replace the canonical workflow planner, capability registry, approval policy, artifact manager or evidence records.

- Runtime implementation: `runtime/ekta_runtime/compute.py`
- API namespace: `/api/v1/compute`
- Worker image: `projects/compute-engine/`
- Operations and security: `docs/COMPUTE_ENGINE/`
- CI: `.github/workflows/compute-engine-ci.yml`

The current implementation is a synchronous Docker adapter. Durable distributed queueing, remote worker enrollment, MCP server exposure, notebook sessions, artifact downloads and multi-tenant authorization remain explicit future adapters and must not be marked available until implemented and tested.
