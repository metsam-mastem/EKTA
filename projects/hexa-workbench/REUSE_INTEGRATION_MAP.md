# HEXA — Existing Capability Reuse and Integration Map

**Snapshot:** 2026-12-24  
**Repository:** `metsam-mastem/EKTA`  
**Integration branch:** `feat/hexa-resource-aware-workbench-2026-12-24`  
**Purpose:** map HEXA to existing executable authorities before adding new subsystems.

## 1. Integration decision

HEXA is the browser-first product shell and resource-aware control surface. It must not become a second source registry, plugin registry, agent registry, workflow planner, model gateway, RAG engine, artifact store or execution broker.

The implementation target is:

- **HEXA:** HTML/PWA experience, mount/resource status, workspace navigation, task intake, workflow visualization and evidence display.
- **EEE:** cross-subsystem integration specification and capability/compatibility composition.
- **EWAR:** current bounded local integration facade and read-only invocation API.
- **EKTA Runtime API:** canonical local FastAPI host; now mounts the HEXA static app at `/hexa` and the authenticated EWAR router.
- **Plugin Orchestration:** canonical plugin registry, policy metadata and deterministic DAG planning.
- **SOURCE + RAKE:** canonical external source catalog, acquisition policy, resumable transfer, content-addressed cache and safe extraction.
- **EAIR / Offline Vault:** asset identity, local byte-tree storage, verification and backup/restore.
- **Knowledge Intelligence + UCM:** canonical knowledge, context and evidence retrieval authorities.
- **Termux MCP Bridge:** Android filesystem connector with scoped roots and approval-ticket-controlled mutations.
- **WBR / UAPGE / JAF / specialist engines:** artifact packaging, deterministic scaffolding and domain-specific production adapters.

## 2. Live inventory findings

| Registry or subsystem | Observed state | Interpretation |
|---|---:|---|
| SOURCE catalog | 139 entries | Candidate inventory, not installed software |
| SOURCE acquisition modes | 50 `GIT_REFERENCE`, 89 `METADATA_ONLY` | 50 pinned source references do not imply downloaded runtime dependencies |
| SOURCE offline state | 139 `METADATA_ONLY` | No catalog entry is established as offline-ready by this catalog |
| Unified resource projection | 199 records | 139 SOURCE + 24 design + 36 office records |
| Unique URLs / duplicate groups | 170 / 8 | Duplicate groups are review signals; never auto-delete |
| Unreviewed license count | 187 | License review remains a major intake gate |
| Compute Atlas All profile | 111 repositories | Allowlisted acquisition candidates |
| Acquisition batch limits | 20 max/run; 10 default; 2 GiB total; 500 MiB/repo; sequential | Use existing bounded acquisition workflow |
| Plugin registry | 16 entries: 2 available, 14 research-only | Registry metadata is not execution permission |
| Agent registry | 14 registered profiles | Profiles do not imply running agent processes |
| Processing-engine catalog | 21: 13 partial, 8 proposed | Engine integration maturity varies |
| Repository tree | 4,240 paths in inspected snapshot | Includes source, runtime, apps, projects, docs, tests and tooling |

### Acquisition evidence that must remain distinct

- RAKE documentation records a 50-repository source snapshot set totaling approximately 3.138 GiB and warns that the corresponding Actions artifacts are temporary staging, not a durable offline vault.
- The 50-repository integrity ledger reports 50/50 valid archives, no missing IDs, no rejected entries and 3,369,550,719 source bytes. Its workflow failed only at the subsequent Git commit step; the archive-verification step succeeded.
- The 11 source-batch Actions artifacts total 6,564,915,822 bytes (6.114 GiB) because they contain both per-repository archives and batch-level compressed bundles. The batch artifacts expire 2027-01-16; the small integrity-ledger artifact expires 2027-01-19. One 90.6 MB batch artifact and the 7 KB ledger artifact were downloaded in this audit and their GitHub artifact SHA-256 digests matched locally.
- `SOURCE/compute-atlas/acquisition-artifacts-2026-12-17.json` and `tools/source_artifact_recovery.py` now provide a pinned, sequential recovery path. It writes the 50 individual archives to an external local vault, re-verifies their hashes and does not extract, install, execute or redistribute them.
- The unified resource projection separately records six design archives with 49,244,032 payload bytes and a durable GitHub Release.
- These are different artifact classes and inventories. Do not combine their counts or imply the 50-repository snapshot set is durably preserved until its own release/object-store inventory and restore evidence are reconciled.

