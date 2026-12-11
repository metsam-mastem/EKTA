# Sonic Production Lab — Acceptance Tests

**Revision:** 0.1.0  
**Status:** PROPOSED — execution pending

| ID | Test | Expected result | Current status |
|---|---|---|---|
| SAT-SND-001 | Validate sonic asset example against asset schema | Schema-valid planning record | NOT RUN |
| SAT-SND-002 | Validate provider manifest against adapter schema | Schema-valid research adapter | NOT RUN |
| SAT-SND-003 | Reject an asset with an invalid SHA-256 | Validation failure | NOT RUN |
| SAT-SND-004 | Reject unknown top-level properties | Validation failure | NOT RUN |
| SAT-SND-005 | Reject release when rights are UNKNOWN or review is NOT_RUN | Release gate blocks | NOT RUN |
| SAT-SND-006 | Preserve parent/derivative references on revision | Distinct asset IDs and resolvable lineage | NOT RUN |
| SAT-SND-007 | Ensure paid generation requires explicit approval | No provider request without approval | NOT RUN |
| SAT-SND-008 | Ensure provider errors/credit failures do not create an audio asset | Job is BLOCKED/FAILED; no fake artifact | NOT RUN |
| SAT-SND-009 | Ensure API credentials are absent from Git records | Secret scan clean | NOT RUN |
| SAT-SND-010 | Verify generated file checksum against stored bytes | Exact SHA-256 match | NOT RUN |
| SAT-SND-011 | Ensure reference asset IDs have rights/preflight records | Missing or unauthorized reference blocks generation | NOT RUN |
| SAT-SND-012 | Verify release use matches declared rights scope | Mismatch blocks release | NOT RUN |

## Execution evidence requirements

A test can be marked PASS only with command, tool/version, input revision, timestamp and output evidence. Schema validity alone does not establish creative quality, technical quality or legal clearance.

## Exit criteria for runtime implementation

- Schema and example fixtures validate.
- Registry can create, retrieve and version asset records.
- SHA-256 is calculated from stored bytes, not user-supplied metadata.
- Provider calls are isolated behind an adapter and cost approval gate.
- Release gate is enforced by code and has negative tests.
- CI runs schema, fixture, link and secret checks.
