# EKTA Runtime Modes — Offline, Online and Hybrid

**Status:** Architecture proposal and implementation specification  
**Scope:** EKTA Runtime, JBR, Studio, Plugin Orchestration, Android Forge and local/remote execution nodes  
**Baseline reviewed:** repository documentation on `main`; no runtime behavior is inferred beyond documented implementation.

## Workbench Runner integration

The Workbench Runner (WBR) is the bounded model-to-artifact execution service that consumes these profiles. See [WBR runtime profiles](../WBR/RUNTIME_PROFILES.md) and [WBR architecture](../WBR/ARCHITECTURE.md). WBR uses the shared task contract and does not create separate offline, hybrid or online codebases.

## Purpose

This package defines three independently operable modes over one canonical EKTA knowledge model:

- **Offline:** local files, local services and locally installed tools; no external network dependency during the declared operation.
- **Online:** explicitly authorized remote APIs, web sources, cloud inference and remote workers.
- **Hybrid:** local-first operation with selective remote services and governed synchronization.

The modes are deployment/runtime profiles, not separate products or divergent knowledge copies.

## Navigation

| Document | Responsibility |
|---|---|
| [Architecture](ARCHITECTURE.md) | Shared core, runtime boundaries and mode selection |
| [Offline Runtime](OFFLINE_RUNTIME.md) | Local storage, search, AI, tools and offline behavior |
| [Online Runtime](ONLINE_RUNTIME.md) | Web research, cloud providers, APIs and remote workers |
| [Hybrid Synchronization](HYBRID_SYNC.md) | Change journal, replication, conflict handling and recovery |
| [Hardware Profiles](HARDWARE_PROFILES.md) | Device classes, sizing assumptions and upgrade strategy |
| [Deployment Guide](DEPLOYMENT_GUIDE.md) | Current supported setup and proposed launchers |
| [Security Model](SECURITY_MODEL.md) | Trust boundaries, credentials, network and execution policy |
| [Acceptance Test Plan](ACCEPTANCE_TEST_PLAN.md) | Evidence-based acceptance and test status |
| [Roadmap](ROADMAP.md) | Phases, dependencies and exit criteria |
| [ADR-0001](decisions/ADR-0001-runtime-mode-boundaries.md) | Decision on shared core and independent modes |
| [Capability Matrix](capability-matrix.yml) | Machine-readable target capability inventory |

## Existing baseline

The current repository documentation describes EKTA Runtime 0.2 and Operational Workspace 0.4 as a local Python/FastAPI application, defaulting to `127.0.0.1:8000`. The user setup requires Python 3.11+, Git is recommended, and first installation normally downloads Python dependencies. Existing Workspace functions include self-test, staged Markdown/YAML/JSON intake, local drafts, ZIP backup and restore preview.

JARYAN Intelligent Browser Runtime (JBR) 0.1.0 documents an installable PWA shell, scoped shell caching, public GitHub inspection, optional OpenAI-compatible chat, and read-only Plugin Orchestration previews. Its documentation explicitly excludes native browser engine, MCP transport, arbitrary tool execution, Android native bridge, shell access, background agents and model hosting.

Plugin Orchestration currently documents declarative registry validation, capability checks and deterministic workflow plan preview. Actual third-party adapter execution, persistent distributed queue, remote workers, sandbox and physical device control are not enabled.

These are documented baseline statements, not independent end-to-end test results. Consult the linked subsystem documents for their exact boundaries.

## Architectural invariants

1. Git-tracked canonical knowledge remains the authoritative source of truth.
2. Runtime databases, search indexes, embeddings, caches and previews are derived/rebuildable unless explicitly designated otherwise.
3. Offline mode must not silently call remote services.
4. Online mode must disclose and enforce external data flows.
5. Hybrid synchronization must preserve provenance, revisions and conflict evidence.
6. Plugin manifests declare capabilities; they do not grant permissions.
7. High-impact operations require bounded targets, explicit grants and approval.
8. No runtime mode may silently bypass EKTA schemas, governance or project boundaries.
9. An unverified feature is marked `PROPOSED`, `NOT_RUN` or `BLOCKED`, never `VALIDATED`.
10. Do not expose the current unauthenticated local API to untrusted networks.

## Status vocabulary

- `IMPLEMENTED`: code or configuration exists in the repository.
- `VERIFIED`: a defined claim was checked against inspectable evidence.
- `VALIDATED`: acceptance criteria passed in a recorded environment.
- `PROPOSED`: target design not yet implemented.
- `NOT_RUN`: required test has not been executed.
- `BLOCKED`: a documented dependency or safety condition prevents execution.

## Initial implementation boundary

This documentation PR adds architecture and test specifications only. It does not install dependencies, add runtime code, activate network listeners, create credentials, deploy services, or claim successful device tests.
