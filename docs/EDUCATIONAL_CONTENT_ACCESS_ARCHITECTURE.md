# Educational Content Access Architecture

**Status:** PROPOSED  
**Applies to:** chap.sch.ir and other third-party educational sources  
**Design objective:** Preserve durable access to knowledge without turning the public EKTA Git repository into an unauthorized mirror of copyrighted works.

## 1. Core distinction

EKTA must distinguish:
1. **Discovery access:** catalogue metadata and canonical source links.
2. **Source access:** opening the publisher's official page/PDF directly.
3. **Content access:** searching and reading the source text.
4. **Knowledge access:** querying EKTA-authored or rights-cleared concepts, explanations, methods, skills and relations.
5. **Offline access:** access to locally held files under applicable terms and permissions.

A source record and a deep link alone do not provide full-text search. Conversely, a full-text copy is not required for every access mode.

## 2. Access modes

| Mode | What the user can do | Storage location | Rights gate |
|---|---|---|---|
| Official deep link | Open the exact official record/PDF and inspect the source | Publisher's website | Use official public access; do not mirror |
| Metadata catalogue | Search by title, code, year, grade, field and resource type | EKTA Git repository / database | Bibliographic metadata and links only; assess database terms |
| Rights-cleared text index | Search passages, headings and page references | EKTA text index / database | Written permission or a verified license covering extraction, indexing and display |
| Local private archive | Open downloaded source files offline | User-controlled device/storage | Confirm applicable terms and legal basis; do not redistribute |
| Local OCR/RAG index | Search and ask questions over locally held documents | User-controlled device, local DB/vector store | Confirm permission/legal basis for OCR, indexing, embeddings and generated excerpts; local-only is not itself a license |
| EKTA knowledge graph | Query independently authored or authorized concepts, skills, methods and relations | EKTA knowledge store | Each record must have provenance and rights review; avoid protected expression |
| Open-license corpus | Search, quote, adapt and redistribute within license conditions | EKTA or local store | Verify license, attribution, share-alike, noncommercial and other conditions per item |

## 3. User-facing behavior

A book result should expose:
- Title, book code, academic year, grade, track and subject.
- Publisher's canonical detail page.
- Official PDF link, where exposed by the source.
- Edition and retrieval timestamp.
- Rights status and allowed operations.
- Page-level references only when the page mapping is verified.
- A local-file status indicator when the user has independently added an eligible local file.
- Related EKTA concepts and learning paths, clearly labelled as EKTA-authored or rights-cleared.

When no full text is indexed, the interface must say so and provide the official source link. It must not pretend that the model has read or indexed the entire book.

## 4. Local-first processing

For documents that the user is authorized to process:
1. User obtains the file from the official publisher/source.
2. The local ingestion tool checks file type, checksum, size, encryption and duplicate status.
3. The tool extracts text and page structure; OCR is applied only where required.
4. The index stores page/chapter anchors and source provenance.
5. A local search/RAG layer retrieves relevant passages and reports exact page references.
6. The original file remains in user-controlled storage; the index remains local unless a license explicitly permits remote storage or publication.
7. User can remove the local file and its derived index as a single managed asset.
8. No document is silently uploaded to a cloud model or public repository.

Local processing is a privacy and deployment choice, not a blanket copyright exception. It does not automatically authorize OCR, embeddings, excerpt display, summaries, derivative works or redistribution. Apply the relevant license, source terms and jurisdictional rules.

## 5. Rights-aware ingestion policy

Default for chap.sch.ir:
- Catalogue metadata: allowed for source discovery and internal cataloguing subject to applicable terms.
- Official link: preferred source access route.
- PDF binary in public EKTA: prohibited unless written authorization explicitly permits redistribution.
- Full-text extraction/indexing: BLOCKED until item-level authorization or a verified license/legal basis is recorded.
- Page images, OCR, embeddings, substantial excerpts, summaries, translations and adaptations: require separate rights review; some textbook colophons explicitly restrict these uses without permission.
- Local personal copy: user may use the official download route subject to applicable terms; local indexing is a separate operation requiring its own rights review.
- Third-party open educational resources: ingest according to their exact licenses.

## 6. Rights evidence record

Every processed work must record:
- source and canonical URL;
- title, author/issuer, edition, year and book code/ISBN if present;
- license or permission document URL/ID and retained evidence;
- rights holder and date verified;
- allowed operations (download, store, OCR, index, embed, quote, summarize, translate, adapt, redistribute, commercial use);
- attribution requirements and restrictions;
- territory, expiry, revocation and review date;
- reviewer and decision rationale.

A missing field is not presumed permissive. Use `UNKNOWN` or `BLOCKED`, never an inferred license.

## 7. Recommended EKTA deployment

- **Public GitHub:** source records, metadata schemas, taxonomy maps, original code, original EKTA-authored knowledge and permitted small metadata exports.
- **User device:** optional local archive and local text/vector index for eligible files.
- **Private database:** rights-cleared text and metadata if remote search is needed.
- **Official source:** canonical PDF and publisher page remain the authoritative copy where redistribution is not authorized.
- **Knowledge API/UI:** unify all access modes while preserving source labels, rights constraints and page-level provenance.

## 8. Acceptance criteria
- Every book can be found by metadata and opened at its canonical source.
- Full-text availability is explicit and never fabricated.
- A user can connect a permitted local file without uploading it to public GitHub.
- Local and cloud indexes are distinguishable.
- Rights status is enforced before OCR, indexing, excerpt rendering or export.
- Search answers cite source, edition and page where available.
- Removing a local source also removes its derived local indexes.
- Public builds do not package restricted textbook PDFs or protected text.
