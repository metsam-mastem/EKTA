# EKTA Integration & Dependency Register — 2026-12-20

**Status:** INITIAL DISCOVERY REGISTER — NOT YET EXHAUSTIVE

This register defines integration hypotheses to validate against the current tree. It is not a declaration that all connections already exist.

| Integration family | Candidate components | Intended shared outcome | Required contract/evidence |
|---|---|---|---|
| Knowledge core | Taxonomy, Encyclopedia, Atlas Registry, Concept Schemas, Maps | canonical identity and navigation | stable IDs, schema validation, typed relation resolution |
| Evidence pipeline | Research, References, Source Registry, Claims, Evidence Events, Provenance | auditable claims and sources | source identity, revision/date, rights, evidence strength |
| Retrieval | Runtime Search, Concept Search, Graph, RAG, MCP | grounded discovery | indexed-path coverage, retrieval benchmark, provenance propagation |
| Memory | UCM, UPDS, conversation/document/media intake | durable, portable continuity | canonical promotion, revisions, privacy, restore test |
| Architecture | Unified Architecture, Engineering Fabric, MUA, USDO, UMSF, UWIA | shared system/interface language | ownership map, canonical contracts, no competing registry |
| Agent execution | AI Foundry, Agent Ecosystem, Plugin Orchestration, MCP | governed tool-using agents | capability/permission contracts, audit events, approval and sandbox tests |
| Workbench | Runtime API, Web UI, CLI, EKTA Studio, VES | consistent user workflows | API contract, state model, mobile/accessibility and e2e tests |
| Hardware intelligence | HES, EID, Semiconductor Atlas, PESA, firmware/device frameworks | identify, model, test and reuse hardware | manufacturer evidence, electrical safety, test fixtures and measured results |
| Application factory | UAPGE, JARYAN, UDDF, platform adapters | cross-platform build/distribution | engine adapter contract, reproducible build, SBOM, signing and device tests |
| Visual engineering | VEL, VES, SHEED-FORGE, FontLab, StickerForge | create validated visual artifacts | format contracts, deterministic outputs, QA and license checks |
| Media production | Media & Motion Foundry, VIA, model/runtime adapters | ingest, analyze and produce media | provenance, media rights, model evaluation and resource constraints |
| Product engineering | Invention Factory, CPL, PowerBox P30 | turn concepts into validated products | requirements, BOM, safety, cost, prototype and acceptance evidence |
| Social intelligence | ICI, ESPC, official platform connectors | compliant capture and analysis | API terms, OAuth, permission scope, live provider tests |
| Continuity | Git Ecosystem, CI, UPDS, backup/recovery, release | reproducible project continuity | clean clone, restore checksum, release manifest and provenance |

## Standalone or weakly useful without integration

- Schema without validator and consumer.
- Validator without CI and actionable report.
- Concept without source/evidence and typed relations.
- Agent profile without runtime, permissions and tool contract.
- Plugin metadata without adapter, policy and execution evidence.
- Graph nodes without resolved edges and provenance.
- CAD/mesh/font/media manifest without engine, QA and reproducible artifact.
- Source list without exact edition, rights, freshness and claim mapping.
- Project charter without implementation, test plan and status ledger.
- Workflow without inputs, outputs, failure modes and measurable acceptance.
- UI without tested API/data contract and accessibility checks.

## Conflict and consolidation decision protocol

For each candidate pair:
1. Compare exact content hashes (byte duplicate).
2. Compare declared purpose, authority and lifecycle (semantic overlap).
3. Identify canonical owner and downstream consumers.
4. Check schema/ID compatibility and inbound references.
5. Check license and provenance.
6. Choose: retain separate, link, consolidate, supersede, archive, or reject.
7. Record ADR when changing ownership, schema or canonical identity.
8. Add regression tests for references and migration.

## Status vocabulary

Use only: CONFIRMED, PARTIAL, PROPOSED, NOT_IMPLEMENTED, NOT_RUN, BLOCKED, CONFLICT, SUPERSEDED, DEPRECATED, UNKNOWN. Attach exact-revision evidence to CONFIRMED.
