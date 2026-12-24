# HEXA Repository Module Disposition

**Snapshot:** 2026-12-24  
**Source:** main-branch root inventory and subsystem ownership audit  
**Policy:** preserve canonical modules; route them through HEXA; prune only after dependency and ownership evidence.

## 1. Disposition classes

| Class | Meaning | Action |
|---|---|---|
| `CORE_KEEP` | Required for workbench runtime, orchestration, security, evidence, testing or governance | Keep and integrate |
| `ENGINE_INTEGRATE` | Domain-specific production engine, adapter, app or worker | Keep as a separately owned capability; expose through adapter contracts |
| `KNOWLEDGE_KEEP` | Atlas, research, reference, taxonomy, data or provenance content | Keep as indexed knowledge; do not load wholesale into model context |
| `PROJECT_TEMPLATE` | Example, prototype or user project that can become a template/worker test fixture | Keep isolated; do not auto-execute |
| `REVIEW_REQUIRED` | Ownership, data sensitivity, external dependency or license not yet resolved | No deletion or automatic packaging |
| `DELETE_CANDIDATE` | Proven duplicate or unused asset with no references, dependents or unique provenance | None confirmed in this audit |

## 2. Root-level disposition

| Root path | Disposition | HEXA integration |
|---|---|---|
| `.github/`, `.agents/`, `AGENTS.md` | CORE_KEEP | CI, agent package conventions, governance |
| `runtime/`, `orchestration/`, `registry/`, `execution-lab/` | CORE_KEEP | Runtime, capability/agent/plugin registries, deterministic planning |
| `tools/`, `scripts/`, `schemas/`, `tests/`, `workflows/` | CORE_KEEP | Worker adapters, validation, contracts and automation |
| `SOURCE/`, `sources/`, `resources/`, `manifests/`, `integrations/` | CORE_KEEP / REVIEW_REQUIRED | Source catalog, acquisition, external adapter and mount references |
| `architecture/`, `config/`, `governance/`, `enablement/` | CORE_KEEP | System contracts, policy and operational standards |
| `docs/`, `encyclopedia/`, `taxonomy/`, `catalogs/`, `maps/`, `references/` | KNOWLEDGE_KEEP | Searchable knowledge and domain references |
| `research/`, `data/`, `assets/`, `benchmarks/`, `decision-lab/` | KNOWLEDGE_KEEP / REVIEW_REQUIRED | Source evidence, datasets, benchmark fixtures and decision records |
| `apps/` | ENGINE_INTEGRATE | Atlas Explorer, Duality Observatory, EKTA World Retro and Repository Platform |
| `projects/` | ENGINE_INTEGRATE / PROJECT_TEMPLATE | JARYAN, Termux/MCP, creative, compute, vision, security, hardware and domain-specific production projects |
| `templates/`, `examples/` | PROJECT_TEMPLATE | Reusable scaffolds and regression fixtures |
| `cad/`, `rust/` | ENGINE_INTEGRATE / REVIEW_REQUIRED | Hardware CAD and compiled worker candidates |
| `upds/`, `.ekta/` | REVIEW_REQUIRED | Preserve until data classification, ownership and dependency references are inspected |
| Licensing, NOTICE, security and governance root files | CORE_KEEP | Mandatory provenance, policy and distribution constraints |

## 3. Domain project disposition

The current project directory contains distinct capability families rather than a single unrelated application set:

- **Software/build:** Build Your Own X Lab, Compute Engine, Hypercompress, Universal LocalOS.
- **Creative/media:** Creative Product Lab, FontLab, JARYAN Creative Studio, HDD Manual Scratch Instrument.
- **Mobile/runtime:** EMEW Android Workstation, JARYAN OS, JARYAN Workstation, Termux MCP Bridge.
- **Connectors/content:** Content Intelligence Engine, Instagram Content Intelligence, Social Platform Connectors.
- **Hardware/engineering:** SHEED Forge, UDDF, CAD PowerBox, Vision Intelligence Agent.
- **Security/identity:** Secure Network Runtime, Identity/Biometrics Defensive Security Atlas, Meysam Identity Vault.
- **Data/visual encoding:** QRX and related graph/QR work.

These are plausible worker engines, skill sources, knowledge domains or regression fixtures for the requested broad workbench. Their existence alone is not evidence that they should be deleted.

## 4. Pruning gate

A path can enter `DELETE_CANDIDATE` only when all checks pass:

1. No import, workflow, API, package, submodule or manifest reference.
2. No unique data, user asset, source provenance, license/NOTICE or evidence record.
3. No open PR, active branch or unresolved issue depends on it.
4. A replacement exists and passes equivalent tests, or the asset is a byte-identical duplicate.
5. The proposed deletion is recorded with exact paths, commit SHA and recovery reference.
6. The deletion is isolated in a reviewable commit and passes the full suite.

At this audit stage, **zero root-level deletion candidates are confirmed**. This is not a claim that every file is needed; it means no broad deletion is justified by the evidence collected so far.

## 5. Repository identity versus module identity

The GitHub repository can be renamed to `HEXA` without renaming every internal subsystem. Names such as EKTA Runtime, JARYAN, RAKE, WBR, UAPGE and JAF are module identities and should remain stable unless their own owners approve a separate migration. The repository name becomes the distribution boundary; module names preserve compatibility and provenance.
