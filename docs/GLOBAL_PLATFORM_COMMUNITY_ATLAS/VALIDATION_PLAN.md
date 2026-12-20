# GPCA Validation Plan

## Validation targets

- JSON Schema correctness and schema-to-catalog compatibility.
- Stable IDs and unique canonical URLs.
- Relationship endpoint resolution.
- Required provenance fields and date formats.
- Duplicate detection without destructive merging.
- API adapter pagination, rate limits, retries and error handling.
- Secret and personal-data leakage scans.
- License/terms status visibility.
- Offline export and deterministic output.
- Persian RTL and English LTR rendering in the consuming UI.

## Acceptance criteria

1. Every seed record validates against its schema.
2. Every record has an ID, canonical URL, entity type and evidence status.
3. No two records share the same primary ID.
4. No relationship points to a missing entity.
5. Unknown facts remain null/unknown; they are not fabricated.
6. No API credentials or private data exist in fixtures.
7. All network adapters default to read-only.
8. Tests produce inspectable logs and reproducible commands.

## TEIR execution record

| Step | Result |
|---|---|
| Test | NOT_RUN — no repository test runner invoked |
| Evaluate | NOT_RUN |
| Identify deviation | Initial package is documentation/schema/seed only |
| Correct | NOT_RUN |
| Retest | NOT_RUN |
| Re-evaluate | NOT_RUN |

A future implementation must attach exact command, runtime, dependency versions, exit code and artifact/log path. A passing schema check does not validate API behavior, legal reuse or commercial eligibility.
