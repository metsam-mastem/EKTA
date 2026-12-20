# Universal Workbench Integration Architecture (UWIA)

**Document ID:** EKTA-UWIA-0001  
**Version:** 0.1.0  
**Status:** PROPOSED / architecture baseline  
**Scope:** Cross-domain workspaces, toolboxes, adapters and governed execution  
**Canonical host:** `metsam-mastem/EKTA`

## Purpose

UWIA defines a reusable architecture for composing professional workspaces and toolboxes across engineering, science, software, hardware, AI, data, design, manufacturing, creative production, services and business operations.

It is an integration architecture, not a second application runtime. It reuses EKTA Studio, Universal LocalOS (ULOS; PR #153 merged), Plugin Orchestration, existing domain systems, schemas, taxonomy, evidence and governance. It does not replace them or claim that all adapters and execution capabilities already exist.

## Core distinction

- **Tool:** a bounded capability with explicit inputs, outputs, permissions and evidence.
- **Toolbox:** a curated, versioned collection of tools for a task or domain.
- **Workspace:** a configured environment containing context, assets, tools, layout and workflows.
- **Workbench:** the shell and control surface that creates, switches, observes and governs workspaces.
- **Workflow:** a versioned dependency graph that coordinates tools and human approval.
- **Adapter:** a replaceable integration boundary to an external engine, device, service or runtime.
- **Domain profile:** a declarative composition of workspace templates, toolbox references and acceptance controls.

## Architecture reuse map

| Concern | Existing EKTA authority | UWIA role |
|---|---|---|
| User-facing engineering shell | EKTA Studio | Cross-domain composition contract |
| Local-first personal workspace | Universal LocalOS (ULOS; PR #153 merged) | Lightweight local deployment target |
| Tool/plugin catalog and workflow planning | Plugin Orchestration | Reuse manifest and DAG control plane |
| Project and task lifecycle | UPDS / PMCS / workstream orchestration | Reference existing project records |
| Knowledge identity and taxonomy | Canonical EKTA registries | Reference only; no parallel taxonomy |
| Evidence and provenance | EKTA evidence/source contracts | Require revision-bound outputs |
| Visual engineering | VEL / VES | Reuse visual model and workbench capabilities |
| Hardware and device integration | HES / UDDF / EID | Reuse specialist adapters and device contracts |
| Application packaging | UAPGE / Android Forge | Reuse target packaging adapters |
| Universal knowledge | UKA / CAEA and specialist atlases | Supply cross-domain context and profiles |
| Model/provider routing | AI Platform Runtime / Model Gateway | AI assistance behind shared locality and policy rules |
| Creative production | Media & Motion Foundry + JARYAN Creative Studio | Modality-specific production profiles and engine handoff |
| Canonical memory | UCM + Knowledge Intelligence | Project-scoped context retrieval and provenance |

## Navigation

- [EKTA Workbench Runner (WBR)](../WBR/README.md) — bounded model-to-artifact execution service and three runtime profiles.
- [System architecture](ARCHITECTURE.md)
- [Workspace model and lifecycle](WORKSPACE_MODEL.md)
- [Toolbox and adapter contract](TOOLBOX_AND_ADAPTER_CONTRACT.md)
- [Domain profile catalog](DOMAIN_PROFILES.md)
- [Security and execution model](SECURITY_AND_EXECUTION.md)
- [Implementation roadmap and acceptance](ROADMAP_AND_ACCEPTANCE.md)
- [Memory, development and creative production integration](MEMORY_AND_CREATIVE_INTEGRATION.md)
- [ADR-0001: composition and ownership boundaries](ADR-0001-COMPOSITION-BOUNDARIES.md)

## Maturity and limitations

This package establishes contracts and integration direction only. It does not claim a running universal shell, executable plugin sandbox, cross-device synchronization, cloud control plane, hardware driver, CAD/CAE engine, or production-ready multi-user service. Existing bounded runtimes (including the Media & Motion Foundry local project/intake/validation/rough-cut MVP and UCM v0.1 reference runtime) must be distinguished from proposed integrations. Each capability must be implemented and verified in its owning subsystem and platform.

## Governing invariants

1. Existing project and subsystem ownership remains authoritative.
2. Additive integration; no destructive moves, renames, deletions or duplicate registries.
3. Git remains canonical for versioned source and specifications.
4. Derived indexes and caches are rebuildable.
5. Tool metadata never grants execution permission.
6. Deny by default; least privilege and explicit approval for sensitive actions.
7. No PASS or implementation claim without exact-revision evidence.
8. Domain profiles are compositions, not new canonical taxonomy values.


## Universal AI Creation & Accessibility

[UCAP](../UNIVERSAL_AI_ACCESSIBILITY/README.md) is a cross-domain user-access and task-composition layer hosted by the existing workbench. It adds progressive interaction and guided workflows without introducing a second shell, runtime, tool registry or execution planner.
