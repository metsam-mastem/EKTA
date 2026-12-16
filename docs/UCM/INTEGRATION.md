# UCM Integration Contract for EKTA

**Document ID:** EKTA-UCM-INTEGRATION-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Ownership

UCM owns the universal memory envelope, source-preserving ingestion, canonicalization activities, memory-specific provenance/versioning contracts and interchange package.

Existing EKTA systems retain ownership of:
- Master territories, domains, layers, knowledge types and relation vocabularies.
- Canonical engineering concept records and their identifiers.
- Existing graph builder and graph semantics.
- Existing repository search/index coverage.
- Knowledge Intelligence retrieval and MCP boundaries.
- Project governance, licenses, security and CI.

## 2. Integration rules

1. Reference existing taxonomy IDs; do not clone registries.
2. Use existing relation predicates where semantically appropriate; submit new predicates through taxonomy governance.
3. Link UCM records to concept IDs, source IDs, project IDs and evidence IDs using stable references.
4. Integrate graph and search through adapters; never fork their authority.
5. Keep UCM memory records distinct from engineering concept records.
6. RAG retrieves authorized evidence; UCM governs memory representation and provenance. Neither replaces the other.
7. Generated indexes identify source revision and generator version.
8. Private memory payloads remain local/private; repository commits contain only approved technical artifacts.

## 3. Initial adapters

- Taxonomy adapter: resolve and validate domain/layer/type identifiers.
- Relation adapter: validate predicates against `taxonomy/relations.yml`.
- Graph adapter: map approved UCM relations into the existing graph service.
- Search adapter: expose canonical text/metadata to existing search with explicit coverage reporting.
- Knowledge Intelligence adapter: provide source-linked, permission-filtered retrieval records.
- Git adapter: publish reviewed standards, schemas and code only.

## 4. Proposed repository map entry

Area ID: `universal-canonical-memory`  
Paths: `docs/UCM/`, `schemas/ucm/`, future `runtime/ekta_runtime/ucm/`, future `tests/ucm/`  
Role: universal memory representation, source-preserving canonicalization and interchange.  
Authority: UCM record contract and adapters; subordinate to EKTA's master taxonomy, graph, search, evidence and governance owners.

## 5. Acceptance

A change is integrated only when identifiers, relations, provenance, search/graph coverage and privacy boundaries are validated and documented. Presence in the map is not proof of implementation.
