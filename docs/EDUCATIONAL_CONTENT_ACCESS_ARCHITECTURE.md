# Educational Content Access Architecture

**Status:** PROPOSED  
**Applies to:** chap.sch.ir and other third-party educational sources  
**Objective:** Preserve reliable knowledge access without turning the public EKTA Git repository into an unauthorized mirror of copyrighted works.

## 1. Access is not the same as storage

EKTA distinguishes:
1. **Discovery access:** searchable bibliographic metadata and canonical source links.
2. **Source access:** opening the publisher's official book page or PDF.
3. **Full-text access:** searching and reading the source text.
4. **Knowledge access:** querying EKTA-authored or rights-cleared concepts, explanations, methods, skills and relations.
5. **Offline access:** reading locally held files under applicable terms and permissions.

A metadata record alone does not provide full-text search. A public PDF mirror is not required for users to open the official source.

## 2. Access modes

| Mode | User capability | Storage | Rights gate |
|---|---|---|---|
| Official deep link | Open exact official record/PDF | Publisher website | Use official public access; do not mirror |
| Metadata catalogue | Search title, code, year, grade, field, resource type | EKTA catalogue | Respect source terms and metadata/database rights |
| Rights-cleared text index | Search passages, headings and page references | Authorized EKTA text store | License/permission must cover extraction, indexing and display |
| Local archive | Read eligible files offline | User-controlled device | Confirm applicable terms and legal basis; no redistribution |
| Local OCR/RAG | Search/query locally held documents | User device/local DB | Confirm rights for OCR, embeddings, retrieval and excerpt display; local-only is not itself a license |
| EKTA knowledge graph | Query original or authorized concepts and skills | EKTA knowledge store | Provenance and rights review for every record |
| Open-license corpus | Search, quote, adapt and redistribute within license | EKTA or local store | Verify exact license and conditions per item |

## 3. User-facing behavior

Each book result should expose:
- Title, book code, academic year, grade, track and subject.
- Canonical official detail page and official PDF URL, where available.
- Edition and retrieval timestamp.
- Rights status and allowed operations.
- Page-level references only when page mapping is verified.
- Local-file status when the user has added an eligible local file.
- Related EKTA concepts and learning paths, clearly labelled as EKTA-authored or rights-cleared.

When full text is not indexed, the interface must say so and provide the official source link. It must never imply that the entire book has been ingested.

## 4. Local-first processing

For documents the user is authorized to process:
1. User obtains the file from the official publisher/source.
2. Local ingestion checks file type, checksum, size, encryption and duplicate status.
3. Text and page structure are extracted; OCR is applied only when needed.
4. Index entries retain page/chapter anchors and source provenance.
5. Local search/RAG retrieves passages and reports exact page references.
6. Original files remain in user-controlled storage; indexes remain local unless the license explicitly permits remote storage/publication.
7. No document is silently uploaded to a cloud model or public repository.
8. Removing a local source also removes its derived local indexes.

Local processing is a privacy/deployment choice, not a blanket copyright exception. It does not automatically authorize OCR, indexing, embeddings, excerpt display, summaries, adaptations or redistribution. Apply the relevant license, source terms and jurisdictional rules.

## 5. Rights-aware ingestion policy

Default for chap.sch.ir:
- Catalogue metadata and canonical links: source-discovery use, subject to applicable terms.
- Official PDF: user opens/downloads from the publisher's site.
- PDF binary in public EKTA: BLOCKED unless written authorization explicitly permits redistribution.
- Full-text extraction/indexing: BLOCKED until item-level authorization or a verified applicable license/legal basis is recorded.
- Page images, OCR, embeddings, substantial excerpts, summaries, translations and adaptations: require separate rights review; inspected textbook colophons explicitly restrict multiple forms of reuse without permission.
- Local personal copy: use the official download route subject to applicable terms; local indexing is a separate operation requiring its own rights review.
- Open educational resources: ingest according to their exact licenses.

## 6. Rights evidence record

Every processed work must record:
- source and canonical URL;
- title, author/issuer, edition, year and book code/ISBN if present;
- license or permission document URL/ID and retained evidence;
- rights holder and verification date;
- allowed operations (download, store, OCR, index, embed, quote, summarize, translate, adapt, redistribute, commercial use);
- attribution requirements and restrictions;
- territory, expiry, revocation and review date;
- reviewer and decision rationale.

Missing rights data is `UNKNOWN` or `BLOCKED`, never presumed permissive.

## 7. Recommended deployment

- **Public GitHub:** source records, metadata schemas, taxonomy maps, code, original EKTA knowledge and permitted metadata exports.
- **User device:** optional local archive and local text/vector index for eligible files.
- **Private database:** rights-cleared text and metadata where remote search is needed.
- **Official source:** canonical PDF and publisher page remain authoritative when redistribution is not authorized.
- **Knowledge API/UI:** unify access modes while preserving source labels, rights constraints and page-level provenance.

## 8. Acceptance criteria
- Every catalogue record can be found by metadata and opened at its canonical source.
- Full-text availability is explicit and never fabricated.
- A permitted local file can be indexed without uploading it to public GitHub.
- Local and cloud indexes are distinguishable.
- Rights status is enforced before OCR, indexing, excerpt rendering or export.
- Answers cite source, edition and page where available.
- Removing a local source removes its derived local indexes.
- Public builds do not package restricted textbook PDFs or protected text.
