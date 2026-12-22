# EKTA Reference and Engineering Assurance (REA)

**Status:** PROPOSED — additive governance and evaluation specification  
**Scope:** Repository-wide; applies to encyclopedia entries, claims, datasets, calculations, designs, procedures, tools, software, experiments, and engineering decisions.

## Purpose

REA defines how EKTA evaluates whether a reference is authoritative for a stated scope, whether data are fit for a stated use, and whether an engineering statement or implementation is technically substantiated. It complements—not replaces—the existing source, claim, evidence, traceability, quality, and domain-specific validation systems.

A reference repository becomes dependable through inspectable methods and reproducible evidence, not through volume, visual polish, source counts, or an unqualified reputation label.

## Existing contracts to reuse

- [Quality and Evidence Standard](../QUALITY_AND_EVIDENCE.md) — evidence classes and comparison discipline.
- [Source record schema](../../schemas/source-record.schema.json) — canonical source identity and review lifecycle.
- [Claim schema](../../schemas/claim.schema.json) — scoped assertions and provenance.
- [Evidence schema](../../schemas/evidence.schema.json) — verification events.
- [Evidence Index](../EVIDENCE_INDEX.md) — evidence references and exact-commit limitations.
- [Traceability contracts](../../schemas/traceability-link.schema.json) — links between requirements, claims, evidence and artifacts.

REA introduces no replacement identifiers or parallel source registry. Use existing canonical IDs and extend their records only through reviewed schema migrations.

## Assurance dimensions

| Dimension | Evaluation target | Required evidence |
|---|---|---|
| Source authority | Whether the issuer is competent and authoritative for this exact subject | Issuer, mandate, source class, scope |
| Source integrity | Whether the cited artifact is authentic and unchanged | Canonical URL, revision/version, retrieval date, checksum or immutable identifier where available |
| Claim support | Whether the exact cited passage supports the exact claim | Section/page/line/table/commit and claim-to-source mapping |
| Data quality | Whether data meet declared requirements and intended use | Accuracy, completeness, consistency, timeliness, validity, uniqueness, provenance |
| Methodological validity | Whether the method can support the conclusion | Protocol, assumptions, sample, controls, uncertainty, limitations |
| Engineering correctness | Whether the design or implementation satisfies requirements under stated conditions | Requirements traceability, analysis, verification, validation, safety and operating envelope |
| Reproducibility | Whether another competent reviewer can repeat the result | Inputs, versions, environment, procedure, code, raw outputs |
| Currency | Whether the reference remains applicable | Edition/revision, status, supersession check, review date |
| Independence | Whether corroboration is genuinely independent | Distinct evidence lineage, conflicts of interest, shared upstream source |
| Reuse and legal status | Whether content/data/code may be reused as intended | Asset-level license, terms, attribution and restrictions |

Do not collapse these dimensions into a single score. A high score in one dimension cannot compensate for a critical failure in another.

## Source authority classes

Classify sources by role and scope, not by prestige alone:

1. **Normative:** standards, regulations, formally adopted specifications. Authoritative for requirements within their jurisdiction and edition; not automatically proof of implementation performance.
2. **Official technical:** manufacturer, maintainer, regulator, standards-body or project documentation. Primary for the issuer's own product or specification; possible conflicts and marketing claims must be disclosed.
3. **Scholarly:** peer-reviewed papers, theses and research reports. Evaluate methods, peer-review context, sample, reproducibility and publication status.
4. **Experimental:** raw measurements, test reports, benchmark datasets and reproducible experiments. Evaluate apparatus, calibration, uncertainty and test conditions.
5. **Implementation:** source code, issue trackers, release artifacts and reproducible builds. Evidence of implementation behavior only for the inspected revision and environment.
6. **Secondary synthesis:** textbooks, reviews, surveys and technical explainers. Useful for orientation and triangulation; do not silently substitute for primary evidence.
7. **Community discussion:** forums, Q&A and informal reports. Useful for discovery and failure modes; not sufficient alone for safety-critical or normative claims.

A source may occupy different classes for different claims. Record the role per claim.

## Claim-level evaluation

Every consequential claim must state:
- exact proposition and bounded scope;
- intended use and applicable operating conditions;
- canonical source IDs and precise locators;
- source revision/edition and access date;
- supporting, contradicting and missing evidence;
- assumptions, uncertainty, known bias and limitations;
- reviewer and review date;
- verification/validation method and evidence IDs, when applicable.

A citation attached to a paragraph does not prove every sentence in that paragraph. Split compound claims when different parts require different evidence.

## Data quality model

