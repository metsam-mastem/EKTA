# IBDSA Architecture

## 1. Architectural position

IBDSA is a domain module in EKTA's existing Modular Monolith. It consumes shared platform capabilities through documented contracts. It does not introduce microservices by default.

## 2. Bounded contexts

| Context | Responsibility | Primary outputs |
|---|---|---|
| Identity Assurance | Identity proofing, credentials, authentication, authorization, lifecycle | Assurance decision record |
| Biometric Processing | Sensor input validation, quality, feature extraction, matching evaluation, liveness research | Technical measurement record |
| Forensic Evidence | Evidence intake, preservation, examination, provenance, chain of custody | Evidence record |
| Cognitive & Human Factors | Validated assessments, usability, workload, decision bias | Assessment and usability report |
| Defensive Security | Threat modeling, access telemetry, anomaly triage, incident lifecycle, resilience | Security finding and response record |
| Creative & Visualization | Educational diagrams, forensic illustration, signal and morphology visualization | Attributed visual artifact |
| Evaluation & Governance | Dataset governance, benchmark design, bias/error analysis, safety review | Validation report and risk register |

## 3. Shared platform interfaces

- Canonical identity and stable IDs: EKTA identity/provenance contracts.
- Knowledge: canonical taxonomy, concept records, typed knowledge graph and relationship map.
- Evidence: source records, citations, immutable provenance and chain-of-custody references.
- Retrieval: existing EKTA lexical/semantic search interfaces; do not create a second index.
- Execution: existing Execution Lab approval and audit model.
- Decisions: existing Decision Lab with explicit uncertainty and human authorization.
- Runtime: existing API and modular package boundaries.

## 4. Data flow

1. Intake validates source, authority, consent/legal basis, purpose, format, size, and malware risk.
2. Staging stores raw evidence separately from canonical knowledge.
3. Quality checks assess completeness, sensor quality, provenance, and contamination.
4. Processing runs only an approved, versioned method in an isolated workspace.
5. Evaluation records metrics, uncertainty, limitations, and applicable population/dataset constraints.
6. Human review approves any consequential interpretation.
7. Approved knowledge is linked into EKTA with provenance; raw biometric material remains segregated and retention-limited.
8. Audit records actor, purpose, method/version, approvals, access, export, retention, and deletion.

## 5. Data classification

| Class | Examples | Default handling |
|---|---|---|
| Public reference | Standards, papers, public manuals | Cite and version |
| Synthetic test data | Generated fingerprints/face-like patterns, simulated events | Prefer for development; label synthetic |
| Non-sensitive telemetry | Aggregated system health | Minimize and aggregate |
| Personal data | Account and access records | Purpose-limited, access-controlled |
| Biometric data | Fingerprint, face template, iris, voiceprint, gait | Highest sensitivity; segregated, encrypted, short retention |
| Forensic evidence | Original files, exhibits, acquisition images | Preserve integrity and chain of custody |

Do not place raw biometric samples or identity documents in ordinary Git history, public issues, model prompts, or general-purpose datasets.

## 6. Reliability and evaluation

For biometric verification, report false match and false non-match behavior, threshold, operating point, calibration, sample size, confidence intervals, sensor conditions, demographic/domain limitations where lawful, and attack testing. Distinguish verification (1:1) from identification (1:N). A similarity score is not a probability of identity unless calibrated and validated for the intended setting.

For anomaly detection, report precision, recall, false-positive burden, detection latency, drift, alert explainability, and analyst override. An alert is a lead for review, not proof of malicious intent.

## 7. Deployment profiles

- Local-first lab: synthetic data, offline processing, no external upload.
- Research environment: approved datasets, reproducible pipelines, restricted access.
- Controlled enterprise integration: explicit legal basis, privacy review, security assessment, human review and audit.
- Production use: blocked until threat model, privacy impact assessment, independent validation, incident plan, retention controls, accessibility and operational monitoring are complete.

## 8. Failure modes

Sensor spoofing, poor capture quality, domain shift, demographic performance variation, template leakage, model inversion, replay, deepfake injection, insider misuse, false positives, evidence contamination, overclaiming, and unlogged access must be explicitly tested and documented.
