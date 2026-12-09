# YEKSOO Engineering Enablement — Architecture
**Document ID:** YEE-ARC-0001 · **Version:** 0.1.0 · **Status:** PROPOSED TARGET ARCHITECTURE

## Position
YEKSOO is a cross-cutting control and enablement layer over EKTA's existing knowledge and project subsystems. It coordinates capabilities through contracts and evidence; it is not a second source of canonical engineering knowledge.

## Logical planes
| Plane | Responsibility | Components |
|---|---|---|
| Experience | Human interaction and operational visibility | Existing EKTA Studio, web, CLI, API |
| Control | Identity, policy, approvals, workflow state and audit | Capability registry, policy evaluator, approval gate, job ledger |
| Knowledge | Canonical engineering data and evidence | EKTA knowledge core, taxonomy, source/evidence and traceability |
| Integration | Project/tool interoperability | Adapter SDK, manifests, compatibility checks, federation contracts |
| Execution | Bounded and isolated work | Existing runtime, CI workers, future execution workers |
| Assurance | Validation, security, recovery and release evidence | Schemas, validators, tests, SBOM, backup/restore and CI |

## Control flow
```mermaid
flowchart TB
 U[Maintainer / Researcher / Engineer / Operator] --> UX[EKTA Studio / CLI / API]
 UX --> REG[Capability Registry]
 UX --> CORE[EKTA Knowledge Core]
 UX --> UPDS[UPDS Project Records]
 REG --> POLICY[Policy + Approval Gate]
 POLICY --> ORCH[Workflow Planner]
 ORCH --> LEDGER[Job Ledger + Audit]
 LEDGER --> ADAPTER[Versioned Project / Tool Adapters]
 ADAPTER --> WORKER[Isolated Workers / CI]
 WORKER --> EVIDENCE[Evidence + Traceability]
 EVIDENCE --> CORE
 EVIDENCE --> UPDS
 QUALITY[Validation / Security / Recovery Gates] --> REG
 QUALITY --> ORCH
 QUALITY --> EVIDENCE
```

## Control spine
`Identity → Capability Contract → Policy Evaluation → Approval → Preview/Execution → Evidence → Audit → Review`. Planning and execution are separate. A plan is not a run; a run is not proof of correctness; a passing test is not product acceptance.

## Canonical ownership
Engineering concepts/methods/standards/taxonomy: EKTA Knowledge Core. Project charters/requirements/ADRs/risks/change/baselines/handoffs: UPDS. Claim/evidence/traceability semantics: existing EKTA contracts. Workbench UI: EKTA Studio/runtime. Ecosystem topology: EKTA Universe. Tool-specific configuration/execution: external project behind adapter. Capability crosswalk and policy: YEKSOO.

## Deployment
Repository-native baseline: Git canonical, YAML/JSON/Markdown, Python validators, no database/hosted service. Optional local workbench uses existing API/UI and rebuildable indexes after profiling. Optional distributed operation requires accepted threat model, operational need, tenancy and recovery objectives.

## Modules
Registry; repository intelligence; ingestion; retrieval adapters; orchestration; federation; assurance; workbench integration. A failed adapter must not corrupt canonical records; failed indexes must rebuild from Git; failed workflows retain run records and partial evidence; remote outage must not prevent repository-only operation.

## ADR topics
ADR-YEE-0001 capability registry; -0002 repository intelligence/coverage denominator; -0003 ingestion/rights review; -0004 worker isolation/approval; -0005 federation identity/tenant boundary; -0006 storage/index strategy; -0007 release/license/commercial distribution. These are decision topics, not accepted decisions.
