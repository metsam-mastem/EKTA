# Architecture and Canonical Owner Crosswalk

**Package:** EKTA-IF-CD-001  
**Status:** RESEARCHED at documentation level; runtime integration NOT RUN.

## 1. Logical flow

```text
Problem / Opportunity Intake
          |
          v
Discovery + Source / Claim Evidence
          |
          v
Canonical Knowledge / Typed Graph
          |
          v
Capability Resolution (EEE / YEE)
          |
          v
decision-lab/ (Decision Lab) + Preflight Assessment
          |
          v
Human-approved Execution / Experiment
          |
          v
Verification + UPDS / UCM Continuity
          |
          v
Portfolio / Commercialization
```

This is a logical composition of existing owners. It is not a claim that one end-to-end runtime currently executes this flow.

## 2. Opportunity-to-owner mapping

| Opportunity | Canonical owner | Reuse contract | Candidate gap to verify |
|---|---|---|---|
| Capability Compiler | PROMETHEUS, EEE, YEE Capability Genome Builder, EKTA Studio | Revision-bound capability projection; existing tool and agent contracts | Problem-to-capability resolver and deterministic plan output |
| Knowledge Discovery Intelligence | Discovery, Knowledge Intelligence, Invention Factory | Existing source/claim/evidence and graph conventions | Reproducible cross-domain case workflow |
| RE-NODE | HES, EID, Orchestration Atlas | Hardware identity, safety, resource inventory and measurement evidence | Unified per-device capability assessment profile |
| Failure-to-Asset | UPDS, UCM, Invention Factory experiments | Existing lifecycle, memory and evidence references | Retest-gated lesson promotion and cross-project trace |
| Engineering Preflight | decision-lab/ (Decision Lab), EEE, Execution Environment | Existing ADR, tool inventory, compatibility and CI evidence | Read-only target feasibility report and criterion states |
| Polyglot Optimizer | Software Engineering Atlas, decision-lab/ (Decision Lab) | Language/runtime knowledge and explicit ADR | Repeatable weighted comparison with sensitivity analysis |
| Verifiable Engineering Memory | UCM, UPDS, Git and evidence registries | Canonical memory and provenance; derived projections rebuildable | Unified revision-to-run-to-evidence trace |
| Capability Marketplace | Commercialization, AI Business Ecosystem, EEE | Service catalogue, business evidence and capability references | Capability-backed service package and delivery costing |
| Autonomous Engineering Lab | Invention Factory, Execution Lab, VES/MUA, HES | Experiment protocol, simulation, safety and measurement evidence | Reproducibility manifest and human approval boundary |
| Digital Twin of Capability | VES/MUA, EEE, HES, EKTA Studio | Typed models and revision-bound asset identities | One conformance-tested cross-domain capability model |

## 3. Data ownership

| Data | Canonical authority | Derived outputs |
|---|---|---|
| Concepts, methods, standards and taxonomy | EKTA taxonomy and Encyclopedia | Search index, graph projections |
| Sources and claims | Invention Factory source/claim registries and evidence contracts | Citation views, claim maps |
| Skills and capabilities | EEE / existing capability records | YEE genome projection |
| Project, decision and document lifecycle | UPDS / PMCS and decision-lab/ (Decision Lab) | Dashboards and reports |
| Memory and continuity | UCM + governed project records | Summaries, embeddings and caches |
| Experiments and measurements | Invention Factory / Execution Lab / HES records | Plots and analysis projections |
| Hardware resources | HES and existing resource inventory | Scheduler views and compatibility reports |
| Commercial offers and customer evidence | Commercialization workstream | Pricing and pipeline dashboards |

No new canonical registry is authorized by this package.

## 4. Interface principles

- Use stable EKTA IDs and existing relation predicates.
- Use explicit schema versions and source revisions.
- Keep source observations, inferences, recommendations and decisions as distinct record types.
- Preserve unknown values as unknown; never silently fill them with estimates.
- Treat generated graphs, vectors, reports and dashboards as rebuildable projections.
- Require explicit permissions for filesystem, network, Git write, external service and physical-device operations.
- Require human approval for consequential execution and promotion.
- Record tool identity, version, configuration, input digest, output digest and execution state where applicable.

## 5. Failure and uncertainty model

A workflow must distinguish:
- invalid input;
- missing source/evidence;
- unresolved identity;
- incompatible dependency;
- unsupported target;
- insufficient resources;
- failed test;
- inconclusive test;
- blocked approval;
- external service unavailable.

A failed or inconclusive result is retained as evidence and must not be rewritten as a successful recommendation.

## 6. Security and safety boundary

- External repositories, documents, datasets, model outputs and CAD/firmware inputs are untrusted.
- Tool adapters declare permissions, network needs, filesystem scope, resource bounds and failure behavior.
- Research and planning are read-only by default.
- Git writes occur only on approved feature branches; merges remain owner-controlled.
- No AI-generated design is fabrication-ready by default.
- Hardware testing requires an appropriate hazard analysis, safe fixture and human operator approval.
- No autonomous actuation, procurement, payment or publication is introduced.

## 7. Relationship to concurrent work

This package does not replace or absorb:
- PR #331 Applied Systems Engineering Atlas;
- PR #332 Applied Systems Studio commercialization workstream;
- existing PROMETHEUS, Invention Factory, HES, EEE, UCM or EKTA Studio work.

Those contributions remain independently reviewable. The crosswalk references their intended domains but does not claim their PRs are merged or validated.
