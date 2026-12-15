# chap.sch.ir — EKTA Source Integration

**Source record:** [EKTA-SRC-000010](../research/sources/EKTA-SRC-000010-chap-sch-ir.md)  
**Intake workflow:** [INGEST_CHAP_TEXTBOOKS](../workflows/INGEST_CHAP_TEXTBOOKS.md)  
**Taxonomy crosswalk:** [chap-taxonomy-map.yml](../references/sources/chap-taxonomy-map.yml)

## Integration scope
The official Iranian textbook portal is registered as an educational source for the Universal Knowledge Atlas. The integration separates four outputs:
1. **Catalogue metadata:** bibliographic and curriculum metadata with source links.
2. **Edition history:** year-specific records retained independently for longitudinal analysis.
3. **Knowledge maps:** EKTA-authored concept, method, skill and progression maps with source-level provenance.
4. **Learning objects:** original exercises, skill matrices, practical procedures and assessment maps, subject to independent review and rights controls.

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
   +--> PDF link metadata ----------> Rights gate (no automatic mirroring)
                                      |
                                      +--> Authorized extraction only
                                              |
                                              +--> Candidate learning outcomes
                                              +--> Concept / method / skill candidates
                                              +--> EKTA-authored maps and learning objects
```

## Initial discoveries
The portal is not limited to general academic textbooks. Its visible hierarchy includes theoretical education, technical/vocational pathways, work-knowledge occupations, agriculture and food, health and services, arts, and teacher resources. This makes it a potential bridge between formal curriculum, practical competencies, engineering techniques, and vocational skill progression.

A representative 1405–1406 book page exposed the following fields: title, upload date, book code, educational period, field/track, grade, academic year, and a downloadable PDF with filename and file size. The recent-books view includes teacher guides and vocational titles as well as general textbooks.

## Rights boundary
The official FAQ describes public access and downloads as free and available without login. The portal's publication notice separately reserves rights to the issuing authority. These statements are compatible: free access is not a blanket redistribution license. EKTA therefore stores source metadata and links only unless item-level authorization is established.

## Current maturity
- Source registration and initial portal analysis: RESEARCHED.
- Crosswalk: PROPOSED.
- Complete catalogue snapshot: NOT_RUN.
- Full-text ingestion: BLOCKED pending permission.
- Canonical concept/skill extraction: NOT_RUN.
- No taxonomy registry or runtime behavior changed.
