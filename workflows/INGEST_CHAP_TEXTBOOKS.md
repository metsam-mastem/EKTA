# chap.sch.ir — Catalogue Discovery and Knowledge-Ingestion Workflow

**Source:** EKTA-SRC-000010  
**Status:** PROPOSED  
**Canonical target:** EKTA research/source records, UKA-12 crosswalk, and source-linked education knowledge  
**Rights mode:** metadata and links only until item-level reuse rights are established

## 1. Objective
Build a reproducible catalogue of official school textbooks and educational resources, then transform selected, rights-cleared subject matter into original EKTA knowledge records. Preserve source identity, edition, curriculum context, and evidence provenance.

## 2. Discovery pipeline
1. Inspect the official advanced-search hierarchy and sitemap.
2. Enumerate catalogue routes by educational period, grade, track, subject group, and academic year.
3. Collect book detail pages and normalize:
   - portal record URL and page ID;
   - exact Persian title and any displayed alternate title;
   - book code;
   - educational period, grade, track, subject group and curriculum path;
   - academic year / edition;
   - publication or upload date;
   - PDF URL, filename and declared file size (URL metadata only unless rights permit retrieval);
   - associated teacher guide, accessibility version, and related resources.
4. Preserve raw metadata snapshot and retrieval timestamp separately from normalized catalogue records.
5. Deduplicate using a composite key: portal record ID + book code + academic year + track/grade. Never deduplicate on title alone.
6. Record missing pages, inaccessible files, malformed metadata, duplicate candidates, and pagination gaps in an explicit failure ledger.
7. Re-run discovery when a new academic-year edition appears; never overwrite a prior edition.

## 3. Catalogue schema (proposed; no existing EKTA schema changed)
Minimum fields:
- `record_key`, `portal_record_id`, `title_fa`, `book_code`
- `academic_year`, `publication_date`, `educational_period`, `grade`
- `track`, `subject_group`, `curriculum_path`
- `detail_url`, `pdf_url`, `pdf_filename`, `pdf_size`
- `resource_type` (textbook, teacher_guide, curriculum_guide, accessibility_edition, other)
- `retrieved_at`, `metadata_hash`, `rights_status`, `review_status`

## 4. Rights and acquisition gates
- Public accessibility and free download do not imply permission to mirror or republish.
- Default to `REFERENCE_ONLY` for PDF assets.
- Do not store PDF binaries, extracted full text, page images, or large excerpts in Git.
- Before any text extraction beyond bibliographic metadata, confirm written permission or an item-level license that explicitly permits the intended operation and publication.
- If permission is granted, store the permission evidence, scope, issuer, date, covered editions, permitted transformations, redistribution conditions, and expiry/revocation terms.
- Keep local/private working copies outside the public Git repository unless the permission expressly allows public distribution.
- Original EKTA summaries and learning objects must cite the exact source page/edition and must not substitute for the source work.

## 5. Knowledge transformation pipeline
For rights-cleared material or independently authored knowledge:
1. Classify the subject using UKA fields and existing operational domains; do not create duplicate taxonomy IDs.
2. Extract candidate learning objectives, concepts, definitions, methods, procedures, worked-example types, assessment forms, prerequisites, and safety requirements.
3. Separate curriculum statements from scientific facts, normative positions, historical interpretations, and pedagogical recommendations.
4. Search the canonical encyclopedia for existing concepts before proposing new IDs.
5. Create typed relations only where the source supports them; preserve grade/edition context.
6. Build cross-grade progression maps and interdisciplinary links as EKTA-authored analysis.
7. Validate scientific/technical claims against appropriate primary sources; a school textbook is evidence of curriculum content, not automatically the strongest evidence for current scientific truth.
8. Keep uncertainty, outdated material, contested claims, and curriculum-specific framing explicit.

## 6. Quality controls
- Validate required fields and URL syntax.
- Check stable record keys and duplicate composite keys.
- Verify every detail URL resolves to the same book code/title/edition.
- Verify PDF link metadata without assuming permission to retain the bytes.
- Detect academic-year drift and historical edition changes.
- Resolve taxonomy routes against existing UKA/domain registries.
- Keep discovery counts split into discovered, metadata-complete, failed, duplicate-candidate, rights-reviewed, and knowledge-reviewed.
- Run TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

## 7. Acceptance criteria
- Catalogue coverage is reported by year, educational period, grade, track and resource type.
- Every record has source URL, access date, and edition/year.
- No PDF/body mirror is present without rights evidence.
- All failures and unclassified routes are visible.
- Every published knowledge record has traceable evidence and an explicit review status.
- A catalogue run is not described as exhaustive until pagination, sitemap, category branches and year coverage have been reconciled.

## 8. Current execution status
- Portal map and advanced-search hierarchy inspected: RESEARCHED.
- Recent-book list sampled: RESEARCHED.
- Representative book detail inspected: RESEARCHED.
- Complete catalogue crawl: NOT_RUN.
- Metadata export and schema validator: NOT_RUN.
- Full-text acquisition: BLOCKED pending rights authorization.


## 9. Live audit checkpoint (2026-12-23)

- Representative detail record fetched: PASS (record 8159).
- PDF metadata model confirmed: PASS (segmented parts plus complete-book alternative; displayed sizes).
- Site-map discovery: PARTIAL; bounded PDF-path sample returned, sitemap-only request empty.
- Full crawl and exhaustive pagination reconciliation: NOT RUN to completion.
- Exact unique-PDF byte accounting: NOT RUN.
- See [live audit report](../docs/CHAP_SCH_IR_AUDIT_2026-12-23.md) for the evidence ledger and byte-accounting protocol.

## 10. CIE execution binding and machine-readable catalogue

This source is processed through the existing **EKTA Content Intelligence Engine (CIE)**. This workflow does not create a second parser runtime, source registry, taxonomy, graph, RAG index, or acquisition system.

- Catalogue contract: [chap-catalog-record.schema.json](../schemas/chap-catalog-record.schema.json).
- Metadata fixture: [records.jsonl](../sources/educational/chap_sch_ir/catalog/records.jsonl).
- CIE source profile: [chap-sch-ir-profile.json](../projects/content-intelligence-engine/sources/chap-sch-ir-profile.json).
- CIE parser baseline: Docling primary; Marker fallback; OCR route only for scanned files and only after the rights gate.
- Preferred derived exports: Markdown for readable structure, JSON for document structure and provenance, JSONL for independently addressable sections/chunks.
- Keep the original PDF outside Git. Store only small metadata/manifests in Git; route large permitted artifacts through the existing SOURCE artifact-storage authority.
- Every resource retains its own rights status. REVIEW_REQUIRED is not permission to download, OCR, index, summarize, embed, or redistribute.
- Null exact_size_bytes, download_url, or sha256 values mean unknown/not captured; they must never be treated as zero or fabricated.
- A complete-book PDF and its segmented parts are alternative representations. Catalogue links and physical binary objects must be counted separately.

The JSONL fixture is deliberately one record and is not a full export. Its observed sizes are display strings, not byte-accurate measurements. No full-domain discovery or extraction job is started by adding this configuration.