## 3. Repository discovery and assessment pipeline

EKTA already contains `tools/repository_harvester/harvest.py` and `assess.py`, plus scheduled/manual GitHub Actions workflows. The harvester performs read-only metadata discovery; the assessor captures metadata for the curated `docs/RAG/SOURCE_REGISTER.csv` register. Neither clones, installs or executes upstream source code.

The assessment workflow run linked in [REPOSITORY_ASSESSMENT_SNAPSHOT.md](REPOSITORY_ASSESSMENT_SNAPSHOT.md) captured 100/100 metadata rows with zero fetch failures. The 100 entries cover document parsing, OCR, crawling, RAG, vector/graph search, memory, workflow orchestration, evaluation and observability. This is a useful discovery/triage engine, not a source downloader or license/security approval system.

HEXA should expose this pipeline as a research/discovery workflow and hand approved, pinned records to SOURCE/RAKE for acquisition. Do not duplicate its GitHub search crawler.

## 4. Canonical component map

| HEXA capability | Existing owner | Existing implementation | HEXA integration |
|---|---|---|---|
| Browser shell | EKTA Runtime API + existing workbench | `runtime/web/workbench.html`, static app mounts | HEXA mounted at `/hexa/`; do not fork the existing workbench shell |
| Local repository import | Repository Platform PWA | `apps/repository-platform/{index.html,app.js,sw.js}` | `/platform/`; selected checkout files copied to IndexedDB, stack signatures detected, offline PWA cache; no imported code execution |
| Remote repository browser | EKTA Workbench | `runtime/web/workbench.html`, `workbench.js` | `/workbench`; public GitHub metadata/tree/text preview, read-only and no clone/push |
| Operational workspace | EKTA Workspace | `runtime/web/workspace.html`, `workspace.py` | `/workspace`; self-test, controlled import, draft editor, backup/restore staging and task/Forge read-only views |
| Local API | EKTA Runtime | `runtime/ekta_runtime/api.py` | One API host; HEXA is a route/static client |
| Capability discovery | EWAR / UEIL | `ewar.py`, `ueil.py` | Read-only catalog projection |
| Agent identity | Agent Ecosystem | `orchestration/agents.yml`, `agent_factory.py` | Reuse registered role IDs and maturity |
| Plugin identity | Plugin Orchestration | `orchestration/plugins.yml`, plugin schema/evaluator | Reuse plugin IDs and capability grants |
| Workflow planning | Plugin Orchestration | `plugin_orchestrator.py` | Deterministic DAG validation and parallel-wave plan; not an execution scheduler |
| Local source acquisition | SOURCE / RAKE | `resource_engine.py`, `source_fetcher.py` | Call the canonical acquisition workflow; no second downloader |
| Recovery of prior source batches | `tools/source_artifact_recovery.py` + pinned artifact manifest | Recover the 11 existing Actions artifacts; verify outer ZIP digest and all 50 inner archive hashes; write to external vault, never Git |
| Source search/projection | SOURCE Registry | `resource_registry.py` and generated snapshot | Read-only searchable projection |
| Local mount locations | HEXA mount overlay | New mount manifest + browser/native adapter state | Stores only mount roots, handles and health; not source identity/license metadata |
| Artifact storage | Offline Vault / EAIR | `tools/offline_vault.py`, asset-intelligence registry | Store verified bytes and provenance outside ordinary Git |
| Offline Python packages | Offline Bundle | `tools/offline_bundle.py` | Use per-platform verified wheelhouse |
| Knowledge ingestion | CIE (design baseline) + existing parsers | CIE contracts, existing runtime processing adapters | Integrate in stages; do not claim full CIE runtime |
| Retrieval/context | Knowledge Intelligence + UCM | lexical search, graph, UCM context and retrieval contracts | Use canonical evidence and context interfaces; vector DB remains optional |
| Android filesystem | Termux MCP Bridge | `projects/termux-mcp-bridge/` | Native/Termux adapter; scoped roots, no arbitrary shell |
| Generic artifact packaging | WBR | `wbr.py`, REST/MCP interfaces | Current supported scope is bounded UTF-8 text ZIP, not arbitrary build output |
| Web/PWA generation | UAPGE | `uapge.py` | Deterministic scaffold adapter; production build/deploy is separate |
| Android project generation | JAF | `android_forge.py` | Project scaffold/validation; APK build is not implemented |
| Model routing | AI Platform Runtime | `model_gateway.py`, `inference.py` and adapters | Optional on-demand planning/inference only |
| Media and creative production | Specialist engines | Blender, FFmpeg and other engine candidates | Capability-specific worker adapters; no default background loading |

