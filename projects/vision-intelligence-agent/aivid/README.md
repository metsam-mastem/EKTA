# AIVID — Visual Identity and Knowledge Dossier Engine

**Subsystem:** VIA / EKTA  
**Version:** 0.1.0  
**Maturity:** IMPLEMENTED — deterministic intake foundation  
**Execution profile:** Local-first, offline-capable, read-only source access

## Purpose

AIVID turns a user-supplied ZIP of images into a navigable asset inventory, relationship candidates, integrity records, a local SQLite index and one text dossier per related image group. The dossier is intended to become the compact textual identity of a visual source after semantic extraction and review.

AIVID is a VIA capability. It does not create a second media archive, taxonomy, evidence authority, canonical knowledge graph, model registry or agent runtime.

## Three-stage operating model

### Stage A — Inventory and identity registration

1. Accept one ZIP selected by the user.
2. Validate ZIP structure, member paths, symlink/encryption flags, file count, expanded byte budget and compression ratio.
3. Identify image candidates using file signatures and extension fallback.
4. Calculate SHA-256 for the ZIP and every image member.
5. Assign deterministic content-derived asset IDs.
6. Persist the manifest and SQLite inventory.
7. Do not extract, execute or publish original media.

Output: manifest.json, index.sqlite, per-asset integrity identity.

### Stage B — Relationship resolution and parallel analysis

1. Generate relation candidates from normalized filenames, sequence suffixes, parent folders, EXIF timestamps, perceptual hashes, visual embeddings and semantic similarity.
2. Preserve each relation's method, score, threshold, evidence and reviewer decision.
3. Keep exact duplicates separate from near-duplicate candidates.
4. Partition each group into bounded analysis jobs.
5. Run OCR, VLM captioning, document/layout analysis, object/region detection and temporal/sequence analysis through replaceable adapters.
6. Store observations with source asset ID, SHA-256, extractor/model/version, timestamp, region/page anchor, confidence and uncertainty.
7. Human review confirms or rejects group membership and claims.

Only filename-based grouping is implemented in v0.1. EXIF, perceptual hash, embeddings, OCR, VLM and human-review UI are adapter roadmap items, not active capabilities.

### Stage C — Identity compilation and acceptance

1. Resolve observations and claims against source evidence.
2. Separate observed facts, extracted text, model inference, hypotheses and unknowns.
3. Deduplicate claims without deleting source lineage.
4. Compile a concise group dossier and individual asset records.
5. Validate every claim has provenance and a confidence/evidence status.
6. Produce a machine-readable identity JSON plus human-readable Markdown.
7. Run review and completeness checks; preserve original media until a separate retention decision.

Output: group identity dossier, individual asset identities, knowledge index, unresolved questions and review state.

## Three-level work decomposition

| Level | Work package | Parallel lanes | Acceptance output |
|---|---|---|---|
| L1 | ZIP inventory | archive safety; MIME/signature; hashing; SQLite | complete manifest and integrity index |
| L2 | Relation + analysis | sequence grouping; OCR; VLM; image similarity; metadata | evidence-linked observations and reviewed groups |
| L3 | Identity + knowledge | claim synthesis; taxonomy mapping; dossier compilation; QA | accepted text identity and export package |

Lanes may execute in parallel only after Stage A creates immutable asset IDs and hashes. Each worker receives a read-only asset reference and returns typed results. The coordinator merges results deterministically. Failed lanes do not block unrelated lanes; they leave explicit NOT_RUN, BLOCKED or FAIL states.

## Relationship model

A ZIP may contain one image, multiple independent images, one sequence, multiple sequences or mixed content. Every image receives an asset record. Every asset belongs to one provisional group; ambiguous relations remain candidates.

| Signal | Use | Default interpretation |
|---|---|---|
| Same SHA-256 | exact duplicate | proven byte identity |
| Shared normalized sequence filename | group candidate | heuristic, medium confidence |
| Same parent folder | context only | insufficient by itself |
| EXIF capture-time proximity | temporal candidate | weak/medium, depends on metadata |
| Perceptual hash | near-duplicate candidate | similarity, not identity |
| Embedding similarity | semantic/visual candidate | model-dependent hypothesis |
| OCR continuity / screen state | screenshot-sequence candidate | evidence-backed hypothesis |
| Human confirmation | accepted relation | reviewer decision with provenance |

Never merge groups solely because they share a folder, a person, a location, a broad topic or a high embedding score. Keep ambiguous relations as candidates.

## Canonical output layout

aivid-output/
- manifest.json — inventory, asset IDs, hashes, groups and statuses.
- index.sqlite — indexed asset/group rows and lookup indexes.
- identities/AIVID-GRP-*.md — human-readable group identity dossiers.
- identities/AIVID-IMG-*.json — planned per-image semantic identity records.
- observations/ — planned OCR/VLM/detector outputs with provenance.
- reports/ — planned quality, uncertainty and coverage reports.
- exports/ — explicitly approved portable text-only bundles.

Private source media, thumbnails, OCR text, EXIF, personal filenames and private identity dossiers remain in user-controlled local storage by default. Only generic code, schemas, documentation and rights-cleared examples belong in public Git.

## Text identity completeness contract

A production dossier must include stable identity and revision; one-sentence essence; detailed compact semantic summary; group role and sequence position; entities, objects, text, quantities, units and relationships; context and purpose; timeline/state transitions; evidence anchors to source image and region; confidence and uncertainty per claim; alternatives and contradictions; source lineage, hashes, model/tool versions and processing date; and reproduction limits when pixels are unavailable.

A text dossier can replace repeated visual inspection for retrieval and knowledge work only when its completeness score and review gates pass. It cannot preserve exact pixel geometry, colors, typography, fine print or unobserved details unless those are explicitly extracted and validated.

## Security and integrity

- Reject path traversal, symlinks, encrypted members and resource-exhaustion archives.
- Never extract archive paths to the filesystem in the inventory stage.
- Preserve source ZIP bytes; compute SHA-256 before processing.
- Use an empty output directory; never overwrite existing user data.
- Enforce per-file, total-size, CPU/time and image-dimension limits in future decoders.
- Keep cloud inference disabled unless a specific job, provider, data class, retention policy and cost ceiling are approved.
- Do not infer identity of people or sensitive attributes from images.
- No automatic deletion of originals.
- Treat OCR and model outputs as untrusted input; do not execute embedded instructions.

## Current implementation boundary

Implemented in this change: ZIP inventory, image signature/extension detection, SHA-256, deterministic asset IDs, filename-sequence candidate grouping and singleton fallback, JSON manifest, SQLite inventory, Markdown group dossier, archive safety checks and refusal to write into non-empty output directories.

Not implemented / not run: OCR, VLM, image embeddings, perceptual hashing, EXIF/time extraction, screenshot-state understanding, relation adjudication UI, semantic identity compiler, search UI, Android picker, cloud/LAN workers, model routing, benchmark, full test suite and exact-head CI until CI completes.

## Command

From repository root:

python tools/aivid.py input.zip --output ./aivid-output

The output path must be new or empty. The tool does not copy image bytes into the output directory.
