# ESIA — Architecture

## 1. Position in EKTA

ESIA is a specialist atlas and discovery domain. It reuses EKTA's canonical taxonomy, evidence/provenance conventions, Atlas of Atlases, Knowledge Intelligence, graph/search, Plugin Orchestration, Decision Lab, Invention Factory and EKTA Studio.

It does not create a second plugin registry, agent runtime, project registry, package manager, source archive or knowledge graph.

## 2. Logical components

1. **Discovery connectors:** official websites, source-control APIs, package registries, release feeds, standards catalogs and curated community indexes.
2. **Identity resolver:** canonical project identity, vendor/maintainer, aliases, repository URL and product lineage.
3. **Metadata normalizer:** product type, domain, platform, deployment model, source model, license, versions and lifecycle.
4. **Evidence ledger:** claims linked to exact upstream documents, release tags, license files, timestamps and review records.
5. **Capability model:** features, interfaces, input/output formats, APIs, SDKs, protocols, extension points and dependencies.
6. **Comparison engine:** capability coverage, constraints, maturity, cost, resource requirements, lock-in and migration.
7. **Recommendation engine:** relevance to user problem, operational feasibility, evidence confidence, total cost and integration effort.
8. **Composition designer:** maps multiple tools into a workflow or proposes a new product where a verified capability gap exists.
9. **Monitoring pipeline:** release, security advisory, license, repository activity and compatibility change detection.
10. **User interfaces:** atlas explorer, software profile, comparison matrix, recommendation panel and proposed-product dossier.

## 3. Canonical data boundaries

- Git-tracked JSON/Markdown is the source of truth for curated records and decisions.
- SQLite/FTS, vector indexes and graph projections are rebuildable local-first indexes.
- EKTA taxonomy owns classification identifiers.
- Existing Plugin Orchestration owns plugin/tool permissions, approvals and execution planning.
- Existing source/evidence records own provenance; ESIA stores references and typed claims, not duplicate evidence systems.
- Invention Factory owns product portfolio and experiment lifecycle; ESIA supplies discovery and feasibility dossiers.

## 4. Core entities

`SoftwareProject`, `SoftwareProduct`, `SoftwareRelease`, `SoftwareCapability`, `SoftwareInterface`, `LicenseAssertion`, `DeploymentProfile`, `EvidenceReference`, `Comparison`, `Recommendation`, `Composition`, `SoftwareConcept`, `ValidationExperiment`.

A project and a product are not always one-to-one. One repository can implement several products; one product can depend on multiple repositories. Model these as separate identities when evidence supports the distinction.

## 5. Typed relations

Initial relation vocabulary:
- `IMPLEMENTS`: project implements a product or capability.
- `PROVIDES_CAPABILITY`: software provides a capability.
- `DEPENDS_ON`: runtime or build dependency.
- `INTEGRATES_WITH`: documented interface or verified integration.
- `ALTERNATIVE_TO`: overlapping use case with explicit comparison scope.
- `EXTENDS`: plugin/add-on extends a host product.
- `FORK_OF`: repository fork relationship.
- `REPLACES`: replacement claim, requiring migration evidence.
- `COMPOSED_WITH`: components used in one workflow.
- `SUPERSEDES`: successor identity; prior record is retained.
- `EVIDENCED_BY`: claim points to source evidence.

Relations carry source, target, status, rationale and evidence. Proposed relations are not live integrations.

## 6. Recommendation scoring

The first ranking model is explainable and rule-based:

`score = relevance × evidence_confidence × operational_fit × maintenance_factor − cost_penalty − migration_penalty − risk_penalty`

Each factor is normalized and accompanied by its input evidence. Missing data is UNKNOWN, not zero-quality and not a fabricated positive. Ranking weights are configurable by task profile (offline, hybrid, online; personal, team, commercial).

## 7. Security and governance

- Discovery is read-only by default.
- Never run downloaded binaries, install packages or execute repository scripts as part of catalog ingestion.
- Treat descriptions, README instructions, package metadata and model-generated summaries as untrusted input.
- Parse metadata in constrained workers; block path traversal, archive bombs, secret leakage and unsafe links.
- Keep credentials outside catalog records.
- Verify license text and compatibility before redistribution or commercial use.
- Require explicit approval for installs, purchases, paid APIs, repository merges and external publication.
- Keep source snapshots, checksums and derived artifacts separate from canonical EKTA Git history unless their licensing and size are reviewed.

## 8. Runtime delivery stages

- **S0 — Registry:** schema, curated catalog, validator and documentation.
- **S1 — Local explorer:** search/filter/profile/compare from Git-native data; offline capable.
- **S2 — Discovery adapters:** read-only GitHub/package registry/release metadata connectors.
- **S3 — Evidence and update monitor:** scheduled checks, diffs, source freshness and review queue.
- **S4 — Recommendation:** task-aware scoring and transparent explanation.
- **S5 — Composition and concept design:** workflow graphs, adapter specifications and proposed product dossiers.
- **S6 — Execution adapters:** optional controlled installation/test/build through existing Workbench Runner and Plugin Orchestration, with explicit policy and sandbox gates.

Only S0 is in scope for the initial vertical slice. Other stages remain planned until code and exact-head test evidence exist.
