# VIA — Vision Intelligence Agent

**Identity:** Multimodal Visual Analysis and Dataset Engineering subsystem within EKTA  
**Version:** 0.1.0-foundation  
**Maturity:** PROPOSED  
**Execution status:** Architecture and data-contract foundation only

## Purpose

VIA is a governed vision-intelligence subsystem for image, video, visual-document, scene, spatial and engineering analysis. It converts authorized visual media into traceable observations, hypotheses, annotations, datasets, evaluations and reusable engineering knowledge.

VIA is an EKTA project subsystem, not a separate repository, taxonomy, agent runtime, media archive or knowledge authority.

## Approved configuration

| Dimension | Configuration |
|---|---|
| Scope | Universal: images, video, documents, scenes, objects, spatial and engineering analysis |
| Compute | Hybrid: mobile/edge, local workstation, LAN and explicitly enabled cloud |
| Learning | Retrieval + incremental human-reviewed learning + controlled fine-tuning |
| Data policy | Hybrid: local-first; external transfer requires explicit per-source/provider policy |
| Canonical knowledge | EKTA Git records, taxonomy, typed graph, evidence and provenance |
| Private media | User-controlled storage; never committed to public EKTA |

## Capability domains

1. Visual perception: classification, detection, segmentation, pose/keypoints where appropriate.
2. Scene and event understanding: scene graphs, temporal events, interactions and change detection.
3. Video intelligence: frame sampling, tracking, temporal localization and event summaries.
4. Visual retrieval: exact/near-duplicate detection, embeddings, similarity search and source-linked retrieval.
5. Visual geolocation: evidence-ranked public-place/landmark hypotheses; no unsupported exact-location claims.
6. Engineering analysis: component/assembly recognition, board and connector inspection, diagram/schematic reading, dimensional reasoning and reverse-engineering hypotheses.
7. Document vision: OCR, layout, tables, charts, diagrams and visual-text alignment.
8. Spatial reconstruction: camera geometry, multi-view reconstruction and 3D export where input quality permits.
9. Dataset engineering: ingestion, deduplication, annotation, quality review, split management, versioning and export.
10. Learning operations: retrieval index refresh, reviewed incremental examples, fine-tuning, model evaluation and rollback.

## Existing EKTA boundaries and reuse

- Reuse EKTA taxonomy, stable identifiers, source/provenance model, typed relationships, schemas and quality gates.
- Reuse ICI for its existing authorized Instagram URL intake, local media archive, bounded video-frame extraction and MCP handoff. VIA owns downstream visual interpretation and dataset workflows, not a second social-media downloader.
- Reuse VES for visual workbench concepts and visual presentation; VIA owns visual inference and evidence-backed analysis, not a second general-purpose canvas.
- Reuse the now-integrated UEIL capability and deployment catalogs for compute-node discovery and deployment topology. VIA does not create a second compute/device registry or execution plane.
- Reuse Agent Ecosystem contracts and Plugin Orchestration. The Agent Ecosystem execution status is currently NOT ENABLED; VIA does not claim an active autonomous agent runtime.
- Do not depend on the proposed Engineering Fabric (PR #93) until its decision is approved.

## Data and privacy boundary

Original media remains immutable in user-controlled storage. EKTA stores source metadata, hashes, schemas, code, documentation and reviewed knowledge—not private gallery contents, private video, faces, credentials or sensitive location traces. Derived media and annotations remain in the configured local archive unless separately authorized for export.

The initial phone integration must use Android's system picker or explicit share/import action. No silent full-gallery crawl, background upload or permission escalation.

## Delivery phases

- P0 — Foundation: architecture, contracts, governance, overlap crosswalk and acceptance criteria.
- P1 — Local media intake: explicit image/video import, metadata extraction, hashing, duplicate detection and manifest.
- P2 — Analysis pipeline: VLM + detector + OCR + segmentation + tracking adapters; source-linked report.
- P3 — Dataset workbench: annotation, review, dataset versions, split validation and export.
- P4 — Retrieval and learning: visual embeddings, hybrid retrieval, reviewed incremental examples and fine-tuning evaluation.
- P5 — Geospatial and engineering analysis: public landmark matching, component/diagram analysis and calibrated uncertainty.
- P6 — Hybrid deployment: Android capture client, local worker, LAN workers and optional cloud adapter.

## Current evidence

Architecture and contracts are present. A separate Dropbox metadata-only intake adapter is implemented and tested as a scoped VIA source adapter; it does not constitute a general visual-processing runtime. General image/video inference, model execution, Android gallery integration, training, performance benchmarks, provider connectivity and end-to-end security qualification remain NOT RUN.

See [ARCHITECTURE.md](ARCHITECTURE.md), [DATA_MODEL.md](DATA_MODEL.md), [REQUIREMENTS.md](REQUIREMENTS.md), [SECURITY_AND_PRIVACY.md](SECURITY_AND_PRIVACY.md), [ROADMAP.md](ROADMAP.md), [STATUS.md](STATUS.md), and [schemas/](schemas/).


## Dropbox knowledge intake workstream

A scoped Dropbox metadata-intake adapter is implemented as an additive VIA source adapter. It does not create a second taxonomy, graph, provenance authority or media archive, and it does not download file bytes.

- [Operational handoff](docs/dropbox-intake/OPERATIONAL_HANDOFF.md) — architecture, evidence, blockers and next milestones.
- [Termux runbook (Persian)](docs/dropbox-intake/TERMUX_RUNBOOK_FA.md) — local OAuth and safe inventory commands.
- [Dropbox intake specification](ingestion/dropbox/DROPBOX_INTAKE_SPEC.md) — lifecycle, privacy, evidence and retention gates.
- Runtime: `runtime/ekta_runtime/dropbox_intake.py`.

**Current boundary:** metadata worker and fixture tests implemented; live account scan NOT RUN; binary acquisition, modality extraction, indexing and human-reviewed knowledge promotion NOT IMPLEMENTED / NOT RUN. Private inventories and media remain outside public Git.


## AIVID — Visual Identity and Knowledge Dossier

AIVID is the local-first ZIP image inventory and text identity capability under VIA. It adds deterministic asset IDs, SHA-256 integrity records, filename-sequence relation candidates, a SQLite index and Markdown group dossiers. OCR/VLM semantic analysis remains a separately gated adapter phase.

- [AIVID architecture and workflow](aivid/README.md)
- [Illustrative Persian identity dossier](aivid/SAMPLE_IDENTITY_FA.md)
- [Manifest schema](schemas/aivid-manifest.schema.json)
- Runtime: runtime/ekta_runtime/visual_identity.py
- CLI: python tools/aivid.py input.zip --output ./aivid-output
- Tests: tests/test_visual_identity.py

Current status: deterministic inventory and structural dossier generation implemented; semantic analysis, perceptual grouping and reviewer UI NOT RUN / NOT IMPLEMENTED.
