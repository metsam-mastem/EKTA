# VIA Requirements and Acceptance Criteria

## Functional requirements

- VIA-FR-001: Import only explicitly selected or otherwise authorized media.
- VIA-FR-002: Preserve original bytes and calculate SHA-256 before transformation.
- VIA-FR-003: Extract available EXIF/container metadata without treating it as verified truth.
- VIA-FR-004: Normalize images and sample video frames under configurable limits.
- VIA-FR-005: Run pluggable VLM, detection, segmentation, OCR, tracking and embedding tasks.
- VIA-FR-006: Anchor every material finding to an asset hash and, where applicable, frame timestamp and image region.
- VIA-FR-007: Separate direct observation, model inference, hypothesis and externally verified fact.
- VIA-FR-008: Search authorized local media using text, metadata and visual embeddings.
- VIA-FR-009: Create labeled datasets with taxonomy, annotation provenance, version, split and quality status.
- VIA-FR-010: Prevent near-duplicate leakage across train/validation/test splits.
- VIA-FR-011: Support reviewed incremental examples and controlled fine-tuning as separate learning modes.
- VIA-FR-012: Evaluate candidate models against frozen test sets and compare to a declared baseline.
- VIA-FR-013: Support local-only, LAN and explicitly authorized cloud execution profiles.
- VIA-FR-014: Produce exportable reports and dataset manifests without exporting private originals by default.
- VIA-FR-015: Propose EKTA knowledge contributions using existing stable IDs and typed relations.

## Non-functional requirements

- VIA-NFR-001: Local-first data handling; cloud disabled by default.
- VIA-NFR-002: Deterministic asset identity and reproducible transformation lineage.
- VIA-NFR-003: Bounded resource use: file-size, duration, frame-rate, resolution, concurrency, storage and compute budgets.
- VIA-NFR-004: Replaceable model adapters; no mandatory single-vendor dependency.
- VIA-NFR-005: Explainable outputs with evidence, model/version, confidence calibration and limitations.
- VIA-NFR-006: Safe handling of untrusted media and parser/model inputs.
- VIA-NFR-007: Accessibility and Persian/RTL-ready operator UI; canonical IDs and machine keys remain language-neutral.
- VIA-NFR-008: Offline operation for supported local models and indexes.
- VIA-NFR-009: Explicit approval for external transfer, retention changes, training use and publication.
- VIA-NFR-010: No performance or accuracy claim without reproducible benchmark evidence.

## Acceptance criteria

| ID | Acceptance condition | Evidence |
|---|---|---|
| VIA-AC-001 | Explicit import only; no background gallery crawl | Android integration test + permission review |
| VIA-AC-002 | Original file hash stable after analysis | Hash integrity test |
| VIA-AC-003 | Every finding references valid asset and source region/frame | Schema and referential-integrity tests |
| VIA-AC-004 | Cloud route denied unless policy explicitly authorizes it | Policy unit/integration tests |
| VIA-AC-005 | Dataset split has no source/near-duplicate leakage | Split validator report |
| VIA-AC-006 | Model candidate cannot be released without baseline evaluation | Release-gate test |
| VIA-AC-007 | Low-evidence geolocation returns ranked hypotheses or UNKNOWN | Geolocation benchmark and calibration |
| VIA-AC-008 | Knowledge promotion requires review and provenance | EKTA contribution contract test |
| VIA-AC-009 | Unsupported files and quota violations fail closed | Negative tests |
| VIA-AC-010 | Clean local setup and reproducible analysis run documented | Clean-environment run evidence |

## Status rule

All acceptance criteria are currently NOT RUN. P0 documents and schemas do not establish an operational vision agent.
