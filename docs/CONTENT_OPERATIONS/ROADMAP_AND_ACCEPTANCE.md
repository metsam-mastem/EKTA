# CODE — Roadmap and Acceptance

**Revision:** 0.1.0  
**Status:** PROPOSED

## Phase 0 — Repository integration baseline

Deliver: subsystem ownership crosswalk, product/service catalog, channel adapter contract, content lifecycle, data model, initial schemas and documentation navigation.

Exit criteria: no duplicate agent runtime, workflow engine, media store or social connector; existing links resolve; schemas parse and validate examples; rights, approval and secret-handling invariants are documented.

## Phase 1 — Local Content Operations MVP

Deliver: local-first content/project registry, editorial calendar, immutable revisions, brand profile records, manual channel registry, exportable channel-specific package and approval checklist.

Exit criteria: CRUD and revision tests pass; one content item produces at least two variants with lineage; local export works offline; publication cannot be invoked; no secret or binary media is committed to Git.

## Phase 2 — Creative production integration

Deliver: JARYAN project/task/asset reference adapter, media manifest and hash verification, content-to-creative brief mapping, QA and reviewer handoff.

Exit criteria: existing JARYAN IDs remain canonical; CODE brief hands off without duplicate asset ownership; failed or incomplete production tasks remain visible.

## Phase 3 — Official distribution adapters

Deliver: capability discovery and snapshot persistence, adapter SDK, normalized result/error types, first approved official provider write operation if current platform permissions permit, publication ledger, idempotency and reconciliation.

Exit criteria: controlled-account integration tests and exact API version evidence; approval binds exact payload/account/operation; unknown outcome cannot be blindly retried; unsupported features fall back to manual export.

## Phase 4 — Analytics and optimization

Deliver: provider/manual metric ingestion, metric dictionary and reporting windows, campaign attribution and channel comparisons, evidence-backed recommendations.

Exit criteria: every metric includes source, definition, timestamp and window; derived calculations are reproducible; missing or stale metrics are marked, not fabricated.

## Phase 5 — Agency and commercial platform

Deliver: authenticated identity and role model, tenant-isolated records/storage/secrets, usage metering and cost limits, billing integration behind explicit approval, export/deletion/retention workflows and support operations.

Exit criteria: security review, tenant isolation tests, restore drill and privacy review; licensing and customer legal documents approved by qualified reviewers; paid-pilot evidence and unit economics recorded.

## Acceptance matrix

| ID | Requirement | Evidence | Current status |
|---|---|---|---|
| CODE-A01 | Product boundaries reuse JARYAN, ICI, ESPC and existing orchestration | Crosswalk docs | NOT RUN |
| CODE-A02 | Content item schema is valid JSON Schema | Schema validator | NOT RUN |
| CODE-A03 | Channel adapter schema is valid JSON Schema | Schema validator | NOT RUN |
| CODE-A04 | Every public write requires exact scoped approval | Runtime policy tests | NOT IMPLEMENTED |
| CODE-A05 | Publication attempt supports idempotency and UNKNOWN reconciliation | Integration tests | NOT IMPLEMENTED |
| CODE-A06 | Media bytes and secrets remain outside Git | Repository and secret scans | NOT RUN |
| CODE-A07 | Channel-specific variants preserve source lineage | Domain tests | NOT IMPLEMENTED |
| CODE-A08 | Manual export works without external API | Export tests | NOT IMPLEMENTED |
| CODE-A09 | Metrics retain source and reporting window | Data validation tests | NOT IMPLEMENTED |
| CODE-A10 | Multi-tenant access is isolated | Security tests | NOT IMPLEMENTED |

## TEIR verification record

- Test: NOT RUN — documentation and JSON Schema files only; no local checkout or repository CI execution was performed.
- Evaluate: NOT RUN — no schema validator output or GitHub Actions run evidence is attached.
- Identify deviation: runtime, adapter execution, UI, scheduler, analytics ingestion and commercial operations are outside this phase.
- Correct: NOT APPLICABLE in this documentation-only deposit.
- Retest: NOT RUN.
- Re-evaluate: NOT RUN.

Do not promote this phase to IMPLEMENTED or VALIDATED until exact-revision CI and required acceptance evidence are available.
