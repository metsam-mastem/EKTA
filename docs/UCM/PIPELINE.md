# UCM Ingestion and Canonicalization Pipeline

**Document ID:** EKTA-UCM-PIPE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Pipeline

`Acquire → Preserve → Detect → Parse → Extract → Segment → Normalize → Resolve → Build → Validate → Link → Persist → Index → Report`

## 2. Stage contracts

1. **Acquire:** receive path, bytes, API payload or capture event; record consent and source context.
2. **Preserve:** copy source into controlled raw storage; compute SHA-256; record MIME/size; do not mutate.
3. **Detect:** identify file format, encoding, language and modality.
4. **Parse:** extract structure and content using safe, sandboxed parsers.
5. **Extract:** produce text, tables, OCR, ASR, frames, entities, claims and timestamps as derivatives with tool provenance.
6. **Segment:** create source-anchored chunks (page, line, byte range, timecode, image region).
7. **Normalize:** normalize whitespace, Unicode, date representation, units, labels and language tags while preserving original values.
8. **Resolve:** propose entity/alias matches and duplicate candidates; do not auto-merge uncertain matches.
9. **Build:** create canonical records with stable IDs and source references.
10. **Validate:** schema, references, provenance, integrity, temporal and policy checks.
11. **Link:** add typed relations to existing EKTA graph/taxonomy through adapters.
12. **Persist:** commit canonical records and version ledger transactionally.
13. **Index:** update FTS and optional vector/graph indexes; indexes are rebuildable.
14. **Report:** emit per-source status, warnings, failures, IDs, digests and validation report.

## 3. Idempotency

Repeated ingestion of the same source MUST be safe. Binary digest identifies identical bytes, while source identity and acquisition event remain separately recorded. Semantic deduplication creates candidates only.

## 4. Failure and quarantine

Parsing or validation failure MUST preserve the raw source and create a quarantine record with error class, parser/version and retryability. Partial extraction is allowed when explicitly marked incomplete.

## 5. Human review

Review is required for uncertain entity merges, contradictory claims, sensitive content, rights uncertainty, low-confidence OCR/ASR where it affects downstream decisions, and high-impact cognitive synthesis.

## 6. Modality adapters

- Text: Markdown, TXT, JSON, YAML, CSV.
- Documents: PDF, DOCX, ODT and HTML through isolated parsers.
- Images: metadata, OCR, region annotations and vision extraction.
- Audio: waveform metadata, ASR, diarization and time-aligned segments.
- Video: metadata, keyframes, shot/scene segments, audio track and timecodes.
- Spatial/3D: coordinate frames, units, geometry formats and provenance.
- Sensors: timestamped observations, calibration and unit metadata.
- Conversation: message, speaker, thread, tool result and attachment references.

Adapter availability is not implied by this specification; each requires implementation and conformance tests.

## 7. Reversible-by-reference

Canonicalization MUST retain source IDs and precise anchors. A canonical summary cannot reconstruct the original source by itself; the source archive and extraction map make review and reprocessing possible.
