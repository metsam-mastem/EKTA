# HEXA — Hybrid Execution & Automation Workbench

**Status:** FOUNDATION / IMPLEMENTATION IN PROGRESS  
**Architecture:** Browser-first, multi-platform, local-first, deterministic-first  
**Repository branch:** `feat/hexa-resource-aware-workbench-2026-12-24`

HEXA is the browser-first product shell for EKTA's existing engineering and automation capabilities. It provides resource/mount health, project navigation, task intake, workflow visualization and evidence display. It is an integration facade, not a second runtime or registry.

## Canonical subsystem ownership

- **EKTA Runtime API:** local API host and static app delivery. HEXA is served at `/hexa/`.
- **EEE / EWAR:** integration contracts and bounded capability facade.
- **Plugin Orchestration:** plugin/tool identity, permission metadata and deterministic DAG planning.
- **Agent Ecosystem:** canonical agent profiles and roles.
- **SOURCE / RAKE:** external source catalog, acquisition policy, resumable downloads, hashes and safe extraction.
- **EAIR / Offline Vault:** asset identity, content-addressed local storage and verified backup/restore.
- **Knowledge Intelligence / UCM:** canonical knowledge, context and retrieval interfaces.
- **Termux MCP Bridge:** Android filesystem connector with scoped roots and approval-controlled writes.
- **WBR / UAPGE / JAF:** bounded artifact packaging, deterministic web/PWA scaffolding and Android project scaffolding.

See [Reuse Integration Map](REUSE_INTEGRATION_MAP.md), [Module Disposition](MODULE_DISPOSITION.md), [Capability Matrix](CAPABILITY_MATRIX.md), [Skill Source Index](SKILL_SOURCE_INDEX.md), [Automated Audit Snapshot](AUTOMATED_AUDIT_SNAPSHOT.md), and [Repository Assessment Snapshot](REPOSITORY_ASSESSMENT_SNAPSHOT.md) for subsystem ownership, pruning decisions, registry maturity, skill packages, offline-readiness findings and repository assessment. The already acquired 50-repository source set can be recovered using [ARTIFACT_RECOVERY.md](../../SOURCE/compute-atlas/ARTIFACT_RECOVERY.md).

## Core invariants

1. **Optional resource availability:** a missing book, dataset, model, repository, removable drive or network share must not prevent application startup.
2. **Visible degradation:** missing, stale, inaccessible, incompatible or integrity-failed mounts/resources remain visible until resolved or explicitly waived.
3. **Capability isolation:** workflows declare required and optional dependencies. A missing optional dependency disables only affected steps; independent steps continue.
4. **No silent substitution:** fallback locations/providers are selected only when task policy permits them; provenance records the substitution.
5. **Deterministic-first execution:** scripts, functions and bounded workers perform deterministic operations. Models plan or interpret only when needed.
6. **Canonical/derived separation:** SOURCE/EAIR own source and asset identity; HEXA mount state is a location overlay; caches and indexes are rebuildable.
7. **Platform-aware execution:** browser, desktop, Android/Termux, Linux and remote nodes expose declared capabilities; no platform is assumed to support every operation.
8. **Permission-scoped access:** a mount manifest never grants filesystem, shell, network or device permissions by itself.

## Resource availability states

| State | Meaning | Application behavior |
|---|---|---|
| `AVAILABLE` | Location resolved and resource passed configured checks | Enable dependent capabilities |
| `MISSING` | Expected resource is not present at the configured location | Continue; show persistent warning |
| `OFFLINE` | Device, volume or network location is not currently reachable | Continue; queue eligible rechecks |
| `PERMISSION_REQUIRED` | Runtime lacks user-granted access | Continue; provide explicit reconnect action |
| `INTEGRITY_FAILED` | Hash, size or signature check failed | Quarantine resource; block dependent execution |
| `INCOMPATIBLE` | Platform, format or version contract is not satisfied | Disable dependent capability |
| `STALE` | Resource differs from expected revision/freshness policy | Continue only where policy allows |
| `NOT_CONFIGURED` | Optional mount is not configured | Do not alert as a fault unless an enabled workflow requires it |
| `CHECKING` | A bounded health check is running | Show progress without blocking the shell |

## Failure-isolation rule

A mount or resource is a dependency of a workflow step, not a dependency of the whole application. The workflow planner computes the affected dependency subgraph. Independent nodes continue; blocked nodes expose exact missing IDs and remediation actions.

## Local mount overlay

HEXA stores local mount roots and platform handles only. It does not duplicate SOURCE resource identity, acquisition metadata, license review, provenance or asset identity. The portable contract is [mount-manifest.schema.json](schemas/mount-manifest.schema.json). Runtime-specific handles and permissions remain in local storage and are not committed to Git.

## Initial interface

The initial browser shell is in `apps/hexa-workbench/`. It demonstrates a resource-status control surface and user-granted directory selection. It is hosted by the existing EKTA Runtime API at `/hexa/`; it is not yet a production runtime or complete cross-platform file manager.

## Acceptance gates

See [architecture](ARCHITECTURE.md), [resource contract](RESOURCE_CONTRACT.md), [security model](SECURITY.md), [reuse integration map](REUSE_INTEGRATION_MAP.md) and [implementation status](STATUS.md).