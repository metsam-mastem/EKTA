# ASEA Data Model and Integration Contracts

## Canonical ownership
ASEA owns its system-engineering case records, system models, architecture decision records, application composition records and lifecycle/evaluation crosswalks. It does not duplicate canonical EKTA concepts, component records, technology records, sources or specialist-domain entries.

## Core record types
| Record | Purpose | Proposed identity |
|---|---|---|
| SystemCase | System-of-interest and context | ASEA-SYS-xxxxxx |
| SystemElement | Component, subsystem or external participant | ASEA-ELE-xxxxxx |
| InterfaceContract | Typed interaction boundary | ASEA-IFC-xxxxxx |
| RequirementLink | Requirement and traceability metadata | ASEA-REQ-xxxxxx |
| ArchitectureView | Structural/behavioral/operational view | ASEA-AVW-xxxxxx |
| ArchitectureDecision | Trade-off and selected decision | ASEA-ADR-xxxxxx |
| Scenario | Operational scenario or use case | ASEA-SCN-xxxxxx |
| MetricDefinition | Measurement definition | ASEA-MET-xxxxxx |
| TestRecord | Test execution metadata | ASEA-TST-xxxxxx |
| EvidenceRecord | Source or observed evidence | ASEA-EVD-xxxxxx |
| RiskRecord | Risk, hazard or failure analysis | ASEA-RSK-xxxxxx |
| ConfigurationBaseline | Versioned system configuration | ASEA-CFG-xxxxxx |
| ApplicationPattern | Reusable application composition | ASEA-APP-xxxxxx |

IDs are proposed namespace contracts for this atlas. Allocation must be checked for uniqueness before a record is committed. Never recycle an ID.

## Common metadata
Each record should include id, record_type, title, version, status, maturity, created_at, updated_at, source_refs, evidence_refs, owner, language, relations, limitations and review_notes.

## Relationship vocabulary
Initial local relations: CONTAINS, ALLOCATES_REQUIREMENT, IMPLEMENTS, REALIZES, INTERFACES_WITH, DEPENDS_ON, EXCHANGES, CONTROLS, OBSERVES, MEASURED_BY, VERIFIED_BY, VALIDATED_BY, EVIDENCED_BY, CONFIGURED_AS, DERIVED_FROM, REFERENCES and REPLACES.

These are local relationship semantics. Cross-atlas relations must use existing EKTA graph/registry predicate contracts where applicable; do not add local predicates to shared registries without governance review.

## Data and evidence rules
- Store source facts separately from engineering interpretation.
- Keep units, coordinate frames, time bases and uncertainty explicit.
- Preserve raw observations where legally and operationally appropriate.
- Record transformations and tool versions.
- Distinguish missing, unknown, not applicable and not measured.
- Avoid storing secrets, credentials or unnecessary personal data.
- Use relative repository paths and stable IDs.
- Do not infer validation from the presence of a document or diagram.

## Interchange
Initial authoring formats: Markdown for human-readable records and JSON/YAML for structured metadata. JSON Schema should validate machine-readable records. CSV is for tabular exchange, not the sole canonical representation of relational system models.

Potential interchange adapters include SysML v2, ReqIF, OSLC, FMI, AutomationML and domain-specific CAD/EDA/PLM formats. Each requires separate compatibility and licensing assessment; no adapter is claimed implemented here.

## Privacy and security
System records may reveal infrastructure topology, vulnerabilities, industrial processes or personal data. Apply classification, least privilege, secret scanning, data minimization, redaction and review before publication.
