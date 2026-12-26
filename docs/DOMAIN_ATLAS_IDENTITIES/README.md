# EKTA Domain Atlas Identity Index
**Version:** 0.1.0 | **Status:** DOCUMENTED — identity/placement only | **Date:** 2026-12-23  
**Parent:** Universal Knowledge Atlas (UKA) | **Federation:** Atlas of Atlases (AoA)

## Purpose
This package assigns candidate identities, canonical placement proposals, ownership boundaries and UKA mappings to the requested knowledge domains. It does not populate specialist encyclopedias, ingest corpora, download datasets, certify sources or implement runtimes.

## Existing authorities to extend (no parallel duplicates)
- UKA: `docs/UNIVERSAL_KNOWLEDGE_ATLAS/` — universal navigation and cross-domain classification.
- AoA: `docs/ATLAS_OF_ATLASES/` — atlas identity, federation and lifecycle governance.
- Engineering taxonomy: `taxonomy/territories.yml`, `taxonomy/domains.yml` — preserve 26 territories and existing operational domains.
- Knowledge Library: `docs/KNOWLEDGE_LIBRARY/` — lexical senses, source metadata, citations, evidence and knowledge assets.
- Creative Arts Atlas: `docs/CREATIVE_ARTS_ATLAS/` — creative disciplines, cinema and literary/performing arts.
- Media & Motion Foundry: `docs/MEDIA_MOTION_FOUNDRY/` — production execution and media pipelines.
- Neurocognitive Atlas: `docs/NEUROCOGNITIVE_ATLAS/` — cognitive science foundations.
- Content Operations: `docs/CONTENT_OPERATIONS/` — customer, commerce and business operations.
- Poetic Engineering: `docs/POETIC_ENGINEERING/` — cross-domain literary/engineering meaning relations.
- Existing candidates CAND-005 (memory/ingestion) and CAND-006 (creative media) are reused, not duplicated.

## Candidate identities
| ID | Identity | Proposed canonical location | UKA |
|---|---|---|---|
| CAND-010 | Engineering Systems & Reverse Engineering | `docs/DOMAIN_ATLAS_IDENTITIES/ENGINEERING_AND_INDUSTRY.md` | 01,02,03,07,18,19 |
| CAND-011 | Interdisciplinary Integration & Conflict Analysis | `docs/DOMAIN_ATLAS_IDENTITIES/ENGINEERING_AND_INDUSTRY.md` | 01–20 |
| CAND-012 | Industry & Production Systems | `docs/DOMAIN_ATLAS_IDENTITIES/ENGINEERING_AND_INDUSTRY.md` | 07,08,09,10,13,14,16,18 |
| CAND-013 | Multilingual Language & Linguistic Systems | `docs/DOMAIN_ATLAS_IDENTITIES/LANGUAGE_AND_LITERATURE.md` | 01,04,05,12,17,19 |
| CAND-014 | World Literature & Poetry | `docs/DOMAIN_ATLAS_IDENTITIES/LANGUAGE_AND_LITERATURE.md` | 05,06,17,19,20 |
| CAND-015 | Financial Systems, Investment & Trading | `docs/DOMAIN_ATLAS_IDENTITIES/FINANCE_AND_DIGITAL_SYSTEMS.md` | 01,04,10,11,17,18,19 |
| CAND-016 | Blockchain & Crypto Systems | `docs/DOMAIN_ATLAS_IDENTITIES/FINANCE_AND_DIGITAL_SYSTEMS.md` | 01,07,10,11,17,18,19 |
| CAND-017 | Islamic Textual & Intellectual Traditions | `docs/DOMAIN_ATLAS_IDENTITIES/ISLAMIC_COGNITIVE_BUSINESS_OCCUPATIONS.md` | 05,11,12,17,20 |
| CAND-018 | Cognitive, Creative & Innovation Systems | `docs/DOMAIN_ATLAS_IDENTITIES/ISLAMIC_COGNITIVE_BUSINESS_OCCUPATIONS.md` | 04,05,06,07,12,19 |
| CAND-019 | Entrepreneurship, Business & SaaS Systems | `docs/DOMAIN_ATLAS_IDENTITIES/ISLAMIC_COGNITIVE_BUSINESS_OCCUPATIONS.md` | 04,09,10,11,13,17,19 |
| CAND-020 | Occupations, Professions & Labor Market | `docs/DOMAIN_ATLAS_IDENTITIES/ISLAMIC_COGNITIVE_BUSINESS_OCCUPATIONS.md` | 04,09,10,11,12,13,14 |
| CAND-021 | Cross-Language Literary Corpus Integration | `docs/DOMAIN_ATLAS_IDENTITIES/LANGUAGE_AND_LITERATURE.md` | 05,17,19,20 |

## Existing-domain integration profiles (not new atlas identities)
- Cinema, film, animation and content production: Creative Arts Atlas + Media & Motion Foundry; reuse CAND-006.
- Knowledge, information, epistemology, wisdom, documentation and knowledge hierarchy: UKA + Knowledge Library + existing documentation/standards engineering domain.
- Persian poetry and Ganjoor: Literary Corpus Integration + Poetic Engineering + Knowledge Library; corpus ingestion is a separate rights-gated task.
- TradingView: platform/tool profile under Financial Systems & Trading, not a separate atlas.
- Iranian guilds, occupations and job classifications: Occupations & Labor Market, using source-specific, dated national crosswalks.
- Freelancing and online services: occupation/work-arrangement records linked to Business/SaaS and industry records.

## Existing-domain integration profiles
See [Existing Domain Integration Profiles](EXISTING_DOMAIN_INTEGRATION_PROFILES.md) for cinema/content production, knowledge and epistemology, technical documentation, TradingView, freelancing, remote work and online service delivery. These extend existing owners and do not create duplicate atlases.

## Identity rules
1. Candidate IDs are backlog identities, not permanent atlas IDs or proof of implementation.
2. Permanent `EKTA-ATL-xxxxxx` IDs are assigned only after AoA duplicate-owner review.
3. Each canonical concept, lexical sense, source, claim and corpus record has one owner; other atlases reference it.
4. Classification is many-to-many; field membership is not a causal or structural relation.
5. Preserve existing IDs, taxonomies, schemas, registry entries and file paths.
6. Copyrighted corpora and proprietary dictionaries are represented through lawful metadata, licenses and links only.
7. Statuses for content, runtime, evidence and validation remain separate.

## Required identity-document fields
Identifier, name/aliases, purpose, scope, exclusions, taxonomy placement, owned record families, cross-domain interfaces, source/licensing policy, expected artifacts, validation gates and non-implementation boundary.

**Current result:** 12 candidate identities and integration profiles are documented as placement proposals. Content population, source verification, runtime implementation and comprehensive validation are NOT RUN.
