# TP2040 — Governance, Evidence, Risk and Quality Controls

**Document ID:** EKTA-TP2040-GOV-0001  
**Version:** 0.1.0  
**Status:** PROPOSED controls

## 1. Decision authority

EKTA repository governance and maintainer decisions remain authoritative. TP2040 does not create a new organization, legal entity, management hierarchy or approval authority. Program decisions must be recorded through existing EKTA decision and project-control mechanisms.

## 2. Evidence hierarchy

Classify evidence by type; do not collapse them into one confidence label:

1. Statute, regulation or formally adopted standard (exact jurisdiction/edition required).
2. Peer-reviewed research and reproducible academic results.
3. Official vendor specifications, manuals, filings and developer documentation.
4. Independent laboratory measurements with method and calibration.
5. Reproducible internal tests and benchmark records.
6. Customer interviews and observed operational data.
7. Vendor marketing, analyst commentary and media reports.
8. Unverified hypotheses and informal statements.

A vendor document is primary evidence of what the vendor states, not independent proof of performance. A patent publication is evidence of a disclosed claim, not proof of implementation, validity or freedom to operate.

## 3. Claim ledger

Every material claim should record:
- Claim ID and exact wording.
- Claim type: technical, market, financial, legal, regulatory or strategic.
- Source URL or artifact path.
- Publisher/author and publication date.
- Access date and relevant revision/edition.
- Supporting section, table, page or dataset.
- Evidence class and limitations.
- Contradictory sources and unresolved uncertainty.
- Reviewer and next review date.

## 4. Risk register

| Risk ID | Risk | Initial control | Escalation trigger |
|---|---|---|---|
| R-01 | Scope expansion | One beachhead and stage gates | More than one unvalidated product track |
| R-02 | No customer demand | Structured discovery before build expansion | No repeated pain or buyer |
| R-03 | Capital overrun | Stage funding and stop-loss | Spend without measurable gate outcome |
| R-04 | Vendor lock-in | Open interfaces and alternatives | Single critical non-substitutable dependency |
| R-05 | Supply disruption | Second-source analysis for critical parts | Lead-time or allocation threat |
| R-06 | IP infringement/licensing | License inventory and counsel review | Unclear rights or copyleft obligations |
| R-07 | Cybersecurity | Threat modeling, least privilege and patching | Critical unmitigated vulnerability |
| R-08 | Physical safety | UEIL/HES procedures and authorization | Unreviewed energy, motion, thermal or RF hazard |
| R-09 | Benchmark misrepresentation | Reproducible method and raw data | Missing config or selective reporting |
| R-10 | Talent bottleneck | Skill matrix and succession/partner plan | Single-person critical knowledge |
| R-11 | Regulatory/export controls | Jurisdiction-specific screening | Controlled technology, data or destination |
| R-12 | Quality/reliability | Verification, traceability and failure analysis | Repeat failure or unknown failure mode |
| R-13 | Data/privacy exposure | Data minimization and access controls | Sensitive customer data without approved basis |
| R-14 | Technology obsolescence | Periodic architecture and vendor review | Roadmap dependency no longer viable |

Risk likelihood and impact must be assessed for each actual product and jurisdiction; the table is a starter register, not a completed risk assessment.

## 5. Quality gates

- Requirements trace to design, test and evidence.
- Hardware/software configurations are revision-bound.
- Build and benchmark instructions are reproducible.
- Known defects and limitations are published.
- Security and safety reviews match the product's actual risk.
- No production release without rollback, support and incident procedures.
- No certification claim without certificate scope and issuer evidence.

## 6. Change and configuration control

Use versioned requirements, architecture decisions, BOM, firmware, drivers, models, datasets, build scripts and test results. Preserve historical records. Changes that affect interfaces, safety, performance or compatibility require impact analysis and regression testing.

## 7. Open-source and IP controls

For each dependency record name, version, source, license, modifications, notices, transitive dependencies, security status and distribution obligations. Patent landscaping and freedom-to-operate are separate legal activities; neither is established by ordinary web research.

## 8. Reporting status

Allowed states: PASS, FAIL, NOT RUN, BLOCKED. Do not convert an unexecuted check into PASS. Separate documentation completion from engineering validation, and engineering validation from customer/commercial validation.
