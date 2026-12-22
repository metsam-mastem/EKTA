# EKTA Invention Factory

**Project ID:** EKTA-IF-001  
**Subsystem ID:** EKTA-IF-001  
**Version:** 0.1.0  
**Status:** PROPOSED / documentation and registry foundation  
**Parent:** EKTA — Engineering Knowledge & Techniques Atlas

## Mission

Turn EKTA's evidence-backed discovery lifecycle into a reusable, open, extensible invention-development environment. It connects research, source-code archaeology, prior-art review, system architecture, experiments, prototypes, verification, productization and reusable knowledge.

The Invention Factory is an EKTA product family, not a second knowledge base. Canonical concepts, stable IDs, taxonomy, evidence and decisions remain governed by EKTA's existing registries and Git-native source of truth.

## Product promise

**Discover → Explain → Connect → Design → Experiment → Verify → Productize → Learn**

The platform manages a portfolio of related products and workbenches:

1. **Discovery Observatory** — research intake, source assessment, technology scouting and opportunity detection.
2. **Evidence & Provenance Registry** — source snapshots/metadata, claim-to-evidence links, license and version tracking.
3. **Invention Portfolio** — product concepts, requirements, maturity, dependencies, risks and stage gates.
4. **Hardware Compiler Workbench** — structured system intent and typed engineering representations, with human-reviewed exports.
5. **PHYSICS-CORE** — hybrid analog/digital, signal-processing and edge-intelligence experiments.
6. **FIELDWEAVE** — distributed sensing and robotic inspection architecture.
7. **ZERO-BATTERY** — energy-harvesting and battery-free sensing experiments.
8. **VINE / Inspection Robotics** — soft/growing robot research and constrained inspection prototypes.
9. **MODUVERSE** — modular, reconfigurable and self-assembling systems research.
10. **SWARM / Active Matter** — collective behavior and micro-agent experiments.
11. **PHOTONIC / ACOUSTIC / ARTIFICIAL-MUSCLE tracks** — frontier technology scouting, kept as research tracks until feasibility is demonstrated.
12. **Prototype & Validation Lab** — experiment plans, measurement records, test results, deviations and reproducibility.

These are portfolio workstreams, not claims that finished products or validated prototypes already exist.

## Non-negotiable invariants

- Preserve all existing EKTA files, IDs, schemas, history, workbenches and open pull requests.
- Extend existing Discovery, Encyclopedia, Decision Lab and Execution Lab lifecycle; do not create a parallel canonical knowledge store.
- Reuse EKTA taxonomy, relation vocabulary, evidence/provenance conventions and document lifecycle.
- Keep source facts, engineering inferences and invention proposals explicitly distinct.
- A citation is not proof that a repository was built, tested, maintained or is safe to reuse.
- No third-party source code, CAD, PCB, datasets, model weights or media are copied into EKTA without license and provenance review.
- No hardware actuation, external network action, publishing, merge or destructive operation is autonomous by default.
- All hardware designs require appropriate electrical, thermal, mechanical, RF, chemical and operational safety review before physical use.
- Tests and experiments that have not been run are marked `NOT RUN`; no fabricated measurements or benchmarks.

## Integration with EKTA

| Existing EKTA capability | Invention Factory responsibility |
|---|---|
| Discovery | Research questions, candidate technologies, source assessments |
| Encyclopedia / EID | Canonical concepts and implementations; no duplicate identity system |
| Knowledge graph / UMSF | Typed relationships among technologies, products, components and evidence |
| Decision Lab / ADR | Trade-offs, feasibility decisions, stage-gate decisions |
| Execution Lab / HES | Hardware experiments, board records, BOMs, measurement evidence |
| EKTA Studio / orchestration | Human-reviewed workflows and adapter-driven tool use |
| UPDS / document lifecycle | Controlled documents, revisions, traceability and handoff |
| EKTA World | Optional navigable projection of approved portfolio records |

## Canonical status vocabulary

Use existing EKTA status conventions where available. For portfolio records, distinguish at minimum:

- `DISCOVERED` — candidate identified; not yet deeply assessed.
- `RESEARCHED` — primary sources and technical basis reviewed.
- `PROPOSED` — architecture or product hypothesis recorded.
- `IMPLEMENTED` — code/design artifact exists in the repository.
- `EXPERIMENTED` — a defined experiment was physically or computationally run.
- `VALIDATED` — acceptance criteria passed with retained evidence.
- `BLOCKED`, `NOT_RUN`, `SUPERSEDED` — explicit non-success states.

A product can have different maturity states for its software, electronics, mechanics, safety case and field validation. Never collapse them into one optimistic badge.

## Current implementation boundary

Implemented and merged: subsystem charter, portfolio, 12-record catalog, JSON Schema, read-only portfolio explorer (`/inventions`), schema-validated catalog API (`/api/v1/inventions/catalog`) and navigation integration. The next evidence-registry slice adds pinned primary-source records, claim records that reuse EKTA's canonical claim schema, a source-record schema, and read-only source/claim APIs. These are repository-backed projections; Git remains canonical.

Not implemented or claimed: autonomous agent execution, scheduler, simulation engine, PCB generator, fabrication-ready hardware compiler, physical prototypes or independent hardware validation. Source metadata review does not equal reproduction or approval to reuse upstream assets.

The Invention Factory explorer and catalog API passed the merged PR #84 CI run. The source/claim registry slice is under review and must pass its own CI before being called integrated.

## Advanced Discovery & Opportunity Radar

The deterministic local triage utility ranks explicitly scored opportunity candidates and exposes evidence, license, time and cost penalties. It does not claim novelty or feasibility. See [Advanced Discovery](ADVANCED_DISCOVERY/README.md), the [intake schema](../../schemas/opportunity-intake.schema.json) and [example intake](../../data/inventions/opportunities.example.json).

## PowerBox P30 — Portable Charging Station\n\nThe modular portable charging station product record, mechanical/electrical design, preliminary BOM, verification plan, source register and CAD/SVG assets are maintained in [PowerBox P30](products/powerbox-p30/README.md). Its status remains PROPOSED; no physical prototype or safety validation is claimed.\n\n## Capability Discovery & Engineering Opportunity Portfolio

For the ten-opportunity portfolio, canonical owner crosswalk, bounded MVP backlog and staged acceptance plan, see [Capability Discovery](CAPABILITY_DISCOVERY/README.md). The package extends existing owners and does not introduce parallel registries or runtimes.

## Navigation

- [Architecture](ARCHITECTURE.md)
- [Product portfolio](PRODUCT_PORTFOLIO.md)
- [Discovery register](DISCOVERY_REGISTER.md)
- [Primary source audit 001](SOURCE_AUDIT_001.md)
- [Pinned source registry](../../data/inventions/source-register.json)
- [Claim registry](../../data/inventions/claim-register.json)
- [Mission 001 research report](RESEARCH_REPORT_001.md)
- [Experiments and validation](EXPERIMENTS_AND_VALIDATION.md)
- [Open-source and provenance policy](OPEN_SOURCE_AND_PROVENANCE.md)
- [Roadmap](ROADMAP.md)
- [Machine-readable catalog](../../data/inventions/catalog.json)
- [Record schema](../../schemas/invention-record.schema.json)
