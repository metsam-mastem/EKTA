# SOMA — System Body Engineering

**Document ID:** EKTA-SOMA-0001  
**Version:** 0.1.0  
**Status:** CONCEPT + INITIAL REFERENCE IMPLEMENTATION  
**Canonical home:** EKTA  
**Working name:** SOMA (System Organism & Morphology Architecture)  
**Parent context:** EKTA Engineering Knowledge & Techniques Atlas

## Executive thesis

SOMA is a proposed engineering discipline and construction platform for turning heterogeneous technical parts into coherent, bounded, identifiable, testable, evolvable and commercially deliverable system entities.

The central problem is not simply that software contains many layers. The deeper problem is that tools, models, libraries, services, data stores, interfaces, agents and hardware are often described and operated as disconnected inventories. Their presence does not establish a single system identity, coherent responsibility model, semantic compatibility, lifecycle or product boundary.

**Core idea: move from assembling components to engineering a system body.**

A system body is not merely a collection of components. It is a governed entity whose identity, boundary, purpose, constitution, organs, contracts, relationships, invariants, runtime behavior, evidence and lifecycle are explicit.

SOMA is additive to EKTA. It does not replace existing canonical registries, runtimes, knowledge graphs, software atlases, AI atlases, capability genome, engineering fabric or project factories. It defines a cross-cutting construction and assurance method that composes those existing authorities.

## The core discovery

The primary invention opportunity is a **System Body Construction Method** supported by a machine-readable Body Genome and a compatibility/assurance engine.

It should answer, for any proposed system:

1. What is the entity and what is its stable identity?
2. What is inside its boundary, and what remains external?
3. What capabilities and responsibilities must it possess?
4. Which existing components can fulfil each responsibility?
5. Which components must be built, adapted or rejected?
6. Are their technical, semantic and behavioral contracts compatible?
7. What evidence proves the assembled body is correct, safe and fit for purpose?
8. Can one organ be replaced without silently breaking the whole?
9. Can the body be built, packaged, released, sold, maintained and evolved?

## Relationship to existing EKTA assets

SOMA is an integration and construction layer, not a parallel registry.

| Existing EKTA authority | SOMA relationship |
|---|---|
| Software Intelligence Atlas | Discovery and evaluation of software components |
| Language Systems Atlas | Language, protocol and formal-language knowledge |
| Rust Atlas | Rust-specific implementation and ecosystem knowledge |
| AI Systems Engineering Atlas | AI models, agents, inference, memory, tools and operations |
| Capability Genome | Existing capability declarations projected into body plans |
| Engineering Fabric | Shared integration contracts and subsystem boundaries |
| Universal Workbench | Workbench and plugin orchestration integration |
| Invention Factory | Discovery-to-invention and product opportunity process |
| Runtime Modes | Offline, online and hybrid execution constraints |
| Repository Intelligence | Source, dependency and architecture inspection |
| Project Factory / CI | Build, validation, packaging and delivery pipelines |

Canonical ownership remains with the existing subsystem. SOMA references and composes records; it must not fork their identity or create competing registries.

## Architecture map

- **Constitution:** identity, mission, boundary, policies and invariants.
- **Genome:** machine-readable manifest of organs, interfaces, dependencies, evidence and versions.
- **Anatomy:** atomic elements, components, organs, subsystems and complete bodies.
- **Connective fabric:** APIs, events, protocols, data contracts, adapters and semantic mappings.
- **Intelligence:** discovery, capability matching, compatibility analysis, impact analysis and repair proposals.
- **Runtime:** native, WebAssembly, service, distributed, embedded and hybrid execution.
- **Immune/assurance layer:** testing, security, license checks, observability, fault containment and recovery.
- **Factory:** build, package, sign, release, distribute, update and support.
- **World/visualization:** graph, dependency, lifecycle and optional spatial representations.

## System-body hierarchy

`Atomic element → Component → Organ → Subsystem → System body → Product → System of systems`

These are logical levels, not mandatory process stages or physical deployment boundaries. A small product may collapse several levels into one deployable unit.

