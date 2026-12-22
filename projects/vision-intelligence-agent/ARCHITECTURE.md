# VIA System Architecture

## 1. Architectural style

A modular pipeline with replaceable model/tool adapters, immutable source assets, explicit policy enforcement, evidence-linked outputs and asynchronous job execution. The initial implementation is local-first and read-only with respect to source media.

## 2. Logical components

| Component | Responsibility | Primary output |
|---|---|---|
| Media Intake Gateway | Explicit import, MIME validation, quotas, source metadata | Asset manifest |
| Provenance & Integrity | SHA-256, source URI/reference, capture metadata, transformation lineage | Integrity record |
| Media Normalizer | Safe decode, orientation, frame sampling, thumbnail and derivative generation | Normalized derivatives |
| Visual Inference Router | Select detector, VLM, OCR, segmenter, tracker or specialist model | Typed observations |
| Spatial & Temporal Analyzer | Coordinate frames, timestamps, tracks, scene/event relations | Spatial-temporal observations |
| Evidence Resolver | Attach frame/pixel region, model/version, confidence and source lineage | Evidence references |
| Dataset Builder | Annotation, curation, deduplication, split and version management | Dataset manifest |
| Learning Controller | Retrieval indexing, reviewed incremental examples, fine-tune/evaluation jobs | Model/dataset release candidate |
| Policy & Approval Gate | Consent, local/cloud routing, retention, export and sensitive-content rules | Allow/deny decision |
| Report Composer | Findings, alternatives, uncertainty, limitations and citations | Analysis report |
| EKTA Adapter | Map reviewed concepts/techniques/tools/findings to canonical EKTA IDs and relations | Knowledge contribution proposal |

## 3. Processing flow

`Acquire → Validate → Hash → Normalize → Analyze → Ground → Review → Curate → Evaluate → Publish`

1. Intake accepts a user-selected file, explicit share action or authorized connector payload.
2. Validation checks file type, size, decode safety, path traversal and quota.
3. Integrity service hashes original bytes and records provenance.
4. Normalizer creates bounded derivatives without modifying the original.
5. Router schedules model adapters according to task, hardware profile, privacy policy and cost.
6. Each observation carries model/version, timestamp, region/frame reference, confidence and evidence status.
7. Report composer separates observation, inference, hypothesis and verified fact.
8. Human review controls dataset inclusion, label correction and EKTA knowledge promotion.
9. Learning Controller evaluates candidate models against fixed validation/test sets before release.

## 4. Deployment topology

- **Mobile capture node:** explicit picker/share intake, preview, local queue and lightweight metadata; not assumed to be the heavy inference host.
- **Local workstation node:** primary CPU/GPU inference, annotation, indexing and training where hardware permits.
- **LAN worker node:** optional distributed processing with authenticated job envelopes and bounded file transfer.
- **Cloud adapter:** disabled by default; per-job opt-in, provider allowlist, data minimization, retention disclosure and cost ceiling.
- **EKTA knowledge plane:** canonical taxonomies, concepts, typed relations, evidence records and validation. It is not the private media store.

## 5. Model adapter classes

- Vision-language models: semantic description, question answering, cross-modal reasoning.
- Object detectors/classifiers: localized object classes and scores.
- Segmentation models: masks and regions.
- OCR/layout models: text, reading order, tables and document structure.
- Tracking models: identity within a clip/session only, with track continuity and uncertainty.
- Embedding models: similarity retrieval and clustering.
- Geometry/reconstruction tools: camera calibration, feature matching, point clouds and meshes.
- Specialist engineering models: component marking, PCB/diagram parsing and measurement assistance.

No single model is treated as an oracle. Model outputs are hypotheses until supported by independent evidence or review.

## 6. Core interfaces

- `MediaAsset`: immutable original plus provenance.
- `AnalysisJob`: task, policy, execution profile, budget and requested outputs.
- `Observation`: typed claim anchored to media region/frame and model provenance.
- `EvidenceReference`: source hash, frame/time, region and transformation lineage.
- `DatasetVersion`: immutable sample membership, labels, splits and lineage.
- `ModelRelease`: model artifact identity, training dataset, evaluation and approval.
- `AnalysisReport`: findings, confidence, limitations and evidence links.

Schemas are defined under `schemas/`. Implementation must preserve backward-compatible versioning.

## 7. Failure and degradation behavior

Unsupported codec, oversized file, malformed metadata, unavailable model, low confidence, network loss, quota exhaustion and policy denial must produce explicit typed states. No silent fallback from local to cloud is permitted. If evidence is insufficient, return UNKNOWN/NOT_DETERMINED rather than fabricated detail.

## 8. Non-goals for P0

No autonomous gallery crawling, face identification, person tracking across unrelated sources, covert surveillance, automatic exact private-address discovery, automatic public knowledge promotion, unrestricted self-training, or unreviewed physical actuation.
