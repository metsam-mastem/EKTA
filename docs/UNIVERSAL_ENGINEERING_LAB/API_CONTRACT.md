# UEIL Read-only API Contract

**Version:** 0.1.0  
**Runtime module:** runtime/ekta_runtime/ueil.py  
**Integration:** existing EKTA FastAPI application  
**Mutability:** GET-only; no device actuation or cloud dispatch endpoint is exposed.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | /api/v1/ueil/capabilities | List the validated capability catalog |
| GET | /api/v1/ueil/capabilities/{capability_id} | Retrieve one exact capability |
| GET | /api/v1/ueil/deployment-profiles | List validated deployment profiles |
| GET | /api/v1/ueil/deployment-profiles/{profile_id} | Retrieve one exact deployment profile |

## Capability query parameters

- domain: optional exact domain filter, maximum 80 characters.
- risk_class: optional exact risk class filter, maximum 40 characters.

Filtering changes only the returned projection. It does not grant access or change implementation status.

## Response semantics

Collection responses contain catalog_version, status, items and count. Capability responses additionally preserve the authority field. Unknown exact identifiers return HTTP 404. Catalog/schema load or validation errors fail runtime initialization rather than silently exposing an invalid catalog.

## Security boundary

These endpoints are read-only catalog projections. They do not enumerate host devices, access serial ports, issue SCPI commands, run shell commands, submit compute jobs, invoke MCP tools, flash firmware, control motors, enable machine outputs or dispatch cloud workloads.

A future execution API requires a separate reviewed contract for identity, authorization, approval, job digest, sandbox, resource quotas, audit, cancellation, local interlocks and safety case. No such authority is inferred from this API.