Assess data against declared requirements and intended use. The baseline dimensions are:
- accuracy / closeness to an accepted reference value;
- completeness;
- consistency across records and systems;
- validity against schema and domain constraints;
- uniqueness / duplicate control;
- timeliness and temporal relevance;
- integrity and authenticity;
- provenance and lineage;
- representativeness and known bias, where applicable.

For every metric, define numerator, denominator, population, threshold, measurement method, observation time and exclusions. Mark a dimension **NOT_ASSESSED** when no defensible measurement exists. Do not substitute missing values with zero or claim accuracy from syntactic validity.

## Engineering correctness model

Engineering assurance is use-case-specific and requires explicit acceptance criteria. Select applicable evidence:
- requirements and hazard traceability;
- dimensional, unit, boundary-condition and conservation checks;
- analytical derivation and independent calculation;
- simulation with model assumptions and calibration;
- component, integration, system and acceptance tests;
- metrology, calibration, uncertainty budget and repeatability;
- safety analysis, operating limits and failure modes;
- performance, reliability, maintainability and lifecycle trade-offs;
- independent technical review and reproducibility.

Distinguish:
- **Verification:** objective evidence that specified requirements were met.
- **Validation:** objective evidence that the result is fit for its intended use in its intended context.
- **Calibration:** relationship between instrument indication and reference values under stated conditions.
- **Reproduction:** repeat execution of a described method.
- **Independent replication:** reproduction by an independent party or setup.

A passing software test does not establish physical safety, scientific truth, or suitability outside tested conditions.

## Rating scale and release gates

Use a per-dimension ordinal scale:
- **0 — Unknown:** no assessable evidence.
- **1 — Weak:** indirect, incomplete or poorly controlled evidence.
- **2 — Supported:** relevant evidence exists, with material limitations.
- **3 — Strong:** primary and traceable evidence, method reviewed, key limitations controlled.
- **4 — Independently corroborated:** strong evidence plus independent reproduction/review appropriate to the risk.

This scale is descriptive, not a probability and not a universal percentage of truth.

Mandatory gates:
- unresolved source authenticity or revision ambiguity → no VERIFIED source status;
- unsupported claim locator or material contradiction → claim remains RESEARCHED / BLOCKED;
- missing operating conditions or acceptance criteria → no VALIDATED engineering status;
- safety-critical application without competent review and relevant tests → BLOCKED for operational recommendation;
- license uncertainty → no unrestricted reuse claim;
- stale or superseded source → disclose and re-evaluate before use.

## Decision statuses

Use existing EKTA statuses where possible. Add no automatic promotion:
- DISCOVERED: candidate only.
- RESEARCHED: source and claim examined, not fully verified.
- VERIFIED: stated claim or requirement supported by objective evidence within its declared scope.
- VALIDATED: intended-use criteria met under recorded conditions.
- NOT_RUN: required evaluation not executed.
- BLOCKED: evaluation cannot proceed; blocker recorded.
- DEPRECATED: no longer recommended; replacement and reason recorded.

Never infer VERIFIED from source reputation, a high dimension score, a passing schema, or the presence of a citation.

## Review and maintenance

- Recheck standards and specifications on edition changes, withdrawals, corrigenda and jurisdiction changes.
- Recheck software sources on release, security advisory and major API changes.
- Set review intervals by volatility and consequence; record the rationale.
- Preserve previous assessments and revisions; do not silently overwrite evidence.
- Resolve conflicts explicitly; retain minority findings when technically relevant.
- Separate automated checks from expert judgment and record which was used.
- Use risk-based independent review for safety-critical, regulated, high-cost and irreversible decisions.

## External foundations

The following are framework references for method design, not blanket certification claims:
- [ISO 8000-1 — Data quality overview](https://www.iso.org/standard/81745.html)
- [ISO 8000-61 — Data quality management process reference model](https://www.iso.org/standard/63086.html)
- [ISO/IEC 25024 — Measurement of data quality](https://www.iso.org/standard/35749.html)
- [NIST Research Data Framework, SP 1500-18r2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/1500-18/NIST.SP.1500-18r2.html)
- [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)

Standards are copyrighted works. EKTA records identifiers, scope, status and links; it does not reproduce protected normative text. Confirm current editions and applicable jurisdiction before relying on a standard.

## Implementation boundary

This document establishes the evaluation contract. It does **not** claim that every existing EKTA record has been assessed, that all domain validators exist, or that EKTA is certified/accredited by an external body. Operational adoption requires domain-specific schemas, populated records, validators, CI gates, review assignments and evidence from actual runs.
