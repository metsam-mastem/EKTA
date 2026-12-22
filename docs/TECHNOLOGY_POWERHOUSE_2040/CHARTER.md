# TP2040 — Program Charter and Requirements

**Document ID:** EKTA-TP2040-CH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Problem statement

High-ambition technology initiatives fail when scope expands faster than validated capability, when research is disconnected from customer demand, when capital-intensive infrastructure is attempted before process maturity, or when organizational structures duplicate existing systems.

TP2040 establishes a controlled path from technology landscape research to a narrow product, repeatable engineering, commercial proof and carefully staged capability expansion.

## 2. Mission and measurable objectives

The program shall:

- Map relevant global technology systems and their value chains.
- Identify capability gaps against selected target markets.
- Select an initial product based on customer pain, feasibility, differentiation, cost and time-to-evidence.
- Establish reproducible design, test and evidence practices.
- Build a prototype using available resources before committing to custom silicon or industrial facilities.
- Demonstrate a credible route to customer adoption and positive contribution economics.
- Expand only when prior stage gates are satisfied.

## 3. Requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| TP-REQ-001 | Every strategic claim shall have a traceable source or be marked as a hypothesis. | Claim/source ledger |
| TP-REQ-002 | Every product candidate shall identify target user, job-to-be-done, alternative and measurable value. | Product brief and interview evidence |
| TP-REQ-003 | The first product shall be testable without custom silicon or a new fab. | Prototype plan and dependency review |
| TP-REQ-004 | Product architecture shall reuse existing EKTA subsystem contracts. | Integration crosswalk |
| TP-REQ-005 | Performance claims shall include workload, hardware, software version, method and raw results. | Reproducible benchmark record |
| TP-REQ-006 | Cost claims shall include BOM, labor assumptions, hosting, support, logistics, taxes and warranty where applicable. | Cost model |
| TP-REQ-007 | External tools and open-source components shall undergo license, security and maintenance review. | Dependency register |
| TP-REQ-008 | Physical equipment access shall be gated by safety, authorization and calibration controls. | UEIL/HES safety and test evidence |
| TP-REQ-009 | No stage may advance solely on document completion or activity counts. | Stage-gate decision record |
| TP-REQ-010 | No production, certification, IP ownership or market leadership claim without corresponding evidence. | Independent review |
| TP-REQ-011 | ACNF and Hybrid Fabric Lab remain independent projects. | Explicit ownership and interface decision |
| TP-REQ-012 | Changes to canonical taxonomy, IDs or schemas require their normal review process. | Approved change record |

## 4. Non-functional requirements

- **Reproducibility:** preserve inputs, configurations, tool versions, test scripts and outputs.
- **Portability:** prefer open interfaces and replaceable adapters.
- **Security:** least privilege, signed artifacts where feasible, dependency scanning and threat modeling.
- **Safety:** separate planning from authorization and actuation; fail safe.
- **Maintainability:** modular components, versioned interfaces and documented deprecation.
- **Economic discipline:** stage investment; calculate total cost of ownership and downside exposure.
- **Interoperability:** document interfaces and avoid unnecessary proprietary lock-in.
- **Evidence quality:** distinguish vendor statements, independent measurements and hypotheses.

## 5. Initial target market hypotheses

Candidate markets for discovery, not validated demand:

1. Small engineering teams needing local-first heterogeneous compute orchestration.
2. Industrial integrators needing edge inference and hardware abstraction.
3. Robotics and machine-vision developers needing reproducible edge compute deployments.
4. Labs and education providers needing low-cost compute/FPGA prototyping workflows.
5. System integrators needing benchmarking, deployment and lifecycle tooling across mixed hardware.

Each candidate must be compared using the same interview and scoring method. No market is selected until evidence is collected.

## 6. Success measures

Early measures: qualified interviews, repeated pain signals, prototype completion, reproducible benchmark coverage, willingness-to-pay evidence, pilot conversion, gross margin estimate, support burden and delivery cycle time.

Longer-term measures: recurring revenue, retention, gross margin, product reliability, ecosystem adoption, IP utilization, supply-chain resilience and share of revenue from differentiated products.

## 7. Constraints

- No unapproved paid API, cloud, equipment, hiring, purchase or deployment.
- No assumption that the user's current devices can run industrial EDA, large model training or advanced physical simulation.
- No fab construction or custom silicon tape-out in the initial program.
- No copying proprietary vendor material or code.
- No merge of this PR without owner review and authorization.

## 8. Acceptance

The charter is accepted as a proposed program baseline only after maintainer review. Product selection, budget authorization, legal entity formation, hiring and external commitments require separate decisions.
