# HEXA — Hybrid Execution & Automation Workbench

**Status:** FOUNDATION / IMPLEMENTATION IN PROGRESS  
**Architecture:** Browser-first, multi-platform, local-first, deterministic-first  
**Repository branch:** `feat/hexa-resource-aware-workbench-2026-12-24`

HEXA is a multi-platform workbench for organizing projects, sources, tools, skills, workflows and execution nodes. The browser interface is the control surface; execution is delegated to explicitly registered runtimes and workers.

## Core invariants

1. **Optional resource availability:** a missing book, dataset, model, repository, removable drive or network share must not prevent application startup.
2. **Visible degradation:** missing, stale, inaccessible, incompatible or integrity-failed resources remain visible until resolved or explicitly waived.
3. **Capability isolation:** workflows declare required and optional resources. A missing optional resource disables only dependent steps; independent steps continue.
4. **No silent substitution:** a fallback source/provider is selected only when policy and task requirements permit it; provenance records the substitution.
5. **Deterministic-first execution:** scripts, functions and bounded workers perform deterministic operations. Models plan or interpret only when needed.
6. **Canonical/derived separation:** manifests and source metadata are canonical; caches, indexes and embeddings are rebuildable.
7. **Platform-aware execution:** browser, desktop, Android/Termux, Linux and remote nodes expose declared capabilities; no platform is assumed to support every operation.
8. **Permission-scoped access:** a resource manifest never grants filesystem, shell, network or device permissions by itself.

## Resource availability states

| State | Meaning | Application behavior |
|---|---|---|
| `AVAILABLE` | Location resolved and resource passed configured checks | Enable dependent capabilities |
| `MISSING` | Expected resource is not present at the configured location | Continue; show persistent warning |
| `OFFLINE` | Device, volume or network location is not currently reachable | Continue; queue eligible rechecks |
| `PERMISSION_REQUIRED` | Runtime lacks user-granted access | Continue; provide explicit reconnect action |
| `INTEGRITY_FAILED` | Hash, size or signature check failed | Quarantine resource; block dependent execution |
| `INCOMPATIBLE` | Platform, format or version contract is not satisfied | Disable dependent capability |
| `STALE` | Resource differs from the expected revision or freshness policy | Continue only where policy allows |
| `NOT_CONFIGURED` | Optional resource has no configured location | Do not alert as a fault unless required by an enabled workflow |
| `CHECKING` | A bounded health check is running | Show progress without blocking the shell |

## Failure-isolation rule

A resource is a dependency of a workflow step, not a dependency of the whole application. The workflow compiler computes the affected subgraph. It may run all steps whose required inputs are available and must mark blocked steps with the exact missing resource IDs.

## Repository reuse

Before introducing a new implementation, reuse and adapt existing EKTA components where their contracts fit:
- `SOURCE/scripts/resource_engine.py` and `resource_registry.py` for resource inventory/acquisition foundations.
- `SOURCE/schemas/resource-manifest.schema.json` for acquisition manifest compatibility.
- `manifests/local-source-intake.json` for prior source-intake decisions and licensing constraints.
- `docs/UNIVERSAL_WORKBENCH/` for workspace/toolbox/orchestration contracts.
- `docs/RUNTIME_MODES/` for offline/online/hybrid boundaries.
- `projects/termux-mcp-bridge/` for the scoped Android/Termux bridge.
- `docs/KNOWLEDGE_INTELLIGENCE/` and `docs/RAG/` for knowledge retrieval contracts.
- Existing `.github/workflows/source-acquisition-*.yml` and resource validation workflows for controlled acquisition.

This project must not create parallel registries or duplicate acquisition engines without an ADR demonstrating a missing capability.

## Initial interface

The initial browser shell is in `apps/hexa-workbench/`. It demonstrates a resource-status control surface and local directory selection. It is not yet a production runtime or a complete cross-platform file manager.

## Acceptance gates

See [architecture](ARCHITECTURE.md), [resource contract](RESOURCE_CONTRACT.md), [security model](SECURITY.md) and [implementation status](STATUS.md).