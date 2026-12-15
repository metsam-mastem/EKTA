# Universal Intelligence Evolution — Integration Crosswalk

**Status:** RESEARCHED — initial document-level mapping; code-level completeness audit remains open.  
**Rule:** Reuse the current owner before proposing a new subsystem.

## Capability-to-owner mapping

| Proposed capability | Existing EKTA owner / evidence | Integration direction | New work only if a verified gap remains |
|---|---|---|---|
| Universal knowledge ontology | `taxonomy/`, `encyclopedia/`, `docs/UNIFIED_ARCHITECTURE.md`, `docs/REPOSITORY_INTEGRATION_MAP.yml` | Extend crosswalks and coverage reports; preserve orthogonal axes and stable IDs | Explicit cross-domain concept/skill/tool capability links |
| Knowledge compiler | Discovery lifecycle, source/claim/evidence records, JSON schemas, validators, CI | Compose existing intake → normalize → classify → validate → review pipeline | Versioned compiler manifest and one end-to-end tested vertical slice |
| Skill Genome | EEE / capability engineering, capability continuity resolver, workstream registry, execution assets | Represent skills as compositions referencing canonical concepts, methods, tools and assessment evidence | A non-duplicating skill composition schema and evaluator |
| Intelligence Council | EKTA Studio, Agent Ecosystem, Plugin Orchestration, Knowledge Intelligence | Role separation and routing over existing contracts; no second agent or plugin registry | Evidence-bounded orchestration adapter and independent reviewer/tester contracts |
| RAG and grounded reasoning | Knowledge Intelligence architecture, local search, typed graph, selected MCP implementation | Improve coverage, provenance, abstention and benchmarked retrieval | Generalized runtime only after gap and performance validation |
| Discovery and invention | Invention Factory, Advanced Discovery & Opportunity Radar, Decision Lab | Extend the existing invention lifecycle and portfolio | Hypothesis/experiment evidence integration where absent |
| World Model / Simulation | Existing simulation, VES, MUA, electronics/mechanical/control and experiment workstreams | Domain adapters with pinned inputs, environment, seed, tolerance and outputs | Shared experiment manifest and reproducibility conformance |
| Memory / provenance | Git history, source registry, evidence contracts, UPDS continuity | Treat canonical records as durable memory; derived indexes remain rebuildable | Typed links from run/decision/experiment to exact source revision |
| Self-evolution | `docs/EKTA_STUDIO/SELF_EVOLUTION_GOVERNANCE.md`, `docs/EKTA_STUDIO/IMPLEMENTATION_ROADMAP.md` | Reuse L0–L4 autonomy gates and observe→review→approve→promote lifecycle | Connect verified system model, drift findings and change queue |
| User experience / World | EKTA Workbench, EKTA World, Discovery/Encyclopedia/Decision/Execution workspaces | Shared canonical APIs and identity; separate projections for each experience | Only missing journeys, not a new independent data model |

## Important existing boundaries

1. `docs/UNIFIED_ARCHITECTURE.md` defines the repository-wide integration model and explicitly rejects subsystem replacement and mass moves.
2. `docs/EKTA_UNIVERSE/ARCHITECTURE.md` defines logical planes and canonical-vs-derived data boundaries.
3. `docs/EKTA_STUDIO/SELF_EVOLUTION_GOVERNANCE.md` defines autonomy levels L0–L4 and states that self-improvement is allowed but self-authorization is not.
4. `docs/EKTA_STUDIO/IMPLEMENTATION_ROADMAP.md` already includes a seven-phase Studio path culminating in controlled self-evolution.
5. `docs/KNOWLEDGE_INTELLIGENCE/README.md` states that generalized RAG runtime and generalized MCP client/server/gateway are not implemented by that architecture document.
6. `docs/INVENTION_FACTORY/README.md` defines a portfolio and lifecycle, while explicitly separating architecture/catalog foundations from autonomous execution, simulation and validated prototypes.
7. `docs/REPOSITORY_INTEGRATION_MAP.yml` identifies current search and graph coverage exclusions. Repository-wide semantic coverage must not be claimed without a measured denominator.

## Collision and duplication controls

Before adding any schema, service, registry, API or directory:
- search for an existing canonical owner and schema;
- inspect the owner README, status and tests;
- identify whether the new requirement is an extension, adapter, crosswalk or genuine new subsystem;
- preserve existing IDs and relation predicates;
- record unresolved overlap as a decision item rather than silently choosing a second owner.

## Initial gap register

| Gap candidate | Evidence needed before implementation | Initial status |
|---|---|---|
| Unified capability/skill composition contract | Inspect EEE schemas, registries and runtime; compare coverage against skill requirements | NOT RUN |
| Knowledge compiler end-to-end vertical slice | Trace existing intake, normalization, validators, review and promotion code | NOT RUN |
| Agent council execution | Inspect agent registry, orchestration runtime, tool permissions and isolated workers | NOT RUN |
| Cross-domain simulation manifest | Inventory existing experiment schemas and adapters | NOT RUN |
| Unified run-to-evidence trace | Inspect workflow/job ledger, provenance and UPDS integration | NOT RUN |
| Repository-wide knowledge coverage metrics | Inventory all tracked record families and current index exclusions | NOT RUN |

No gap in this table is yet a decision to create a parallel system. Each must be confirmed by code-level inspection and tests.
