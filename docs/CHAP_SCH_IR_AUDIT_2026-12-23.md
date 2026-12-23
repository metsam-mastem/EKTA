# chap.sch.ir — Web and PDF Inventory Audit

**Audit date:** 2026-12-23  
**Source:** [EKTA-SRC-000010](../../research/sources/EKTA-SRC-000010-chap-sch-ir.md)  
**Status:** PARTIAL — live page inspection and URL discovery performed; exhaustive crawl and aggregate byte count NOT RUN.  
**Scope:** Public portal pages, category routes, book records, PDF links, displayed file-size metadata, and knowledge-ingestion readiness.

## 1. Executive result

The portal is an official, multi-edition educational catalogue, not a single-year PDF directory. It includes elementary, lower-secondary, upper-secondary theoretical, technical/vocational, work-knowledge, special-education, teacher-guide, curriculum-guidance, and historical-edition material.

**Total number of unique PDF files and total bytes: NOT DETERMINED.** The site map service returned a discovery sample rather than a complete sitemap: the sitemap-only request returned no URLs, while a targeted PDF-path map returned a bounded set of 50 results. These results cannot establish full catalogue coverage or total storage size.

A full crawl attempt did not complete within the available execution window. Therefore no exhaustive page count, PDF count, or aggregate size is asserted.

## 2. Live observations

