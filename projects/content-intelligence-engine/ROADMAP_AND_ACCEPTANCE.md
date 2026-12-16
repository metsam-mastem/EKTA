# CIE — Implementation Roadmap and Acceptance Criteria

**Document ID:** EKTA-CIE-ROADMAP-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — no implementation phase marked PASS

## Phase 0 — Repository integration and contract baseline

Deliverables: bounded-context crosswalk, source catalog, architecture, data contracts, security controls, decision records and fixtures plan.

Exit criteria:
- No duplicate SOURCE registry, ICI acquisition pipeline, Knowledge Intelligence retrieval engine, CODE lifecycle or canonical graph.
- Existing APIs/schemas/IDs inspected before any implementation.
- All source links resolve and each candidate has a review state.
- License review is recorded independently from technical suitability.

## Phase 1 — Local ingestion MVP

Deliverables: project/source/job API, Docling and MarkItDown adapters, safe upload, local worker, extraction diagnostics and Knowledge Package.

Acceptance:
- Golden fixtures for PDF, DOCX, PPTX, XLSX, HTML, Markdown and Persian/English text.
- Original bytes and digest remain unchanged.
- Every output section/chunk traces to source ID, source revision/digest and locator.
- Invalid, oversized and malicious archives are rejected safely.
- Retry is idempotent; worker restart preserves job state.
- Export manifest and artifact hashes validate.

## Phase 2 — Enrichment and validation

Deliverables: summaries at document/section/chunk levels; claim/entity/relation/topic candidates; schema validation; citation coverage and quality report.

Acceptance:
- 100% of claim candidates include source references or are explicitly marked UNSOURCED.
- 100% of citations resolve to a known source revision and locator.
- Numbers, units, dates, negation and named entities are included in regression fixtures.
- Confidence remains null when calibration evidence is absent.
- Unsupported statements are not promoted to SUPPORTED.

## Phase 3 — Web control surface

Deliverables: RTL-aware responsive dashboard, source/project manager, job monitor, diagnostics viewer, candidate review and export interface.

Acceptance:
- UI never accesses database directly.
- Keyboard, mobile viewport, Persian/RTL and accessibility checks pass.
- Job status and artifact links match API records.
- User consent is captured before remote processing.

## Phase 4 — Knowledge Intelligence integration

Deliverables: adapters to existing lexical/vector/graph projections and evidence retrieval contracts.

Acceptance:
- CIE does not create a parallel graph, taxonomy, RAG or MCP runtime.
- Indexes rebuild from pinned source and pipeline manifests.
- Access control is enforced before evidence enters model context.
- Retrieval quality is compared against a frozen baseline.

## Phase 5 — Media, code and large-corpus expansion

Deliverables: FFmpeg/ASR, Tree-sitter, specialized PDF parser, incremental and batch workers; distributed execution only if required.

Acceptance:
- Per-format quality and resource benchmarks.
- Memory, CPU, disk, time and concurrency quotas enforced.
- Large media and model assets remain outside ordinary Git.
- Android/Termux compatibility is tested before mobile-runtime claims.

## Proposed quality targets (NOT YET TESTED)

| Metric | Initial target | Evidence required |
|---|---:|---|
| Schema validity | 100% | Automated validator |
| Source traceability | 100% | Referential integrity test |
| Citation locator resolution | 100% | Fixture replay |
| Heading/structure preservation | ≥95% | Gold documents |
| Standard digital PDF text coverage | ≥98% | Gold extraction corpus |
| Entity precision | ≥90% | Annotated dataset |
| Relation precision | ≥85% | Annotated dataset |
| Worker recovery | 100% defined crash scenarios | Fault-injection tests |

Targets are acceptance goals, not measured performance. Report denominators, dataset revisions and failure cases. Do not report PASS from documentation review alone.
