# SOMA Integration Crosswalk — Reuse Existing EKTA Authorities

**Document ID:** EKTA-SOMA-0007  
**Version:** 0.1.0  
**Status:** INTEGRATION RULES / INITIAL CROSSWALK

## Purpose

SOMA must not become a competing architecture, control plane, runtime, registry or knowledge graph. This crosswalk defines how it composes existing EKTA authorities.

## Core distinction

- **EKTA Unified Architecture** describes the repository-wide system model, workspaces and shared knowledge control plane.
- **EKTA Engineering Fabric (EEF)** defines cross-subsystem integration contracts for identity, discovery, capabilities, dependencies, exchange, policy, evidence and delivery.
- **SOMA** defines how a particular product/system body is constituted, decomposed into organs, assembled, verified, evolved and delivered.

SOMA consumes EEF contracts and EKTA subsystem interfaces. It does not replace them.

## Ownership map

| Concern | Canonical EKTA authority | SOMA responsibility |
|---|---|---|
| Repository-wide architecture | `docs/UNIFIED_ARCHITECTURE.md` | Define a body-level composition and product lifecycle over it |
| Shared subsystem integration | `architecture/engineering-fabric/` | Use EEF identity, contract, capability, policy and evidence interfaces |
| Workspace/tool composition | `docs/UNIVERSAL_WORKBENCH/` | Provide body design and assembly workflows to workbench |
| Software discovery | `docs/SOFTWARE_INTELLIGENCE_ATLAS/` | Query candidates; record selected implementation references |
| Programming-language knowledge | `docs/LANGUAGE_SYSTEMS_ATLAS/` | Use language semantics and interoperability knowledge |
| Rust ecosystem | `docs/RUST_ATLAS/` | Reuse Rust implementation knowledge and existing assets |
| AI architecture | `docs/APP_ATLAS/AI_SYSTEMS_REFERENCE/` | Compose AI organs under body-level policy and contracts |
| Declared capability projection | `docs/ENGINEERING_ENABLEMENT/CAPABILITY_GENOME.md` | Map declared capabilities to body requirements; do not fork records |
| Offline/hybrid runtime | `docs/RUNTIME_MODES/` | Select deployment profile and verify locality requirements |
| Invention discovery | `docs/INVENTION_FACTORY/` | Convert unmet capability needs into bounded product opportunities |
| Build and release | existing CI/CD and packaging owners | Orchestrate target-specific release gates and evidence |
| Knowledge graph and canonical records | EKTA taxonomy, encyclopedia and graph authorities | Reference canonical IDs and maintain body-specific traceability |

## Integration rules

1. A SOMA organ may reference an existing EKTA capability, tool, engine, agent, plugin, software record or project using its canonical identifier.
2. SOMA must not create a second canonical record for the same capability or tool.
3. Body-specific selections, configurations and compatibility decisions belong in the Body Genome or body project records.
4. Cross-subsystem calls must use EEF contracts or the subsystem's declared interface.
5. Derived body graphs and health reports are projections; canonical source ownership remains unchanged.
6. If an upstream authority changes, SOMA must record the source revision and re-evaluate affected body connections.
7. A reference resolving in Git does not prove that the target is implemented, callable, safe or compatible.
8. The Body Genome schema is a body-level contract, not a replacement for existing capability, software or agent schemas.

## Proposed relationship

```text
EKTA Unified Architecture
          |
    Engineering Fabric
          |
  Existing canonical owners
  |       |        |       |
 ESIA   Language   AI   Capability Genome
  |       |        |       |
  +-------+--------+-------+
              |
        SOMA Architect
              |
       Body Genome / Plan
              |
       OMNILANG + Adapters
              |
       SOMA Assurance
              |
        SOMA Factory
              |
      Verified Product Body
```

## Current integration maturity

- Documentation crosswalk: established in this file.
- Direct API/registry integration: not yet implemented by the initial SOMA reference validator.
- Automated capability matching: not implemented.
- Contract negotiation: not implemented.
- Full build/release orchestration: not implemented.
- Existing EKTA systems remain authoritative and operational status must be read from their own validation records.
