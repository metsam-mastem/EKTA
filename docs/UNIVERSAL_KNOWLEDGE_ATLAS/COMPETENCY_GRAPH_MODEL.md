# Digital Competency Graph — Data Model and Seed Network
## مدل داده و شبکه اولیه شایستگی دیجیتال

**Package:** UKA-DIGITAL-CIVILIZATION-001  
**Status:** PROPOSED — architecture and seed competency network  
**Revision:** 0.2.0  
**Date:** 2026-12-15  
**Parent:** [Digital Competence, ICDL and Global Village Atlas](DIGITAL_CIVILIZATION_ATLAS.md)

## 1. Purpose

Define a practical, evidence-oriented competency graph that connects learning outcomes, prerequisite knowledge, tasks, tools, evidence artifacts, assessment criteria, frameworks and role profiles. This graph is not a copy of ICDL or DigComp. It is an EKTA integration layer that can map to multiple external frameworks while preserving each framework's identifiers, versions and licensing conditions.

## 2. Design principles

1. **Outcome-first:** represent observable performance, not vague topic labels.
2. **Framework-neutral core:** one EKTA competency may map to multiple framework outcomes; external identifiers remain external.
3. **Evidence-bearing:** mastery requires an inspectable artifact or observed task, not only self-report.
4. **Context-sensitive:** proficiency depends on task complexity, autonomy, risk and operating context.
5. **Versioned mappings:** every external crosswalk names framework edition, source version, mapping rationale and review date.
6. **No false equivalence:** module completion, certificate, badge and demonstrated workplace competence are distinct evidence types.
7. **Privacy-preserving:** collect the minimum personal data; support local storage and selective disclosure.
8. **Accessible and resilient:** include assistive technology, low-bandwidth and offline alternatives.

## 3. Graph node types

| Node type | Meaning | Required core attributes |
|---|---|---|
| Competency | Observable capability | ID, label, outcome, scope, status |
| Knowledge item | Concepts required to perform | ID/reference, description |
| Task | Demonstration activity | task statement, context, constraints |
| Evidence artifact | Output or observation | artifact type, provenance, date, integrity |
| Assessment criterion | Rule for judging performance | criterion, rubric, threshold |
| Framework outcome | External learning outcome | framework, version, external ID, text reference |
| Tool / resource | Software, device or reference | identity, version, access constraints |
| Role profile | Job or learner context | role, tasks, risk profile |
| Learning unit | Instructional intervention | outcomes, practice, feedback |
| Risk / safeguard | Potential harm and control | hazard, impact, mitigation |

## 4. Controlled relation vocabulary

Reuse existing EKTA predicates wherever their semantics fit: IS_A, PART_OF, USES, DEPENDS_ON, IMPLEMENTS, EXTENDS, CONTROLS, EXECUTES, OBSERVES, CONNECTS_TO, PRODUCES, VERIFIED_BY, DEFINED_BY, ALTERNATIVE_TO, RELATED_TO, DERIVED_FROM.

The following are **semantic relation proposals**, not approved canonical predicates. Until taxonomy governance accepts them, encode them as relation labels inside this package only:
- PREREQUISITE_OF
- ASSESSED_BY
- DEMONSTRATED_BY
- MAPS_TO_FRAMEWORK_OUTCOME
- APPLIES_IN_ROLE
- MITIGATES_RISK
- TAUGHT_BY
- EVIDENCED_BY

Do not add these to taxonomy/relations.yml without a separate reviewed taxonomy change and migration plan.

## 5. Seed competency network

The following IDs are package-local provisional identifiers, not canonical EKTA concept IDs. They must not be used as EKTA-CON IDs. Promote individual concepts only through canonical record intake and ID allocation.

