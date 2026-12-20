# CORE-ON Integration Record

**Canonical repository:** https://github.com/metsam-mastem/CORE-ON  
**Default branch:** `main`  
**Integration state:** source-reference-only  
**License review:** root `LICENSE` file was not found in the inspected path; full license and dependency audit NOT RUN.

## Verified repository profile

The repository README describes CORE-ON as a multilingual, source-grounded Quran knowledge platform. It separates source content, knowledge structures and platform software. Its integrity policy distinguishes Arabic source text from translations, transliterations, tafsir and editorial interpretation; it also requires edition-level provenance, rights review and explicit completeness status. The README reports a foundation milestone with an intentionally empty edition catalog.

## EKTA integration boundary

- CORE-ON retains authority over Quranic source content, editions, rights, scholarly review and its platform-specific schemas.
- EKTA may provide general engineering methods, software architecture, provenance patterns, validation techniques and reusable non-content tooling.
- Quranic text, translations, tafsir, recitation media, manuscript images and editorial interpretations are not imported into EKTA through this integration.
- No corpus mirroring or source-code copying is authorized by this record.
- No submodule is created until license, data-rights, content-governance and update-policy reviews are complete.

## Candidate integration interfaces

1. Shared non-domain-specific provenance and integrity methods.
2. Versioned API/schema references.
3. Build and validation evidence links.
4. Optional read-only repository status adapter.
5. Explicit cross-project engineering decisions with ownership and source attribution.

## Verification limits

This record is based on the upstream README and repository visibility. It is not a Quranic textual review, scholarly validation, license determination, full source audit or runtime integration.
