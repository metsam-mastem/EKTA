# OMNIMIND — Brain, Graph, Memory and Database Crosswalk

**Document ID:** EKTA-OMNI-MEMORY-0001  
**Version:** 0.1.0  
**Status:** DESIGN CROSSWALK; NOT A CLAIM OF A DEPLOYED OMNIMIND DATABASE

## 1. Decision: one brain, existing EKTA authorities

OMNIMIND must not create an independent master taxonomy, resource catalog, graph engine, memory database, agent registry or execution ledger.

Its "brain" is a composed logical system:
- SOURCE is authoritative for external source/artifact identity and acquisition state.
- UCM is authoritative for durable memory records, transformations, provenance and temporal/episodic/semantic/procedural memory.
- EKTA canonical taxonomy and typed graph remain authoritative for concepts and relations.
- Knowledge Intelligence owns retrieval architecture and future RAG adapters.
- Agent Ecosystem owns the OMNIMIND agent identity and task profile.
- Plugin Orchestration owns capability grants, workflow planning and execution authorization.
- EKTA Runtime/evidence contracts own run traces, results and audit references.
- Artifact vault owns the original bytes; Git owns manifests, code, schemas and reviewed project records.

OMNIMIND is the cognitive and operational role that queries and composes these authorities.

## 2. Logical memory classes

| Memory class | Example | Canonical home |
|---|---|---|
| Source memory | Upstream URL, publisher, release, commit, license | SOURCE resource/source record |
| Artifact memory | File path/object key, SHA-256, size, media type | Artifact manifest and vault |
| Semantic memory | What a tool does, platform support, concepts | UCM + canonical concept records |
| Procedural memory | How to install/build/repair a specific version | UCM procedural record linked to tested procedure artifact |
| Episodic memory | Install attempt, build run, error, outcome | Runtime job/evidence ledger + UCM event reference |
| Compatibility memory | Product/version ↔ OS/architecture/runtime | Typed graph relation + evidence |
| Dependency memory | Package A depends on B at version range | Dependency manifest/graph projection |
| Quality memory | Test suite, result, environment, exact commit | Evidence ledger and test artifact |
| Gap memory | Unknown skill, missing package, missing adapter | UCM unresolved-gap record and SOURCE discovery queue |
| Governance memory | Approval, license decision, security exception | Existing approval/audit records |

These are logical record types and relations. They are not ten new independent databases.

## 3. Minimum record envelope

Every OMNIMIND memory item should map to the existing UCM memory envelope:
- UCM record ID and schema version.
- record_type and memory_class.
- canonical identity and aliases when applicable.
- content or payload_ref to immutable artifact.
- provenance source IDs and transformation IDs.
- typed relations.
- epistemic status: observed, reported, inferred, hypothesized, verified, disputed, refuted or unknown.
- integrity digest.
- lifecycle: active, superseded, deprecated, archived or quarantined.
- temporal validity and recorded timestamps.

For operational procedures, add structured attributes in the UCM extension payload:
- procedure_id and procedure_version;
- target platform/version/architecture;
- input requirements and preflight checks;
- exact commands or native adapter reference;
- required capabilities and approvals;
- expected outputs and postconditions;
- timeout/resource/network limits;
- rollback/compensation plan;
- test cases and evidence references;
- last_verified_at and revalidation trigger.

Do not store secrets, private credentials or tokens in memory records.

## 4. Database mapping

