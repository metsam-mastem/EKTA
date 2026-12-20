# SHEED-FORGE Job Contract

**Document ID:** EKTA-SF-CON-0001  
**Schema:** `schemas/sheed-forge-job.schema.json`  
**Schema version:** 1.0.0

## Required fields
- `schema_version`: contract version, independent from application version.
- `job_id`: stable unique identifier for this execution request.
- `operation`: explicit operation.
- `geometry`: representation, engine and units.
- `parameters`: engine-specific, validated values.
- `outputs`: requested output formats.
- `validation`: required quality gates.
- `provenance`: optional source references and input hashes.

## Invariants
1. Units are explicit; no implicit unit conversion.
2. Unknown fields fail closed unless a schema version explicitly allows extensions.
3. Engine and geometry representation must be compatible.
4. Input paths must resolve inside approved input roots.
5. External URLs are references, not trusted file inputs; download must be a separate bounded intake stage.
6. Job identifiers are sanitized and cannot form filesystem paths.
7. A requested gate cannot be silently downgraded.
8. Build and publish are separate operations with separate permissions.

## Status model
`RECEIVED → VALIDATING → QUEUED → BUILDING → QA_VALIDATING → PACKAGING → DELIVERED`

Terminal failures: `REJECTED`, `BUILD_FAILED`, `QA_FAILED`, `PACKAGE_FAILED`, `CANCELLED`.

Each transition records timestamp, runner identity, software versions, source revision and outcome.