| Local ID | Competency | Observable outcome | Key prerequisites | Evidence artifact |
|---|---|---|---|---|
| DC-C01 | Device operation | Configure and operate a device for a stated task | Basic interface, accessibility | Configuration/task log |
| DC-C02 | File lifecycle management | Create, name, organize, back up and restore files | DC-C01 | Recoverable project folder |
| DC-C03 | Account and identity hygiene | Configure authentication and recovery safely | DC-C01 | Redacted security checklist |
| DC-C04 | Web navigation and search | Formulate and refine searches across suitable sources | DC-C01, DC-C05 | Search log with query rationale |
| DC-C05 | Information need formulation | Translate a question into answerable information requirements | Reading and domain context | Search brief |
| DC-C06 | Source evaluation | Evaluate authorship, evidence, date, method and incentives | DC-C04, DC-C05 | Source appraisal matrix |
| DC-C07 | Claim verification | Corroborate claims and distinguish fact, inference and uncertainty | DC-C06 | Claim-evidence ledger |
| DC-C08 | Digital communication | Select channels and communicate clearly in context | DC-C01, DC-C03 | Message/task record |
| DC-C09 | Collaborative workflow | Share, version and co-edit work with permissions | DC-C02, DC-C08 | Versioned shared artifact |
| DC-C10 | Document production | Produce structured, accessible documents | DC-C02 | Document plus QA checklist |
| DC-C11 | Spreadsheet modelling | Build formulas, validate inputs and interpret results | DC-C02, numeracy | Auditable workbook |
| DC-C12 | Data literacy | Interpret data, provenance, uncertainty and limitations | DC-C05, numeracy | Data interpretation brief |
| DC-C13 | Data visualization | Select and create a chart suited to the analytical question | DC-C11, DC-C12 | Chart with annotation |
| DC-C14 | Presentation design | Structure information for an audience and purpose | DC-C10, DC-C12 | Presentation and delivery rubric |
| DC-C15 | Privacy and data protection | Identify personal data and apply minimization and lawful handling | DC-C03, DC-C06 | Data-flow/privacy checklist |
| DC-C16 | Cybersecurity practice | Recognize threats and apply basic protective controls | DC-C03, DC-C15 | Threat scenario response |
| DC-C17 | Media literacy | Analyze framing, format, source and distribution context | DC-C06, DC-C07 | Media analysis |
| DC-C18 | Digital citizenship | Participate while respecting rights, responsibilities and inclusion | DC-C08, DC-C15, DC-C17 | Scenario-based assessment |
| DC-C19 | Computational thinking | Decompose problems and express stepwise solutions | Logical reasoning | Flowchart or algorithm trace |
| DC-C20 | Coding and automation | Implement and test a small program or automation | DC-C19, DC-C02 | Versioned code and tests |
| DC-C21 | AI interaction and evaluation | Frame tasks, inspect outputs and verify consequential claims | DC-C05, DC-C06, DC-C07 | AI-use log and verified deliverable |
| DC-C22 | AI data and privacy safety | Avoid exposing sensitive data and assess output risks | DC-C15, DC-C16, DC-C21 | Redacted risk assessment |
| DC-C23 | Cloud and platform literacy | Compare service models, permissions, export and lock-in | DC-C02, DC-C15, DC-C16 | Portability and dependency review |
| DC-C24 | Digital resilience | Back up, restore, export and continue under degraded connectivity | DC-C02, DC-C16, DC-C23 | Restore drill report |
| DC-C25 | Digital commerce operations | Operate a basic digital sales workflow with data/security controls | DC-C08, DC-C11, DC-C15, DC-C16 | Test order-to-fulfilment record |
| DC-C26 | Network and platform literacy | Explain basic connectivity, routing, platform mediation and failure modes | DC-C01, DC-C04 | Network/platform map |

## 6. Prerequisite graph (starter)

~~~mermaid
flowchart TD
  C01[Device operation] --> C02[File lifecycle]
  C01 --> C03[Account hygiene]
  C01 --> C04[Web search]
  C05[Information need] --> C04
  C04 --> C06[Source evaluation]
  C05 --> C06
  C06 --> C07[Claim verification]
  C03 --> C08[Digital communication]
  C02 --> C09[Collaboration]
  C08 --> C09
  C02 --> C10[Documents]
  C02 --> C11[Spreadsheets]
  C11 --> C12[Data literacy]
  C12 --> C13[Visualization]
  C10 --> C14[Presentation]
  C12 --> C14
  C03 --> C15[Privacy]
  C15 --> C16[Cybersecurity]
  C06 --> C17[Media literacy]
  C07 --> C17
  C08 --> C18[Digital citizenship]
  C15 --> C18
  C17 --> C18
  C19[Computational thinking] --> C20[Coding and automation]
  C06 --> C21[AI evaluation]
  C07 --> C21
  C15 --> C22[AI data safety]
  C16 --> C22
  C21 --> C22
  C02 --> C23[Cloud literacy]
  C15 --> C23
  C16 --> C23
  C23 --> C24[Digital resilience]
  C11 --> C25[Digital commerce]
  C15 --> C25
  C16 --> C25
  C04 --> C26[Network literacy]
