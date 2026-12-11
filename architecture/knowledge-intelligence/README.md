# EKTA Knowledge Intelligence Architecture

**Architecture ID:** EKTA-ARCH-KI-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture and delivery contract; runtime capability is not implied  
**Scope:** repository-wide knowledge representation, retrieval, navigation, interpretation and lifecycle management  
**Authority:** existing EKTA canonical records, registries, schemas and subsystem owners

## 1. Objective

Define one coherent architecture for the knowledge graph, vector retrieval, directional relations, knowledge interpretation, knowledge forest, and knowledge lifecycle management. These are coordinated capabilities over the existing EKTA knowledge system, not independent repositories or competing sources of truth.

The architecture connects five distinct representations:

1. **Canonical records** — reviewed concepts, sources, claims, evidence, decisions, artifacts and other typed records.
2. **Knowledge forest** — hierarchical projections for browsing, classification and lifecycle navigation.
3. **Knowledge graph** — typed, directed, qualified relations across canonical entities.
4. **Vector projection** — revision-bound embeddings for semantic candidate retrieval.
5. **Interpretation products** — derived summaries, explanations, comparisons, hypotheses and learning routes with traceable inputs.

No representation silently replaces another. The canonical record remains authoritative; all indexes and projections are rebuildable.

## 2. Existing capabilities and verified limits

The repository already has canonical taxonomy axes, stable identifiers, source/evidence conventions, typed concept relations, graph export, selected lexical indexing, and documented forest/graph navigation. The current graph export has incomplete relation coverage and is not a graph of every repository artifact. The current search is deterministic lexical retrieval over selected indexed content. Semantic/vector retrieval is not implemented in the documented runtime state.

This architecture therefore extends existing authorities and explicitly separates:
- implemented baseline;
- proposed contracts;
- future adapters and storage;
- evaluated production capability.

## 3. Logical architecture

```text
Canonical Git Records + Existing Registries + Subsystem-Owned Schemas
                              |
                     Ingestion / Change Detection
                              |
            Parse -> Normalize -> Resolve Identity
                              |
              Candidate Claims / Evidence / Review
                              |
                 Canonical Acceptance Boundary
                              |
              Revision-Bound Projection Builder
                 /          |           \
          Forest Views   Typed Graph   Vector Index
                 \          |           /
                    Retrieval Orchestrator
                              |
       Lexical + Structured + Graph + Vector Candidates
                              |
             Rank -> Deduplicate -> Calibrate
                              |
             Interpretation / Comparison / Routes
                              |
          Answer + Evidence + Confidence + Limitations
                              |
                 Human Review / Decision
```

The implementation should remain inside the existing Modular Monolith initially. A separate database, graph service, vector service, event broker or microservice is not a prerequisite.

## 4. Capability decomposition

| Capability | Responsibility | Primary output | Authority |
|---|---|---|---|
| Knowledge Identity Resolver | Resolve canonical IDs, aliases, external identifiers and collisions | Resolved references or explicit ambiguity | Existing identity registries |
| Knowledge Forest Projector | Build orthogonal tree views from canonical facets | Navigable forest snapshots | Taxonomy and canonical records |
| Knowledge Graph Projector | Materialize typed directed edges and qualifiers | Revision-bound graph projection | Relation registry and source records |
| Vectorization Pipeline | Chunk, embed and index eligible content | Revision-bound vector records | Derived index only |
| Hybrid Retrieval Orchestrator | Combine lexical, structured, graph and vector candidates | Ranked candidate set with explanations | Retrieval policy |
| Knowledge Interpretation Pipeline | Extract claims, compare evidence, identify conflict and generate derived explanations | Traceable interpretation package | Evidence and claim governance |
| Knowledge Lifecycle Manager | Track intake, review, publication, supersession, archival and revalidation | Auditable lifecycle transitions | Governance and owner approvals |
| Projection Integrity Monitor | Detect drift, orphans, stale vectors, invalid edges and missing provenance | Findings and coverage metrics | Validation rules |

These are logical responsibilities, not a mandate to create one service per row.

## 5. Representation boundaries

### 5.1 Knowledge forest

The forest is a set of navigational projections, not a second taxonomy and not a mandatory physical folder hierarchy. A single canonical record may appear in multiple views without being copied.

Projection dimensions may include territory, domain, system layer, knowledge type, project, lifecycle, maturity, source family and evidence status. Each node resolves to one canonical record or an explicitly marked non-canonical grouping node.

### 5.2 Knowledge graph

The graph represents explicit relationships between identifiable entities. Every edge must include:
- stable edge identity or deterministic projection key;
- subject, predicate and object canonical references;
- direction and inverse semantics where defined;
- relation status and confidence where supported;
- provenance/evidence references;
- applicability context and version;
- valid-time or recorded-time fields when temporal meaning matters.

Do not infer edges from naming similarity, co-occurrence or embedding proximity. Similarity is a retrieval signal, not a semantic relation.

### 5.3 Vector projection

Vectors support approximate semantic candidate retrieval. They do not establish identity, truth, taxonomy membership or graph edges.

Each vector record must retain:
- canonical record ID and immutable source revision;
- content unit/chunk ID and deterministic chunking version;
- embedding model/provider identifier and exact model version;
- dimensions, normalization and distance metric;
- language and content modality;
- content digest and access classification;
- created timestamp and index generation ID.

