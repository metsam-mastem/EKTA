# Implementation Roadmap

**Status:** PROPOSED  
**Parent:** Universal Knowledge Atlas (UKA)  
**Scope:** Specialist knowledge content and future structured integration.

## Phase 1 — Atlas foundation
- [x] Define domain boundaries and cross-domain relationships.
- [x] Create specialist branch map and navigation.
- [x] Add initial evidence and safety principles.
- [x] Register authoritative starter sources.
- [ ] Expert review of scientific and clinical content.
- [ ] Verify every internal and external link.

## Phase 2 — Curated knowledge corpus
- [ ] Populate core concepts with stable EKTA IDs.
- [ ] Create structured records for methods, tests, skills, sports, dietary patterns and equipment.
- [ ] Add claim-level evidence and conflicting findings.
- [ ] Add Persian-English terminology and sense-level lexical mapping.
- [ ] Build population-specific records and safety annotations.

## Phase 3 — Machine-readable integration
- [ ] Reuse existing universal field and concept schemas.
- [ ] Add typed relations only from the canonical EKTA relation registry.
- [ ] Add source and evidence metadata to each record.
- [ ] Add schema, ID, reference and graph-integrity tests.
- [ ] Add crosswalks to UKA-03, UKA-04, UKA-08, UKA-12 and UKA-18.

## Phase 4 — Learning and applied practice
- [ ] Create learning pathways for anatomy, movement, fitness, nutrition and sport science.
- [ ] Add safe, non-clinical practical skill records.
- [ ] Add assessment rubrics and reproducible test protocols.
- [ ] Add coaching and physical education case studies.
- [ ] Separate general education from clinical pathways.

## Phase 5 — Data and engineering
- [ ] Define measurement data contracts.
- [ ] Add sensor, wearable and equipment registries.
- [ ] Add reproducible analysis notebooks and reference datasets where licensed.
- [ ] Evaluate open-source biomechanics, exercise and nutrition tools.
- [ ] Add privacy and data-governance requirements.

## Acceptance gates
1. No modification to canonical EKTA territory IDs or existing registries without a governed migration.
2. Every published factual claim has a traceable source or explicit uncertainty label.
3. Health and nutrition content is not presented as individualized clinical advice.
4. Fasting, supplements and body-composition claims include risk and evidence limitations.
5. All internal navigation resolves.
6. Tests and validation results are reported against the exact commit.
7. Content coverage, source coverage, review coverage and implementation coverage remain separate metrics.

## Current verification
- Documentation files authored on the feature branch.
- Automated schema validation: NOT RUN.
- Full repository test suite: NOT RUN.
- Clinical/sports-science expert review: NOT RUN.
- Runtime search/index integration: NOT RUN.
