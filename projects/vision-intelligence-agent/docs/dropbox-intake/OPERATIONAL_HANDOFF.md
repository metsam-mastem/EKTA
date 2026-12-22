# Dropbox → EKTA/VIA Intake — Operational Handoff

**Document ID:** VIA-DROPBOX-HANDOFF-0001  
**Revision:** 0.1.0  
**Snapshot date:** 2026-12-15  
**Repository:** `metsam-mastem/EKTA`  
**Work branch:** `feat/via-dropbox-metadata-intake-current-main`  
**Current pull request:** [#280 — carry Dropbox metadata intake onto current main](https://github.com/metsam-mastem/EKTA/pull/280)  
**Superseded source PR:** [#241 — original Draft branch](https://github.com/metsam-mastem/EKTA/pull/241), retained open/Draft until #280 is merged  
**CI state:** Check the latest head SHA and required checks on PR #280 before merge. The historical #241 run is not evidence for the current branch.  
**Review state:** Technical self-review performed; independent human review is not recorded. Do not fabricate a formal self-approval.  
**Merge state:** #280 OPEN / NOT MERGED; #241 OPEN / DRAFT / SUPERSEDED PENDING #280

> This handoff is the authoritative continuation brief for a new model or engineer. Re-check the live PR head and CI before acting; the values above are a dated snapshot, not a live assertion.

## 1. Objective and boundary

Build a private, resumable, local-first Dropbox intake pipeline that contributes validated knowledge to the existing EKTA Vision Intelligence Agent (VIA). Do not create a parallel taxonomy, graph, provenance system, media archive or agent runtime.

The pipeline must:
1. inventory authorized Dropbox objects;
2. acquire permitted file bytes locally without modifying source objects;
3. verify source revision and content integrity;
4. run modality-appropriate extraction locally by default;
5. create evidence-linked candidate observations and relationships;
6. route candidates through human review and existing EKTA/VIA registries;
7. retain originals unless a separate, evidence-based retention decision is approved.

**Non-goals:** silent gallery crawling, public upload of private media, cloud inference by default, model training without explicit approval, automatic taxonomy creation, automatic graph assertions from similarity alone, and automatic source deletion.

## 2. Current implementation and verified evidence

### Implemented in PR #280 (ported additively from #241)
- `runtime/ekta_runtime/dropbox_intake.py`: standard-library Python metadata-only Dropbox API adapter.
- Recursive `files/list_folder` and cursor continuation.
- Stable asset ID derived from provider + Dropbox file ID.
- Metadata normalization, coarse extension classification, source revision/timestamps.
- Private SQLite inventory with resumable cursor state.
- Optional atomic JSONL export.
- Owner-only output permissions (directory 0700, database/export 0600 where supported).
- Tests for normalization, pagination/resume, export and private file permissions.
- The historical #241 CI passed on an earlier branch revision; it is not current-head evidence. PR #280 includes the schema test in the current validation workflow and adds tests for symlink rejection and private-file permissions. Exact-head CI is the merge gate.

### Not implemented / not run
- Live Dropbox scan from the user's account.
- Binary acquisition and content SHA-256 verification.
- Revision-pinned downloads and before/after source revision checks.
- OCR, VLM, image detection, video keyframes, ASR, document parsing or engineering-file extraction.
- Semantic classification, reviewed graph promotion, FTS/vector indexing.
- Backup/restore drill and retention/deletion eligibility.
- Android/Termux live execution and device performance verification.

The worker is **metadata-only**. Its `content_sha256` is null and `integrity_status` is `NOT_RUN`; do not describe inventory as downloaded or content-verified.

## 3. Historical connector observation and privacy boundary

A prior authorized connector session inspected Dropbox metadata and a boardview document. Its exact counts, filenames, folder names, paths, timestamps and per-object metadata are private account data and are intentionally not reproduced in this public repository. Preserve any full inventory only in the user's private local store, with access controls and source timestamps.

The prior boardview inspection was structural parsing only. It must not be represented as electrical verification, and no private source document is included in this repository.

Connector capability limits observed in that historical session: metadata/listing, previews and limited text fetch were available; reliable bulk binary acquisition, OCR, video-frame extraction, ASR and general semantic processing were not established. Treat that as a dated observation, not a current provider guarantee. Temporary signed URLs are not durable source identifiers.

## 4. Architecture and data boundaries

| Plane | Responsibility | Storage / authority |
|---|---|---|
| Source plane | Original Dropbox files and revisions | Dropbox remains source of truth |
| Acquisition plane | Bounded local copy, hash, revision check, quarantine | Private local filesystem |
| Manifest plane | Metadata, status, hashes, provenance, lineage | Private SQLite + JSONL |
| Extraction plane | OCR, ASR, frames, parsers, VLM/detector adapters | Local workers by default |
| Evidence plane | Region/page/frame/time anchors, extractor/version, confidence | VIA evidence records |
| Knowledge plane | Reviewed concepts and typed relations | Existing EKTA taxonomy/graph |
| Governance plane | Consent, rights, privacy, retention, review, export | Explicit policy gates |

Private filenames, EXIF, media, transcripts, OCR, per-file inventory and sensitive derivatives must remain local/private. Public EKTA may contain generic schemas, reusable procedures and rights-cleared, reviewed knowledge only.

### Required processing state machine

`DISCOVERED → METADATA_CAPTURED → POLICY_CHECKED → ACQUISITION_QUEUED → ACQUIRED → HASH_VERIFIED → EXTRACTED → ANALYZED → CLASSIFIED → RELATIONS_CANDIDATE → VALIDATION_PENDING → REVIEWED → INDEXED → RETENTION_REVIEW`

Terminal/exception states: `RETAIN`, `DELETE_ELIGIBLE`, `BLOCKED`, `UNSUPPORTED`, `ACCESS_DENIED`, `QUOTA_BLOCKED`, `EXTRACTION_FAILED`, `INTEGRITY_FAILED`, `AMBIGUOUS`, `REVIEW_REJECTED`, `NOT_RUN`.

Never skip a state merely because a downstream artifact exists.

### Manifest minimum

`asset_id`, `source_ref`, `provider_revision`, `content_hash`, `mime_type`, `size_bytes`, `modified_at`, `captured_at`, `source_type`, `content_type`, `domain`, `subject`, `language`, `ocr_ref`, `transcript_ref`, `summary_ref`, `entities`, `relations`, `provenance`, `confidence`, `extraction_status`, `quality_status`, `rights_status`, `retention_status`, `delete_eligibility`.

All derived claims must link to source revision/hash and, where applicable, page/line, frame/time or pixel-region anchors. Similarity and co-occurrence are retrieval signals, not semantic facts.

## 5. Safe acquisition implementation requirements

Implement acquisition as a separate, tested milestone inside the existing VIA runtime; do not extend the metadata worker into an unbounded downloader.

Required controls:
- Dropbox `files/download` using stable file ID/path plus the exact source revision.
- Verify revision/metadata immediately before and after transfer; if it changes, quarantine and mark `INTEGRITY_FAILED` or retry under a bounded policy.
- Stream to a temporary file; never load the whole asset into memory.
- Calculate SHA-256 while streaming; fsync and atomically move into a content-addressed store only after validation.
- Enforce per-file, total-byte, concurrency and timeout quotas.
- Allowlist MIME/extension combinations; quarantine unsupported, suspicious or oversized files.
- Use private directories (0700), files (0600), no symlink traversal, no path-derived destination paths, and safe generated names.
- Persist acquisition state transactionally; interrupted transfers must be resumable or safely restartable.
- Never log bearer tokens, OAuth refresh tokens, signed URLs or sensitive headers.
- Mock network/API behavior in tests; include timeout, HTTP error, truncated body, changed revision, duplicate content, quota, path traversal and interrupted write cases.
- Preserve original source objects. Acquisition uses copy semantics only.

## 6. Modality processing plan

| Modality | Local extraction | Evidence anchor |
|---|---|---|
| Image | Decode, safe EXIF minimization, OCR, captions, object/region candidates, perceptual hash, embeddings | Pixel region + source hash |
| Video | ffprobe metadata, bounded keyframes, scene segmentation, audio extraction, ASR | Frame/time interval |
| Audio | Metadata, ASR, language, segmentation, sound-event candidates | Time interval |
| PDF/document | Text/OCR, layout, tables, page structure | Page + line/region |
| Code | AST, dependency/license/security analysis | File + symbol/line |
| Engineering | Domain parser (e.g. boardview/EDA), component/net/pin extraction | File + object/net/pin |
| Dataset | Schema/grain, missingness, duplicates, quality profile | Dataset version + row/column |

Use pluggable adapters. Keep expensive model inference optional and local-first; cloud execution requires per-job opt-in, provider allowlist, cost ceiling and data-transfer disclosure.

## 7. Retention and deletion gates

Default is `RETAIN`. Summarization or successful extraction does not make an original deletable.

A file may become `DELETE_ELIGIBLE` only after all conditions are recorded:
1. stable source identity and exact Dropbox revision;
2. successful acquisition and content hash verification;
3. all required extraction completed and quality-reviewed;
4. derivative outputs are independently readable and provenance-linked;
5. backup exists and a restore test passed;
6. file is not unique, under legal/retention hold, or needed as a source;
7. exact deletion batch and impact are reviewed and explicitly approved.

Dropbox deletion is not secure erasure and may be recoverable through Deleted files. Never empty Deleted files automatically. No deletion, move or overwrite has been performed in this workstream.

## 8. Alternative and parallel tooling

Recommended hybrid:
- **Dropbox ChatGPT connector:** metadata, preview and supported text fetch; use as a discovery/inspection aid, not bulk acquisition.
- **rclone Dropbox backend:** preferred local bulk-copy option on Termux/workstation. OAuth setup is interactive and account-authorized; tokens remain local. Use `rclone copy`, not `sync`, `move`, `purge` or deletion commands.
- **VIA runtime:** authoritative local manifest, provenance, extraction states and review.
- **Syncthing:** optional peer-to-peer replication between user-controlled devices; not a Dropbox API replacement.
- **Termux:Boot:** optional startup helper; Android battery/background restrictions mean it does not guarantee a persistent worker.

References:
- Dropbox OAuth: https://developers.dropbox.com/oauth-guide
- Dropbox API docs: https://www.dropbox.com/developers/documentation/http/documentation
- rclone Dropbox backend: https://rclone.org/dropbox/
- Termux:Boot: https://github.com/termux/termux-boot

## 9. Current exact blockers and required inputs

| Blocker | What is needed | Safe resolution |
|---|---|---|
| No live Dropbox API authorization | User authorizes a Dropbox app locally with metadata-read scope (and content-read only when acquisition milestone is approved) | OAuth in local browser/Termux; never send token to chat |
| No local execution result | Run the worker on the user's Termux/device or workstation | Record exact command, stdout summary, exit code and runtime |
| No binary acquisition implementation | TDD implementation in VIA runtime | Separate scoped PR; tests before code |
| No independent human review | A reviewer other than the PR author must inspect PR #280 and its privacy boundary | Record review if available; do not fabricate self-approval |

| No backup/restore proof | Independent backup and restore test | Record evidence before any retention/deletion decision |

## 10. Next actions in strict order

1. Re-fetch PR #280 head, mergeability, review state and exact-head CI; merge only when all required checks pass. Keep #241 open until the port is safely merged.
2. Run the local metadata inventory using the Termux guide.
3. Save the private manifest locally; do not commit it to Git.
4. Review the inventory and decide whether the first acquisition batch is a small, user-selected folder (name kept private) or another bounded folder.
5. Implement revision-pinned, streaming acquisition with TDD and quota controls.
6. Verify hashes and record a reproducible acquisition report.
7. Add modality-specific extractors in separate testable increments.
8. Map reviewed outputs to existing VIA/EKTA IDs and relations.
9. Run backup/restore validation.
10. Record independent review if repository policy requires it; the user has authorized completion, but do not fabricate an approval. Merge only after all required checks pass.

## 11. Handoff protocol for another model

The next model must:
- read this file first, then inspect PR #280 and the current branch; #241 is the preserved historical source branch;
- inspect `runtime/ekta_runtime/dropbox_intake.py` and its tests;
- verify exact current SHA and CI before claiming PASS;
- use the existing VIA/EKTA taxonomy, graph and provenance contracts;
- distinguish connector observations, local execution, code implementation and verification;
- never request credentials in chat or commit private data;
- never claim 100% while any blocker above is open;
- report progress with PASS / FAIL / NOT RUN / BLOCKED and exact evidence;
- follow TEIR: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE.

**Completion definition:** The project is operationally complete only when an authorized live scan, bounded acquisition, hash verification, modality extraction, evidence-linked review, EKTA mapping, backup/restore and documented recovery have all passed their acceptance criteria. PR merge alone is not operational completion.
