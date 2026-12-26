# AERIS Specialist Team Operating Model

**Document ID:** AERIS-TEAM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — role allocation, not runtime activation

## 1. Team model

This operating model reuses EKTA's registered specialist profiles. It does not claim that independent human engineers have been hired or that autonomous agents are running. The profiles are currently registered/planning assets; execution availability must be proven separately.

The session orchestration host coordinates work packages, resolves scope and synthesizes evidence. It does not replace independent assurance or repository-owner authority.

## 2. Core role allocation

| Role | Existing profile | Accountability | Required deliverable |
|---|---|---|---|
| Chief Systems Architect | `ekta.orchestrator` | Architecture coherence, interfaces and dependency control | Architecture baseline and ADR |
| Research & Standards Engineer | `ekta.research` | Primary-source research and claim provenance | Source register |
| Systems Engineer | `ekta.engineering` | Requirements, trade studies and system decomposition | Requirements and traceability matrix |
| Software Developer | `ekta.developer` | Bounded implementation and tests | Patch and test evidence |
| Independent Technical Reviewer | `ekta.reviewer` | Defect detection and design challenge | Independent review report |
| Verification & Validation Engineer | `ekta.validation` | Test design, execution and evidence adjudication | V&V report |
| Software Assurance / Security Engineer | `ekta.security` | Threat model, permissions and assurance controls | Security assessment |
| Knowledge Architect | `ekta.knowledge` | Canonical identifiers, graph and taxonomy consistency | Knowledge crosswalk |
| Data Quality Engineer | `ekta.data` | Data integrity, provenance and quality | Data quality report |
| Reliability / Operations Engineer | `ekta.operations` | CI, recovery, monitoring, resource and release operations | Operations readiness report |
| Technical Documentation Engineer | `ekta.documentation` | Technical records and controlled documentation | Documentation set |

## 3. Specialist responsibility overlays

These are competencies assigned to the core roles, not duplicate agent identities:
- reliability engineering and fault analysis;
- configuration and release management;
- performance and capacity engineering;
- API/schema and contract engineering;
- platform and compatibility engineering;
- software supply-chain assurance;
- scientific reproducibility;
- human factors and accessibility.

## 4. Decision rights

- Architect: proposes architecture; cannot self-approve security or assurance findings.
- Developer: implements approved work; cannot mark own implementation independently verified.
- Reviewer: may reject a change and raise blocking findings.
- Security/Assurance: may block execution or release for unresolved high-severity risk.
- V&V: assigns evidence status only for exact tested revisions and environments.
- Operations: controls release readiness and recovery evidence.
- Repository owner: retains final authority over protected-branch changes, merges, publication and deployment.

## 5. Work-package contract

Every assignment must contain:
- task ID and objective;
- non-goals and allowed paths;
- repository and exact base SHA;
- source/evidence references;
- requirement and risk IDs;
- acceptance criteria;
- dependencies and conflict domain;
- required capabilities and approvals;
- expected artifacts and evidence;
- time, step and resource budgets;
- reviewer and acceptance owner.

## 6. Parallel execution

Parallelize read-only research, independent review and disjoint test design. Serialize writes to shared schemas, registries, canonical documentation and runtime modules. One integration owner coordinates each shared-path change. Recheck base SHA and changed paths before any write.

## 7. Conflict resolution

Resolve disagreements in this order:
1. applicable law, safety and security constraints;
2. repository governance and canonical schemas;
3. approved architecture decisions;
4. verified implementation and reproducible test evidence;
5. primary standards and peer-reviewed research;
6. reasoned engineering judgment.

Unresolved conflicts remain explicitly BLOCKED. Consensus is not a substitute for evidence.