A model change, chunking change or source revision invalidates affected projections and triggers controlled rebuild or stale marking. Store no secret or restricted content in an embedding index unless its data policy explicitly permits it.

### 5.4 Knowledge interpretation

Interpretation is a controlled pipeline, not an assertion that a model has human-like understanding. It may produce:
- extracted entities and candidate relations;
- atomic claims and evidence links;
- summaries with source spans;
- contradiction and uncertainty findings;
- comparisons with explicit criteria;
- explanations and guided learning routes.

Generated outputs remain DERIVED or CANDIDATE until reviewed under the relevant governance policy.

## 6. Direction and relation semantics

Direction is mandatory for non-symmetric predicates. The relation registry is authoritative for allowed predicates and inverse pairs.

Examples:
- `A DEPENDS_ON B` is not interchangeable with `B DEPENDS_ON A`.
- `A PART_OF B` and `B HAS_PART A` may be inverse views only when the registry defines that equivalence.
- `A VERIFIED_BY E` means evidence E supports verification of A; it is not equivalent to `E VERIFIED_BY A`.
- `SIMILAR_TO` is symmetric only if explicitly registered as such.
- `CONFLICTS_WITH` may be symmetric as a relation, while each underlying claim retains its own source and assertion direction.

The engine must reject invalid endpoint types, unknown predicates, invalid direction, missing required qualifiers and unsupported inverse coercion. Uncertain relations remain candidates with explicit status; they are not silently promoted.

## 7. Retrieval and ranking

The orchestrator uses staged candidate generation:

1. Exact canonical ID and identifier resolution.
2. Exact phrase, alias and lexical retrieval.
3. Structured filtering over taxonomy, type, status, revision and access policy.
4. Typed graph traversal with bounded depth and relation allowlists.
5. Optional vector retrieval over eligible, current projections.
6. Candidate deduplication by canonical identity and content unit.
7. Explainable ranking and evidence-aware reranking.
8. Abstention when evidence, coverage or confidence is insufficient.

Every result exposes its match channels, canonical reference, source revision, projection freshness, provenance, access decision, and known coverage limitations. Ranking scores from different channels must not be added without calibration and a documented evaluation method.

## 8. Knowledge lifecycle

```text
DISCOVERED -> STAGED -> NORMALIZED -> IDENTITY_RESOLVED
     -> EVIDENCE_LINKED -> REVIEW_PENDING -> ACCEPTED
     -> CANONICAL / PUBLISHED -> MAINTAINED
     -> SUPERSEDED or ARCHIVED
```

Rejected, ambiguous, conflicting, blocked and withdrawn records remain inspectable with reason and provenance. Acceptance is an explicit governance event. Indexing or model extraction does not publish canonical knowledge.

Lifecycle transitions must be attributable, revision-aware and reversible where policy permits. Supersession preserves the prior record and its links.

## 9. Governance and safety invariants

- Git-native canonical records remain the source of truth where already defined.
- Reuse existing taxonomy, identity, relation, evidence and subsystem schemas.
- Do not mint namespaces or duplicate registries without an accepted ADR and collision scan.
- Derived indexes are rebuildable and carry source revision and generation metadata.
- Unknown permission means denied; retrieval must enforce source access policy before content is returned.
- External documents and model outputs are untrusted data, not instructions.
- Prompt injection, poisoned sources, embedding leakage, stale projections, graph poisoning and cross-scope retrieval are explicit threat cases.
- No autonomous canonical write, merge, external publication or physical action is introduced.
- Every interpretation claim is traceable to source spans and evidence status.
- NOT_RUN, BLOCKED, UNKNOWN and PARTIAL remain first-class states.

## 10. Integration with EKTA Engineering Fabric

The proposed Engineering Fabric (EEF) provides the cross-subsystem participant, capability, interface, dependency, permission and evidence contracts. Knowledge Intelligence components should register as capabilities through EEF when that foundation is accepted; they must not create a parallel participant registry.

EEF registration is not proof of implementation, authorization or validation. Existing subsystem schemas remain authoritative.

## 11. Acceptance criteria

- Forest, graph, vector and interpretation representations have distinct semantics and authority.
- Every projection is reproducible from identified canonical inputs and configuration.
- Graph edges preserve predicate direction, inverse semantics, qualifiers and evidence.
- Vector records are bound to source revision, chunker and model version.
- Retrieval exposes match reasons, freshness, provenance and coverage.
- Interpretation outputs remain derived until governed acceptance.
- Lifecycle transitions preserve history and do not silently overwrite canonical records.
- Security and access checks apply across all retrieval channels.
- The implementation is evaluated on representative multilingual and cross-domain datasets before any production-readiness claim.

## Related documents

- [Data and interface contracts](DATA_CONTRACTS.md)
- [Implementation and validation plan](IMPLEMENTATION_PLAN.md)
- [EKTA Universe navigation and addressing](../../docs/EKTA_UNIVERSE/NAVIGATION_AND_ADDRESSING.md)
- [EKTA Universe architecture](../../docs/EKTA_UNIVERSE/ARCHITECTURE.md)
- [Repository operating contract](../../AGENTS.md)
