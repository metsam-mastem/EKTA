# chap.sch.ir — EKTA Source Integration

**Source record:** [EKTA-SRC-000010](../research/sources/EKTA-SRC-000010-chap-sch-ir.md)  
**Intake workflow:** [INGEST_CHAP_TEXTBOOKS](../workflows/INGEST_CHAP_TEXTBOOKS.md)  
**Taxonomy crosswalk:** [chap-taxonomy-map.yml](../references/sources/chap-taxonomy-map.yml)  
**Content access architecture:** [EDUCATIONAL_CONTENT_ACCESS_ARCHITECTURE](EDUCATIONAL_CONTENT_ACCESS_ARCHITECTURE.md)

## Integration scope
The official Iranian textbook portal is registered as an educational source for the Universal Knowledge Atlas. The integration separates:
1. **Catalogue metadata:** bibliographic and curriculum metadata with source links.
2. **Edition history:** year-specific records retained independently for longitudinal analysis.
3. **Knowledge maps:** EKTA-authored or rights-cleared concept, method, skill and progression maps with source-level provenance.
4. **Learning objects:** original or authorized exercises, skill matrices, practical procedures and assessment maps, subject to independent review and rights controls.
5. **Source access:** official deep links and, where permitted, local/private document access and search.

## Architecture
```text
chap.sch.ir
   |
   +--> Sitemap / category / advanced-search discovery
   |
   +--> Book detail metadata ----> Catalogue records
   |                                  |
   |                                  +--> Edition and curriculum graph
   |
   +--> Official PDF link ----------> User opens publisher copy
   |
   +--> User-authorized document ---> Rights gate
                                      |
                                      +--> Permitted local OCR / indexing
                                      +--> Page-linked search / retrieval
                                      +--> Rights-cleared knowledge records
```

## Access without a public PDF mirror
Every catalogue record should provide the official book detail URL and official PDF URL when available. This preserves access to the publisher's authoritative file without copying it into EKTA's public Git repository.

Where a user has a lawful basis and permission to process a document, an optional local-first pipeline can retain the original on the user's device and build a local text/page/vector index. This can support offline reading and retrieval without publishing the PDF. Local-only processing is not automatically a copyright exception; OCR, embeddings, excerpt display, summaries and adaptations must each pass the applicable rights review.

EKTA's knowledge graph can additionally provide independently authored or rights-cleared explanations and skill maps. These must be clearly distinguished from the textbook's original content and cite the exact source/edition.

## Initial discoveries
The portal is not limited to general academic textbooks. Its visible hierarchy includes theoretical education, technical/vocational pathways, work-knowledge occupations, agriculture and food, health and services, arts, and teacher resources. This makes it a potential bridge between formal curriculum, practical competencies, engineering techniques, and vocational skill progression.

A representative 1405–1406 book page exposed the following fields: title, upload date, book code, educational period, field/track, grade, academic year, and a downloadable PDF with filename and file size. The recent-books view includes teacher guides and vocational titles as well as general textbooks.

## Rights boundary
The official FAQ describes public access and downloads as free and available without login. The portal's publication notice separately reserves rights to the issuing authority; some inspected textbook colophons explicitly restrict reproduction, adaptation, translation, summarization and other reuse without permission. Free access is therefore not a blanket license for redistribution or derivative processing.

Default policy: metadata and canonical links only; no PDF binaries, page images, full-text mirrors, OCR corpus, embeddings or substantial excerpts in public EKTA until item-level authorization or a verified applicable license is recorded.

## Current maturity
- Source registration and initial portal analysis: RESEARCHED.
- Crosswalk: PROPOSED.
- Complete catalogue snapshot: NOT_RUN.
- Full-text ingestion and local indexing: BLOCKED pending item-level rights review.
- Canonical concept/skill extraction: NOT_RUN.
- No taxonomy registry or runtime behavior changed.


## Live audit update — 2026-12-23

A new live inspection is recorded in [CHAP_SCH_IR_AUDIT_2026-12-23.md](CHAP_SCH_IR_AUDIT_2026-12-23.md). One representative record (Sociology 1, portal record 8159) was fetched successfully and exposed six segmented PDFs plus a complete-book alternative. Displayed part sizes sum to approximately 11.98 MB; the complete alternative is approximately 11 MB. These are one record's alternatives, not a site-wide total.

The current site-map result is a bounded discovery sample; the sitemap-only query returned no URLs, and the full crawl did not complete. Consequently, full catalogue coverage, unique PDF count, and total PDF bytes remain NOT RUN. Do not substitute an estimate for the byte total.
