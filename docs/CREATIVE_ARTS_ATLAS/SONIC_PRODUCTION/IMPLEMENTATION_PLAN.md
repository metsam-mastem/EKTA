# Sonic Production Lab — Runtime Implementation Plan

**Revision:** 0.1.0  
**Status:** PROPOSED

## Work packages

| WP | Work package | Output | Dependency | Exit condition |
|---|---|---|---|---|
| WP-01 | Contract and fixture validation | JSON Schemas, valid/invalid fixtures | Current package | SAT-SND-001–004 pass |
| WP-02 | Local asset registry | SQLite or filesystem-backed index; CRUD and lineage | WP-01 | CRUD, uniqueness and lineage tests pass |
| WP-03 | Artifact intake | Safe staging, MIME inspection, SHA-256, metadata extraction | WP-02 | Integrity and path-boundary tests pass |
| WP-04 | Provider adapter interface | Provider-neutral request/response and error types | WP-01 | Fake-provider contract tests pass |
| WP-05 | ElevenLabs manual/API adapter | Approved capability mapping and provider integration | WP-04, account terms/approval | No paid call without explicit approval |
| WP-06 | Review and release gate | Creative/technical/rights state machine | WP-02, WP-03 | Negative release tests pass |
| WP-07 | Export and delivery pack | Master, metadata, prompt, provenance, usage note | WP-06 | Reproducible delivery manifest |
| WP-08 | EKTA integration | Knowledge Asset links, navigation, CI | WP-01–07 | Repository checks and integration tests pass |

## Recommended implementation order

Begin with WP-01 using repository-supported schema tooling. Then implement WP-02 and WP-03 as local-first operations. Use a fake provider for WP-04 tests before connecting any paid provider. The ElevenLabs adapter remains disabled until its current API contract, plan rights, cost behavior and authentication are confirmed.

## Resource and cost controls

- No cloud service or hosted database is required for the initial local registry.
- Prefer SQLite and ordinary files for the first implementation.
- No paid generation is needed for schema, registry, checksum or fake-provider tests.
- External provider execution is opt-in and requires per-job approval.
- Do not add a new runtime dependency without checking existing repository dependencies and CI conventions.