The UCM reference SQLite schema already sketches:
- \`ucm_sources\` for source identity and rights metadata;
- \`ucm_memories\` for canonical memory payloads;
- \`ucm_claims\` for source-anchored claims and epistemic state;
- \`ucm_relations\` for typed edges;
- \`ucm_provenance\` for transformations and agent/tool activity;
- \`ucm_versions\` for immutable record snapshots;
- \`ucm_jobs\` for ingestion-stage state;
- \`ucm_memory_fts\` for lexical retrieval.

**Critical limitation:** \`docs/UCM/reference/sqlite-schema.sql\` explicitly labels itself a proposal not yet wired into runtime. Do not describe these tables as a production database until the runtime migrations, repository integration, backup and tests prove it.

OMNIMIND should first map its data onto these UCM concepts and extend the canonical UCM schema through reviewed migrations only when a genuine missing field is demonstrated. Do not create \`omnimind.db\` as a parallel authority.

## 5. Graph model

Minimum node types:
- Resource
- Artifact
- Product
- Package
- SourceRepository
- Release
- Platform
- Architecture
- Runtime
- Dependency
- Capability
- Procedure
- Test
- ExecutionRun
- Evidence
- LicenseDecision
- Agent
- UnresolvedGap

Minimum typed relations:
- \`published_by\`
- \`has_release\`
- \`contains_artifact\`
- \`built_from\`
- \`requires\`
- \`compatible_with\`
- \`provides_capability\`
- \`installed_by\`
- \`verified_by\`
- \`executed_in\`
- \`derived_from\`
- \`supersedes\`
- \`conflicts_with\`
- \`duplicates\`
- \`blocked_by\`
- \`learned_from\`

Every edge must have provenance, source revision, observation date and verification status. A compatibility edge without a tested environment is a candidate/inference, not a verified fact.

## 6. Retrieval plan

The first production-useful brain should be lexical + metadata + typed relations. Vector retrieval is optional and must be justified by benchmark results.

Query pipeline:
1. Resolve intent and platform scope.
2. Enforce access/rights policy before retrieval.
3. Search resource metadata and exact identifiers.
4. Search lexical index for docs, error messages and procedures.
5. Expand bounded graph relations for dependencies, compatibility and provenance.
6. Optionally add vector retrieval/reranking when a measured benchmark shows improvement.
7. Deduplicate and detect conflicts/supersession.
8. Return compact evidence package with source locators, revision, digest and epistemic state.
9. Abstain if no verified procedure or compatible artifact exists.
10. Record retrieval trace and user outcome.

Measure precision@k, recall@k, nDCG, citation/locator validity, stale-memory rate, conflict handling, cross-project leakage and bytes/tokens per successful task.

## 7. Learning loop and promotion states

\`UNKNOWN → DISCOVERED → SOURCED → RIGHTS_REVIEWED → PINNED → ACQUIRED → HASH_VERIFIED → PARSED → INDEXED → UNDERSTOOD → PROCEDURE_DRAFTED → SANDBOX_TESTED → VERIFIED → OPERATIONAL\`

Failure branches:
- \`BLOCKED\`: missing approval, license, artifact, hardware, permission or adapter.
- \`CONFLICT\`: incompatible claims or versions require adjudication.
- \`REJECTED\`: unsafe, invalid, unlicensed or unusable.
- \`STALE\`: source/version/security evidence expired.
- \`SUPERSEDED\`: replaced by a newer reviewed procedure/artifact.

A new document or successful parse may move a record to INDEXED, never directly to VERIFIED. A single successful run is not sufficient for broad cross-platform claims.

## 8. Brain capacity and performance measurement

Do not size the knowledge database from raw corpus bytes alone. Run a representative 1% stratified sample across source code, docs, installers, archives, models, images, audio and video.

Measure:
- file count and median/95th percentile file size;
- text extraction yield and parser failures;
- chunks per GB and tokens per chunk;
- bytes per metadata record;
- vector bytes per chunk and ANN index overhead;
- graph nodes/edges and provenance overhead;
- cold/warm query latency;
- ingestion throughput and CPU/RAM peak;
- rebuild time from canonical inputs;
- restore time and integrity success.

For a 768-dimensional FP16 embedding, raw vector storage is 1,536 bytes per chunk before ANN/index overhead. At 100 million chunks this is about 154 GB raw; at 1 billion chunks about 1.54 TB raw. These are arithmetic examples, not estimates of EKTA's actual chunk count.

The original 100-TB vault, derived text, indexes, model weights, caches and backups must be budgeted separately. Keep indexes rebuildable and use tiered storage; do not load the entire graph or vector index into RAM.

## 9. Backup and restore boundary

A complete OMNIMIND recovery set includes:
- artifact object store and immutable object manifests;
- SOURCE registries and approved acquisition locks;
- UCM canonical records and migrations;
- canonical graph records and relation definitions;
- procedure artifacts and exact toolchain locks;
- model/runtime manifests;
- encryption key recovery procedure (never store keys beside backups);
- derived index rebuild recipes;
- restore test report.

A backup is not valid until an isolated clean environment restores a sample and verifies hashes, references, procedure availability and one end-to-end install/build workflow.

## 10. Acceptance gates

1. No parallel master database/registry introduced.
2. Every memory item traces to a source, run or approved user decision.
3. Every graph edge has a declared type and provenance.
4. Conflict and stale states remain queryable.
5. UCM schema/runtime compatibility is tested before storing canonical records.
6. FTS and graph retrieval return locators that resolve.
7. Vector indexes remain optional and rebuildable.
8. Cross-project and private-data isolation tests pass.
9. Full backup and restore are demonstrated before claiming durable 100-TB memory.
10. No capability is labelled learned/operational solely because a model can describe it.