~~~

This graph is an initial hypothesis. Dependencies must be tested with instructors and learners; alternative entry paths and prior learning should be supported. A prerequisite edge means normally useful before, not an absolute barrier.

## 7. Proficiency model

Use the current target framework's own levels when reporting framework-specific results. For EKTA's internal assessment, record at least these independent dimensions:
- task complexity;
- autonomy / need for guidance;
- consistency and repeatability;
- transfer to a new context;
- risk awareness and safe execution;
- ability to explain decisions and limitations.

Do not convert these dimensions into a single numeric level until a validated rubric exists. DigComp 3.0 has its own revised proficiency-level descriptions; retain them as framework-owned data.

## 8. Assessment protocol

For each competency:
1. State the task and intended outcome.
2. Define allowed tools, constraints, accessibility accommodations and safety boundaries.
3. Capture a baseline or prior-learning declaration.
4. Provide a realistic task and a clean test dataset where possible.
5. Observe process as well as final artifact.
6. Evaluate against explicit criteria.
7. Record feedback, errors and remediation.
8. Re-test with a changed but equivalent scenario.
9. Record assessor, date, rubric version and evidence integrity.
10. Set review/expiry only where the capability is time-sensitive.

Suggested status vocabulary: NOT_ASSESSED, IN_PROGRESS, DEMONSTRATED, NEEDS_REVIEW, EXPIRED, REVOKED. These are package-level proposal labels, not EKTA's canonical concept status values.

## 9. Evidence quality

Evidence strength should be described, not reduced to a misleading universal score:
- E0 — no evidence / self-assertion only;
- E1 — knowledge check or guided demonstration;
- E2 — independently completed task with artifact;
- E3 — repeated performance across varied scenarios;
- E4 — reviewed performance in a real operational context.

E-levels are proposed evidence descriptors, not certification grades. A high evidence level in one task does not imply competence in an entire domain.

## 10. Interoperability and data portability

Candidate export targets:
- CSV for simple reporting;
- JSON-LD for linked competency records;
- Open Badges-compatible credentials where issuer and assessment conditions are met;
- xAPI statements for learning activity records where privacy and governance permit.

Do not claim conformance until the exact specification, profile, issuer rules and validation tests have been implemented.

## 11. Privacy and security constraints

- Keep personal identifiers out of public evidence artifacts.
- Separate learner identity from competency/evidence records using controlled references.
- Provide local-first storage and export/delete controls.
- Avoid collecting raw keystrokes, private messages or unrelated behavioral telemetry.
- Use role-based access and explicit consent for sharing.
- Define retention periods and revocation behavior.
- Do not infer sensitive traits from performance data.

## 12. Acceptance criteria

- Each competency has an observable outcome and at least one valid task.
- Every prerequisite edge has a rationale and can be overridden by prior-learning evidence.
- Every framework mapping stores framework edition and external identifier.
- Assessment criteria are explicit and repeatable.
- Artifacts have provenance and privacy classification.
- The model distinguishes self-report, knowledge test, observed task and real-world performance.
- No local provisional identifier collides with or impersonates an EKTA canonical ID.
- No new global relation predicate is introduced without governance approval.

## 13. Implementation status

- Graph model: PROPOSED.
- Seed competencies: 26 drafted.
- Dependency hypotheses: drafted; not empirically validated.
- DigComp 3.0 outcome-level mapping: NOT RUN.
- ICDL syllabus-level mapping: NOT RUN.
- Assessment rubric validation: NOT RUN.
- JSON-LD / Open Badges / xAPI conformance: NOT RUN.
- Runtime integration: NOT RUN.
