# Source Register and Acquisition Policy

## Source classes
- standards bodies and specifications;
- academic publications and research repositories;
- language catalogues and typological databases;
- language-community and cultural institutions;
- official educational frameworks;
- software and API documentation;
- open corpora and datasets;
- field recordings and locally collected materials.

## Required source metadata
research_lead_ref (domain-local discovery pointer), canonical_source_id (EKTA-SRC-###### after promotion into SOURCE), title, creator, publisher, source_type, canonical_url, version_or_edition, publication_date, accessed_at, license, terms_url, attribution, content_hash (for acquired artifacts), scope, limitations, supported_claim_ids and review_status.

The `LSA-SRC-*` values in the research register are discovery-lead references only, not canonical source identities or a competing source registry. Once a lead is accepted for reuse, create or link its canonical record through EKTA SOURCE and store that `EKTA-SRC-*` identifier. Until then, records remain research leads and cannot be treated as approved canonical evidence.

## Acquisition states
DISCOVERED → METADATA_REVIEWED → LICENSE_REVIEWED → APPROVED_FOR_USE → ACQUIRED → VALIDATED → PUBLISHED.

A source may be cited without being copied. APPROVED_FOR_USE does not mean bulk redistribution is permitted. Preserve original license text or a link where legally appropriate.

## Reuse rules
1. Prefer authoritative originals and versioned releases.
2. Do not copy full books, standards, articles, dictionaries, corpora, recordings or course materials unless license and terms explicitly permit it.
3. Keep source attribution and provenance with derived records.
4. Record dataset version and exact retrieval date.
5. Separate source metadata from EKTA explanatory text.
6. For community language materials, record consent, access protocol, attribution preference and community governance.
7. For voice, sign, biometric or identifiable media, enforce privacy and access controls.
8. If rights are unclear, retain bibliographic metadata and link only; mark content acquisition BLOCKED.
9. Dataset license and each component asset license may differ.
10. Never use automated crawling to bypass access controls, paywalls or robots restrictions.

## Animal research requirements

Record species/taxon, observation location at safe precision, signal channel, behavioral context, sampling conditions, equipment, annotation method, welfare/permit requirements and uncertainty. Avoid publishing sensitive location data for vulnerable species.

## Review statuses

PROPOSED, RESEARCHED, VERIFIED, IMPLEMENTED, VALIDATED, NOT_RUN, BLOCKED, DEPRECATED.

Status describes EKTA's work on a source or artifact, not the authority of the source itself.
