# Unclassified & Declassified Technical Source Atlas

**Version:** 0.1.0  
**Status:** DOCUMENTED / DISCOVERY CATALOG IMPLEMENTED  
**Date:** 2026-12-23  
**Parent:** Universal Knowledge Atlas (UKA), Atlas of Atlases (AoA)  
**Repository:** `metsam-mastem/EKTA`

## 1. Purpose

Provide a governed discovery and ingestion entry point for publicly accessible, unclassified and officially declassified scientific, engineering, technical and historical records. The atlas is a source-discovery subsystem under UKA, not a new universal taxonomy, independent source identity authority, or duplicate specialist encyclopedia.

The catalog identifies authoritative repositories and their discovery interfaces. It does not imply that every indexed record has been downloaded, reviewed, reproduced or validated.

## 2. Scope and access classes

- `PUBLIC_UNCLASSIFIED`: the issuing custodian makes the record publicly available without a classification restriction.
- `OFFICIALLY_DECLASSIFIED`: the competent authority has formally declassified the record and made it publicly accessible.
- `PUBLIC_RESEARCH`: openly accessible research output; classification status is generally not the relevant attribute.
- `PUBLIC_METADATA_ONLY`: metadata or citation is public; full text may be restricted, unavailable or separately licensed.
- `MIXED_COLLECTION`: the repository contains mixed access states; only individually verified public records may enter the public ingestion queue.

A document's access class is assessed at the individual record and asset level. A repository's public landing page does not authorize downloading every linked object. Never attempt to access, infer, reconstruct or bypass classified, controlled, export-restricted, credential-gated or otherwise non-public material.

## 3. Canonical integration boundaries

- UKA owns universal field navigation and crosswalks.
- AoA owns atlas identity, federation and maturity metadata.
- Existing `schemas/source-record.schema.json`, `schemas/claim.schema.json`, `schemas/evidence.schema.json`, reference catalogs and specialist source registers remain authoritative for canonical records.
- This package's `data/source-discovery-catalog.json` is a discovery seed catalog only. Its local `seed_key` is not an EKTA source ID and must not be used as a canonical citation identity.
- Before a source is promoted, create or link the appropriate canonical source record under the existing source schema and capture claims/evidence separately.
- Detailed engineering, medical, software, materials and other specialist content remains owned by the relevant existing atlas.

## 4. Discipline inventory

The [Discipline Discovery Index](DISCIPLINE_DISCOVERY_INDEX.md) enumerates candidate disciplines, subdisciplines and cross-cutting methods across all 20 existing UKA families. It is a non-canonical discovery inventory; it does not allocate stable IDs or supersede specialist atlas ownership.

## 5. Discovery catalog

The machine-readable seed catalog is at [`data/source-discovery-catalog.json`](data/source-discovery-catalog.json), validated against [`schemas/source-discovery-catalog.schema.json`](schemas/source-discovery-catalog.schema.json).

It includes government technical report libraries, science gateways, national archives, standards and measurement bodies, and domain repositories. Entries identify scope, public access model, discovery interface, API state and limitations. API state is deliberately conservative: `AVAILABLE` only where an official harvesting/API route is documented; otherwise `WEB_DISCOVERY` or `UNKNOWN`.

## 6. Knowledge coverage

The source-to-field crosswalk is maintained in [`FIELD_COVERAGE.md`](FIELD_COVERAGE.md). It maps source families to the existing UKA-01…UKA-20 fields without redefining those fields.

Coverage is multi-dimensional:
- discovery-source coverage;
- record metadata coverage;
- full-text availability;
- rights and license review;
- source quality review;
- claim/evidence coverage;
- specialist-domain review;
- reproducibility and implementation.

Do not report one aggregate completeness percentage.

## 7. Ingestion lifecycle

`DISCOVER → IDENTIFY → ACCESS_CHECK → RIGHTS_CHECK → METADATA_CAPTURE → DEDUPLICATE → STAGE → EXTRACT → SEGMENT → CLAIM_LINK → DOMAIN_REVIEW → VALIDATE → PROMOTE`

Every transition records source URL, exact record identifier, retrieval time, source revision where available, asset hash, license/access decision, tool version and outcome. Fail closed when access or rights cannot be established.

Original source files should be stored in a controlled source-artifact area or linked by stable remote URI; public Git must not become a bulk mirror of third-party collections. Store only material permitted by the source's terms and EKTA's distribution policy. Prefer metadata, concise attributed summaries, stable links and hashes over wholesale copying.

## 8. Record families

A future populated knowledge record may include:
- field, discipline and subfield;
- concept, term and definition;
- theory, model, principle and hypothesis;
- method, technique, algorithm and procedure;
- instrument, tool, material and component;
- dataset, report, paper, patent and standard;
- experiment, case study, project and historical event;
- skill, competency, prerequisite and assessment;
- hazard, failure mode, limitation and safety control;
- application, industry, profession and commercial opportunity.

Use existing schemas and stable ID authorities. Do not invent canonical IDs or add a new predicate without a reviewed migration.

## 9. Validation and maturity

The catalog validator checks structural invariants, unique seed keys, required fields, URL syntax, allowed access/API states and UKA field references. It does not verify remote availability, document contents, declassification status, copyright, scientific correctness or technical reproducibility.

Current package maturity:
- Source discovery seed catalog: IMPLEMENTED.
- Catalog schema and validator: IMPLEMENTED.
- Official source URL verification: RESEARCHED for listed primary portals; record-level verification remains pending.
- Bulk downloads and full-text extraction: NOT RUN.
- Record-level rights review: NOT RUN.
- Claim-level scientific review: NOT RUN.
- Runtime connectors, scheduler, OCR/ETL and graph publication: NOT IMPLEMENTED.
- Full EKTA CI: pending exact-head GitHub Actions evidence.

## 10. Related EKTA systems

- [Universal Knowledge Atlas](../UNIVERSAL_KNOWLEDGE_ATLAS/README.md)
- [Atlas of Atlases](../ATLAS_OF_ATLASES/README.md)
- [Knowledge Library](../KNOWLEDGE_LIBRARY/README.md)
- [Primary Source Directory](../../references/PRIMARY_SOURCES.md)
- [Repository operating contract](../../AGENTS.md)

## 11. Next implementation stages

1. Reconcile this discovery catalog with existing source records and open PRs.
2. Add source-specific API adapters only after documenting official endpoints, terms and rate limits.
3. Build a resumable metadata-only harvesting pipeline with deterministic deduplication.
4. Add quarantine staging for downloaded files, malware checks, MIME validation, OCR and text extraction.
5. Link extracted claims to page/section-level source locations.
6. Run domain-specific review and exact-head CI before promotion.
7. Add local-first search and graph projections as rebuildable derived artifacts.