## 4. Important implementation gaps

1. **General execution broker:** the plugin planner creates deterministic execution waves but does not execute arbitrary plugin code. EEE describes the target broker; it is not yet a general-purpose scheduler.
2. **Resource resolver:** no general mount/volume resolver was found that combines stable mount IDs, removable-media identity, permission state and per-task dependency impact. HEXA should implement this narrow missing capability.
3. **Resource monitor:** the initial browser prototype monitors user-granted directory handles only. OS-level volume events require native adapters.
4. **Snapshot import versus mount monitoring:** Repository Platform already copies selected checkout files into IndexedDB and detects project-stack signatures. This is a local snapshot, not a live mount handle or Git write-sync. HEXA's mount monitor complements it; do not rebuild its importer.
4. **RAG:** the generalized Knowledge Intelligence architecture remains a target; lexical/graph foundations exist, while vector and generalized MCP components are not universally implemented.
5. **Offline readiness:** the catalog is metadata-heavy. Runtime packages, OS toolchains, model weights, datasets and dependency closures require separate pinned acquisition and no-network tests.
6. **Artifact durability:** temporary Actions artifacts are not a long-term source vault. Use verified Release/object storage or the local Offline Vault and verify restore.
7. **EWAR integration:** its router existed and had focused tests but was not mounted by the main FastAPI application. This branch mounts it and adds a route-presence regression test.
8. **HEXA hosting:** this branch mounts the browser workbench at `/hexa` from the existing local API rather than requiring a separate web server.

## 5. Required execution topology

```mermaid
flowchart TB
  UI[HEXA HTML / PWA]
  API[EKTA Runtime API]
  EWAR[EWAR read-only facade]
  CAT[Canonical registries]
  DAG[Plugin Orchestration planner]
  POLICY[Existing policy / approval gates]
  SOURCE[SOURCE / RAKE]
  VAULT[Offline Vault / EAIR]
  CTX[UCM / Knowledge Intelligence]
  TERMUX[Termux MCP Bridge]
  WORKERS[WBR / UAPGE / JAF / domain adapters]
  UI --> API
  API --> EWAR
  API --> CAT
  UI --> DAG
  DAG --> POLICY
  POLICY --> WORKERS
  UI --> SOURCE
  SOURCE --> VAULT
  VAULT --> CTX
  UI --> TERMUX
  CTX --> UI
```

This is the integration target. Only the components explicitly described as implemented in the status table are callable today.

## 6. Reuse policy

- Reuse stable IDs, schemas, API routes, test fixtures and canonical owner boundaries.
- Add a new adapter only when a specific gap is evidenced.
- Never download every candidate automatically. Use task/domain profiles and pinned lock manifests.
- Download source archives as data; do not install, build or execute them during acquisition.
- Preserve upstream license, NOTICE, copyright and model/data terms.
- Keep large binaries outside ordinary Git history.
- Make indexes and projections rebuildable from source manifests and immutable revisions.
- Missing optional resources degrade only dependent tasks; startup and independent tasks remain available.