## Foundational principles

1. **Identity before integration.** Every body and governed organ has a stable identity.
2. **Boundary before expansion.** Scope, trust zones, external dependencies and exclusions are explicit.
3. **Responsibility before technology.** Select an implementation only after defining the capability it must fulfil.
4. **Contract before connection.** No production connection is accepted without explicit interfaces and compatibility checks.
5. **Semantics beyond syntax.** Matching data shapes is not proof of matching meaning.
6. **Evidence before readiness claims.** Declared, implemented, tested, secure and commercially ready are distinct states.
7. **Replaceability with proof.** An organ may be replaced only after contract and regression evidence passes.
8. **Evolution, not restart.** Preserve identity and history; use versioned, reversible changes.
9. **Local-first capable.** Offline operation is an explicit deployment profile, not an afterthought.
10. **Human-governed autonomy.** Agents may propose and execute bounded changes, but authority and approval gates remain explicit.

## SOMA and OMNILANG

OMNILANG is not the parent project. It is a language interoperability and polyglot construction subsystem within SOMA.

- **OMNILANG Bridge:** practical interoperability among existing languages and libraries.
- **OMNILANG Runtime/Compiler research:** execution and transformation infrastructure where justified.
- **OMNILANG Studio:** developer-facing composition environment.
- **OMNILANG Factory integration:** use polyglot organs to produce final applications.
- **OMNI language concept:** long-term research only; not a prerequisite for useful SOMA releases.

## Product scope

SOMA targets software, AI, hardware/embedded, mechanical, industrial, business, spatial and system-of-systems bodies. These share identity, boundary, composition, lifecycle and assurance concepts, but domain-specific engineering tools and certification rules remain necessary.

Commercial delivery is more than a successful build. It may include installers, source, documentation, SBOM, third-party notices, license analysis, test and security reports, signatures, update/rollback mechanism, deployment instructions, branding assets, privacy disclosures, support and maintenance terms.

## Initial implementation

The first reference implementation is deliberately narrow:

- JSON Body Genome manifest.
- Standard-library Python validator.
- Example local knowledge/file-processing body.
- Tests for identity, unique organ IDs, boundary, relationship endpoints, contract references and evidence status.

This is a reference implementation, not a production orchestrator, universal compiler or proof of cross-language runtime compatibility.

## Status vocabulary

- **PROPOSED:** designed but not implemented.
- **SPECIFIED:** contract/schema documented.
- **IMPLEMENTED:** code exists.
- **TESTED:** specified tests have run and results are recorded.
- **VERIFIED:** evidence satisfies explicit acceptance criteria.
- **PRODUCTION READY:** operational and security requirements are met for a declared target.
- **COMMERCIAL READY:** release, licensing, packaging, distribution and support requirements are met for a declared market.

Never infer a higher status from a lower one.

## Navigation

- [System Body Engineering](SYSTEM_BODY_ENGINEERING.md)
- [SOMA Development Method](DEVELOPMENT_METHOD.md)
- [Real-world system-body narrative: wastewater treatment plant](REAL_WORLD_SYSTEM_BODY_NARRATIVE.md)
- [OMNILANG and Product Factory integration](OMNILANG_PRODUCT_FACTORY.md)
- [Discovery register and critical assessment](DISCOVERY_REGISTER.md)
- [EKTA integration crosswalk](EKTA_INTEGRATION_CROSSWALK.md)
- [Body Genome schema](../../schemas/system-body.schema.json)
- [Reference validator](../../tools/system_body_validate.py)
- [Example body manifest](../../examples/system-bodies/knowledge-file-system/body.json)
- [Conversation archive](../CONVERSATION_ARCHIVE/2026-12-20-OMNILANG-SOMA.md)

## Non-claims

SOMA is a working name and proposed framework. This documentation does not claim that the name is legally available, that the discipline is an established standard, that all ideas are novel, or that a universal autonomous product factory already exists. The implementation and validation status must be reported from actual evidence.
