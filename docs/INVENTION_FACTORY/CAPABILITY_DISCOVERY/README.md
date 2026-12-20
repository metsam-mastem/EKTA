# Capability Discovery & Engineering Opportunity Portfolio

**Program ID:** EKTA-IF-CD-001  
**Project ID:** EKTA-IF-CD-001  
**Version:** 0.1.0  
**Status:** PROPOSED — portfolio and architecture baseline  
**Parent:** EKTA Invention Factory  
**Created:** 2026-12-19

## Purpose

This package captures ten opportunity concepts developed from the current EKTA discovery discussion and routes each to its existing canonical owner. It is a portfolio and integration layer, not a new knowledge graph, capability registry, memory system, agent runtime, orchestration engine, simulation platform or commercial marketplace implementation.

The objective is to convert broad ideas into independently testable engineering opportunities, then select small vertical slices using evidence, cost, risk and commercial value.

## Governing rule

**Reuse existing EKTA owners first. Add a new schema, service, registry or runtime only after a code-level gap audit demonstrates that the existing owner cannot satisfy a concrete requirement.**

## Opportunity set

| ID | Opportunity | Primary canonical owner | Initial deliverable | Current maturity |
|---|---|---|---|---|
| IF-CAP-001 | Capability Compiler | PROMETHEUS + EEE + EKTA Studio | Read-only problem-to-capability plan | PROPOSED |
| IF-KDI-001 | Knowledge Discovery Intelligence | Discovery + Knowledge Intelligence + Invention Factory | Evidence-linked technology map for one case | PROPOSED |
| IF-RND-001 | RE-NODE Hardware Reuse | HES + Orchestration Atlas + Invention Factory | Hardware capability assessment record and node profile | PROPOSED |
| IF-F2A-001 | Failure-to-Asset | UPDS + UCM + Invention Factory experiments | Failure/lesson record linked to source revision and evidence | PROPOSED |
| IF-PFL-001 | Engineering Preflight | Decision Lab + EEE + Execution Environment | Pre-execution feasibility report for one target | PROPOSED |
| IF-POL-001 | Polyglot Engineering Optimizer | Software Engineering Atlas + Decision Lab | Subsystem-level language decision record | PROPOSED |
| IF-VME-001 | Verifiable Engineering Memory | UCM + UPDS + source/evidence registries | Revision-bound memory/evidence crosswalk | PROPOSED |
| IF-MKT-001 | Capability Marketplace | Commercialization + AI Business Ecosystem + EEE | Service/capability offer catalogue and one paid-pilot hypothesis | PROPOSED |
| IF-AEL-001 | Autonomous Engineering Lab | Invention Factory + Execution Lab + VES/MUA | Human-approved experiment design and result package | PROPOSED |
| IF-DTC-001 | Digital Twin of Capability | VES + MUA + EEE + EKTA Studio | Typed model for one software/hardware capability | PROPOSED |

The machine-readable records live in [the canonical Invention Factory catalog](../../../data/inventions/catalog.json). This document is a human-readable portfolio view; it does not create a second canonical record store.

## Architecture boundaries

- **Knowledge identity and graph:** existing EKTA taxonomy, concept IDs, relation vocabulary and graph services.
- **Capability composition:** EEE and the existing YEE Capability Genome Builder; PROMETHEUS owns the integration crosswalk and gap decision.
- **Source and claim evidence:** existing Invention Factory source/claim registries and EKTA evidence conventions.
- **Memory and continuity:** UCM and UPDS; no second memory registry.
- **Planning and decisions:** Decision Lab and ADRs.
- **Execution and experiments:** Execution Lab, Invention Factory experiment records, HES and existing tool adapters.
- **Agents and tools:** EKTA Studio, Agent Ecosystem and Plugin Orchestration.
- **Hardware resources:** HES and Orchestration Atlas resource plane.
- **Commercial offers:** Commercialization and AI Business Ecosystem.
- **Indexes, vectors, dashboards and digital-twin projections:** derived and rebuildable from canonical Git records.

## Evidence and maturity

Every opportunity starts as a hypothesis. A repository link, paper, design sketch or generated plan does not establish feasibility, novelty, safety, implementation or market demand.

Use the existing EKTA lifecycle vocabulary. At minimum, keep these distinctions visible:

- `DISCOVERED`: candidate captured.
- `RESEARCHED`: primary sources and existing EKTA assets inspected.
- `PROPOSED`: bounded architecture and hypothesis recorded.
- `IMPLEMENTED`: an artifact or code path exists.
- `EXPERIMENTED`: a declared experiment was run and its data retained.
- `VALIDATED`: stated acceptance criteria passed with evidence.
- `NOT_RUN`, `BLOCKED`, `SUPERSEDED`: explicit non-success states.

Current portfolio records are `PROPOSED` with `UNVERIFIED_LEADS`; no new external source review, benchmark, physical experiment, market validation or production deployment is claimed by this package.

## Delivery policy

1. Preserve existing open PRs and workstreams.
2. Work on isolated feature branches and submit reviewable PRs.
3. Select one vertical slice at a time; the ten records are not ten simultaneous implementation commitments.
4. Require acceptance criteria, risk analysis, test plan and rollback/preservation checks.
5. No autonomous repository merge, external publication, procurement, payment, hardware actuation or destructive operation.
6. Hardware experiments require appropriate electrical, thermal, mechanical, RF, battery and operational safety review.
7. Commercial claims require customer evidence; patentability and freedom-to-operate require separate professional review.

## Navigation

- [Opportunity portfolio and implementation backlog](OPPORTUNITY_BACKLOG.md)
- [Architecture and owner crosswalk](ARCHITECTURE_AND_CROSSWALK.md)
- [Delivery plan and acceptance gates](DELIVERY_PLAN.md)
- [Invention Factory catalog](../../../data/inventions/catalog.json)
- [PROMETHEUS integration crosswalk](../../UNIVERSAL_INTELLIGENCE_EVOLUTION/INTEGRATION_CROSSWALK.md)
- [Invention Factory architecture](../ARCHITECTURE.md)