- A representative record page, [Sociology 1, record 8159](http://chap.sch.ir/books/8159), was fetched successfully (HTTP 200).
- The record exposes title, upload date, book code, curriculum path, academic year, segmented PDF links, and a complete-book PDF link.
- The example lists six PDF parts with displayed sizes: 783.96 KB, 3.03 MB, 2.98 MB, 2.77 MB, 2.28 MB, and 2.13 MB. The sum of the displayed part sizes is approximately 13.97 MB.
- The same page lists a complete-book PDF at approximately 11 MB. The parts and complete file are alternative representations of the same book and MUST NOT be added together.
- The sampled PDF paths include historical editions and current 1405–1406 edition paths. The map sample also surfaced teacher guides and vocational titles.
- A sitemap-only discovery request returned an empty URL list. `/robots.txt` returned HTTP 404. This does not prove that no sitemap exists at another path or is linked through another mechanism.
- The homepage scrape was intermittently unavailable; individual book pages were accessible through the legacy HTTP host.

## 3. Catalogue dimensions discovered

1. Elementary education, grades 1–6.
2. Lower-secondary education, grades 7–9.
3. Upper-secondary theoretical fields: mathematics/physics, experimental sciences, humanities, Islamic studies, and arts.
4. Technical/vocational education, including electricity/computing, mechanics, architecture/construction, materials/processes, services/health, agriculture/food, and arts.
5. Work-knowledge (Kardanesh) tracks.
6. Special-education resources and accessibility-specific editions.
7. Teacher guides, curriculum guidance, assessment resources, and educational package standards.
8. Historical editions and year-specific revisions.

These are observed catalogue dimensions, not a verified count of all records.

## 4. Byte-accounting protocol required for an exact total

The final total must be calculated from the actual byte lengths of all unique downloadable PDF objects, not from rounded display strings.

1. Enumerate every category, search-result page, book record, teacher-guide branch, special-education branch, historical year, and linked PDF.
2. Normalize URLs (scheme/host, redirects, percent-encoding, query parameters) and preserve the original URL.
3. Resolve redirects and record the final URL.
4. Obtain exact object length from HTTP `Content-Length` on a successful HEAD request; where HEAD is unsupported, use a standards-compliant range request or stream the response while counting bytes.
5. Verify the response is a PDF using headers and file signature (`%PDF-`); exclude HTML error pages and broken links.
6. Deduplicate exact binary objects by SHA-256 when retrieval is permitted; where not permitted, use final URL + ETag/Last-Modified + size as a provisional identity and label it accordingly.
7. Report separately:
   - unique PDF objects;
   - distinct catalogue PDF links;
   - duplicate links/aliases;
   - segmented parts;
   - complete-book alternatives;
   - unavailable/invalid objects;
   - exact bytes, decimal GB, and binary GiB.
8. Do not sum segmented and complete editions of the same book as independent content when reporting logical curriculum coverage. For physical storage totals, count each distinct binary object once.

**No exact aggregate byte total is reported by this audit.**

## 5. EKTA knowledge transformation target

The target is not a public mirror of the textbook PDFs. Use the existing EKTA owners and avoid parallel taxonomies:

- Catalogue and source provenance: existing source registry and research records.
- Education/curriculum mapping: UKA-12 and the existing taxonomy crosswalk.
- Concepts and methods: canonical EKTA encyclopedia records, after duplicate checks.
- Skill and competency progression: source-linked, grade/edition-aware learning maps.
- Vocational procedures: link to engineering domains, tools, safety requirements, and verification methods.
- Learning pathways: prerequisite graph, outcomes, exercises, assessment evidence, and cross-grade progression.
- Search and retrieval: existing Knowledge Intelligence / RAG architecture; local-only indexing for eligible user-held files.

Each extracted knowledge item must distinguish (a) what the curriculum states, (b) independently verified scientific/technical knowledge, and (c) EKTA-authored explanation or synthesis.

## 6. Rights and access constraints

Free public access is not a redistribution license. The existing EKTA educational-content policy remains in force: retain bibliographic metadata and canonical source links; do not mirror PDFs, page images, full extracted text, OCR corpora, embeddings, or substantial excerpts in public Git without item-level authorization or a verified applicable license. Local processing is not automatically a copyright exception. Rights review is required for each intended operation.

## 7. Evidence ledger

| Check | Result | Evidence |
|---|---|---|
| Official portal identity | PASS | Existing source record and live portal |
| Representative book detail | PASS | HTTP 200 on record 8159 |
| PDF links and declared sizes | PASS (one record) | Six parts + one complete alternative |
| Current and historical path samples | PASS (sample only) | Map results include multiple academic-year paths |
| Sitemap-only enumeration | FAIL / empty result | No URLs returned |
| robots.txt | FAIL / 404 | Requested path returned Not Found |
| Full-domain crawl | NOT RUN to completion | Crawl attempt timed out |
| Exhaustive book-record inventory | NOT RUN | No reconciled page/branch counts |
| Unique PDF binary count | NOT RUN | No full URL set and byte verification |
| Aggregate PDF bytes | NOT RUN | Must not estimate from sample |
| Rights audit per item | NOT RUN | Requires item-level license/permission evidence |
| Full-text knowledge extraction | BLOCKED | Existing rights gate |

## 8. Next execution gates

- **G1 — Discovery completeness:** enumerate all category/search pagination and year branches; reconcile discovered URLs and failures.
- **G2 — Metadata normalization:** export all book records and PDF link metadata into a versioned machine-readable catalogue.
- **G3 — Byte audit:** calculate exact unique-object sizes and duplicate/alias accounting.
- **G4 — Rights classification:** attach item-level permitted-operation decisions.
- **G5 — Knowledge extraction:** process only rights-cleared content or independently authored knowledge with precise source provenance.
- **G6 — EKTA integration:** validate schemas, IDs, taxonomy links, concept deduplication, and retrieval behavior.

No gate beyond the checks explicitly marked PASS above is complete.

## 9. EKTA machine-readable intake baseline (2026-12-23)

The initial source-specific configuration is now recorded on the audit branch:

- JSON Schema: `schemas/chap-catalog-record.schema.json`.
- One-record JSONL fixture: `sources/educational/chap_sch_ir/catalog/records.jsonl`.
- CIE source profile: `projects/content-intelligence-engine/sources/chap-sch-ir-profile.json`.
- Workflow binding: `workflows/INGEST_CHAP_TEXTBOOKS.md`.

The fixture contains one representative portal record and seven resource entries (six segmented parts plus one complete-book alternative). Exact download URLs, exact byte counts, SHA-256 digests, and item-level permissions remain unknown; null values are intentionally retained. The profile routes future eligible processing through the existing CIE and SOURCE authorities. It does not start a crawl, download PDFs, run OCR, or publish extracted content.

**Validation evidence:** JSON Schema Draft 2020-12 meta-schema check: PASS; representative JSONL record validation with format checking: PASS (0 validation errors); GitHub read-back of all four new/updated artifacts: PASS. Full repository CI and CIE runtime tests: NOT RUN in this change session.
