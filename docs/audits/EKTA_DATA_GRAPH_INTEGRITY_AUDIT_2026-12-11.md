# EKTA Data and Graph Integrity Audit — 2026-12-11

**Document ID:** EKTA-AUDIT-DATA-GRAPH-2026-12-11  
**Inspected revision:** `1437143a965d863783cf622c87c784dfc4764568`  
**Scope:** canonical taxonomy, repository search coverage, typed graph construction, identity resolution, active integration state.  
**Method:** read-only inspection of repository files and GitHub metadata. Runtime corpus generation and CI were not executed in this audit.

## 1. Executive finding

EKTA already has meaningful foundations for canonical knowledge, taxonomy, identifier auditing, search, typed concept graph, subsystem integration and CI. The current constraint is not the absence of architecture. It is the gap between a broad multi-domain repository and narrower executable projections.

The current generic search is selective. The typed graph is a concept graph sourced only from `encyclopedia/concepts/`. It does not represent every specialist document, project, source, tool, standard, dataset, workstream, test or implementation. These limits are documented in the repository and must remain visible in product claims.

## 2. Registry profile

Counts below are direct counts of entries in the inspected canonical YAML registries:

| Registry | Entries | Interpretation |
|---|---:|---|
| Engineering territories | 26 | Top-level navigation/portfolio axis |
| Operational domains | 28 | Granular engineering classification axis |
| Engineering layers | 10 | System/abstraction axis |
| Knowledge types | 30 | Semantic record-kind vocabulary |
| Relationship predicates | 20 | Controlled typed-edge vocabulary |

**Confirmed documentation inconsistency:** README.md and docs/ENGINEERING_KNOWLEDGE_ORGANIZATION.md stated 25 operational domains; docs/REPOSITORY_MAP.md stated 26. The canonical `taxonomy/domains.yml` contains 28 entries. This change aligns those three descriptions to the registry; it does not add, remove or rename taxonomy IDs.

Territory, domain, layer and knowledge type are independent axes. A domain can map to multiple territories; the counts are not additive and must not be used as a single hierarchy.

## 3. Search and graph coverage

### Search

The generic search implementation indexes Markdown, YAML and JSON in these roots:

- `docs/`, `maps/`, `references/`, `research/`, `taxonomy/`, `schemas/`, `templates/`, `decision-lab/`, `workflows/`, `encyclopedia/`
- selected root files: `README.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `LICENSE-STATUS.md`, `CHANGELOG.md`

Canonical concept records are excluded from this generic document index and loaded through a separate concept path. Projects, runtime, architecture, integrations, orchestration, UPDS, tools, tests, scripts and examples are not generically indexed. This is a deliberate selective index, not repository-wide search.

### Graph

The current graph loader reads only top-level Markdown records in `encyclopedia/concepts/`. It extracts relationship lines under the Relationships section and resolves targets by canonical name, alias or ID.

Specialist atlases and project artifacts are not automatically represented as graph nodes. The current graph export is therefore a typed concept graph, not the complete EKTA knowledge graph.

## 4. Defects confirmed in graph identity resolution

### G-01 — Alias collision silently overwrote identity

The previous graph builder used a single-value dictionary for canonical names, aliases and IDs. If two concepts shared a normalized alias, the later record silently replaced the earlier one. A relationship could therefore resolve to the wrong concept while appearing valid.

**Risk:** incorrect edges, false dependency paths, misleading neighborhood queries and contaminated graph analytics.

**Remediation in this branch:** retain all candidate IDs per normalized label; mark collisions as `ambiguous_target`; do not assign a target ID when multiple candidates exist; expose candidate IDs and separate ambiguity counts. The new analytics projection reports alias collision clusters, isolated nodes, self-loops, duplicate edge IDs and taxonomy coverage.

### G-04 — Domain-to-territory crosswalk omitted an operational domain

The 28-domain registry included `identity-biometrics-forensics`, but no territory referenced it. The documentation and existing validator checked only that referenced domains existed; they did not check that every operational domain was mapped at least once.

**Remediation in this branch:** map the identity/biometrics/forensics domain to `security-safety-resilience`; extend the documentation validator and regression tests to reject unmapped domains. No domain ID was added, removed or renamed.

### G-02 — Invalid predicates and target resolution were conflated

The previous status selection could report only one failure class. It did not expose predicate validity and target-resolution state as separate fields.

**Remediation in this branch:** add `predicate_valid`, `target_resolution`, `candidate_target_ids` and independent summary counters. The existing `unresolved_edge_count` retains its prior meaning (all non-resolved edges); `unresolved_target_count`, `ambiguous_edge_count` and `invalid_predicate_count` provide the new breakdown. A target can remain resolved even when its predicate is invalid, allowing both defects to be diagnosed.

### G-03 — Graph provenance is insufficient for evidence-grade traversal

Current node and edge projections carry source file paths, but do not yet bind each edge to a source span, claim/evidence record, extraction method, source revision or review state.

**Risk:** graph paths may be navigable without being sufficiently auditable for high-consequence decisions.

**Required next contract:** edge provenance must include source record ID, source path, source revision, relation extraction mode, evidence references, review status and optional source span. Missing provenance must be counted, not silently treated as verified.

## 5. Data integration risks

| ID | Finding | Severity | Required action |
|---|---|---|---|
| D-01 | Search coverage excludes several active repository areas | High | Add explicit per-root indexing policy and coverage metrics before expanding scope |
| D-02 | Graph covers concepts, not all typed repository artifacts | High | Introduce typed artifact inventory separately from canonical concept graph |
| D-03 | Domain-count documentation drifted from canonical registry across active architecture and taxonomy documents | Medium | Corrected in this branch across active docs; dated historical audits and handoffs remain unchanged snapshots |
| D-04 | Graph edge provenance is not evidence-grade | High | Version the edge contract and preserve source/evidence references |
| D-05 | Runtime graph summary did not distinguish ambiguous targets and invalid predicates | High | Corrected in this branch |
| D-06 | Search index and graph are independent projections with no shared coverage receipt | Medium | Generate a common repository snapshot manifest and per-projection coverage receipts |
| D-07 | `identity-biometrics-forensics` existed in the domain registry but was not mapped to a territory | Medium | Mapped to `security-safety-resilience`; validator now rejects unmapped domains |

## 6. Target data architecture

Keep Git-native records canonical. Do not introduce a hosted database or replace canonical Markdown/YAML.

```text
Git canonical records
  ├─ taxonomy + schemas + canonical concepts
  ├─ source / claim / evidence / decision / test records
  └─ specialist subsystem artifacts
          |
          v
Deterministic ingestion and validation
  ├─ parser + schema validation
  ├─ identity and alias resolution
  ├─ taxonomy and reference integrity
  ├─ provenance and lifecycle validation
  └─ duplicate / ambiguity classification
          |
          v
Normalized typed record model
  ├─ stable record identity
  ├─ record kind and authority
  ├─ orthogonal taxonomy facets
  ├─ typed relationships
  └─ provenance and evidence state
          |
          +------------------+-------------------+------------------+
          v                  v                   v                  v
     Search index        Knowledge graph     Hierarchical views   Analytics
     lexical/faceted     typed nodes/edges   derived projections  quality/coverage
          |                  |                   |                  |
          +------------------+-------------------+------------------+
                                     |
                                     v
                         UI / API / CLI / AI retrieval
```

All indexes, graph exports, vector stores and analytics tables are derived, revision-scoped and rebuildable. They must never become competing canonical sources.

## 7. Analytics contract

The first analytics layer should be deterministic and explainable. Required measures:

1. **Corpus inventory:** tracked text files by root, extension, size band and record family; binary/generated/private exclusions.
2. **Taxonomy coverage:** record counts by territory/domain/layer/type, multi-axis coverage and unclassified share.
3. **Lifecycle maturity:** counts by PROPOSED, RESEARCHED, VERIFIED, IMPLEMENTED, VALIDATED, NOT_RUN, BLOCKED and DEPRECATED.
4. **Identity integrity:** duplicate IDs, duplicate canonical names, alias collisions, unresolved references and malformed records.
5. **Graph integrity:** node/edge counts, resolved/unresolved/ambiguous targets, invalid predicates, isolated nodes, self-loops and strongly connected components where meaningful.
6. **Evidence quality:** records without sources, claims without evidence, stale sources, missing license/access metadata and unsupported maturity transitions.
7. **Integration health:** duplicate capability ownership, dependency cycles, stale PR bases, overlapping paths and unresolved workstream dependencies.
8. **Temporal drift:** changes in record counts, taxonomy membership, edge status and maturity distribution by source revision.

Every metric must state its denominator, source revision, filters, exclusions and generation version. Do not infer semantic completeness from file counts.

## 8. Processing components and implementation sequence

| Component | Responsibility | Initial implementation |
|---|---|---|
| Repository inventory | Enumerate tracked records and file classes | Read-only Git index scanner |
| Record normalizer | Parse metadata and normalize identifiers/labels | Existing loaders plus versioned record adapters |
| Identity resolver | Exact ID, canonical name, alias and ambiguity resolution | Deterministic resolver with no silent winner |
| Integrity analyzer | Taxonomy, reference, provenance and duplicate checks | Reuse existing validators; add gap-specific tests |
| Graph builder | Typed directed graph with traceable edges | Existing graph module, hardened in this branch |
| Search builder | Lexical and faceted retrieval | Existing search module; expand roots only by policy |
| Analytics engine | Reproducible counts, distributions and drift | Python standard library first; optional DuckDB only after measured need |
| Projection store | Local queryable derived indexes | SQLite/FTS5 candidate; no canonical writes |
| Vector retrieval | Semantic candidate retrieval with source citations | Deferred until corpus, provenance and evaluation gates pass |

## 9. Execution and validation status

| Activity | Status | Evidence |
|---|---|---|
| GitHub repository and open PR inspection | PASS | Live repository metadata and PR search |
| Taxonomy registry entry counts | PASS | Direct inspection of canonical YAML registries |
| Domain-to-territory mapping completeness validator and regression test | NOT RUN | Implemented in `tools/validate_docs.py` and `tests/test_tools.py`; current exact-head CI is running |
| Search coverage inspection | PASS | `runtime/ekta_runtime/search.py`, `docs/REPOSITORY_COVERAGE.md` |
| Graph resolution defect inspection | PASS | `runtime/ekta_runtime/graph.py` |
| Alias collision and Unicode-normalization regression tests | NOT RUN | Added to `tests/test_tools.py` and `tests/test_analytics.py`; current exact-head CI is running |
| Deterministic analytics projection generation | NOT RUN | Added to CI with revision pinning and artifact upload; current exact-head run is in progress; metrics still require human review |
| Typed graph export and edge metrics | NOT RUN | Added to CI with revision pinning and artifact upload; current exact-head run is in progress |
| Corpus-wide semantic duplicate analysis | NOT RUN | Requires a measured run and review of candidate clusters |

## 10. Active integration queue observed

Current mainline snapshot: 1437143a965d863783cf622c87c784dfc4764568. Current open PR inventory at the time of this revision: #7, #121, #124, #127, #128 and #129.

- **PR #121:** current data-graph integrity and repository-analytics increment; exact-head CI in progress. Scope includes shared Unicode normalization, graph ambiguity states, taxonomy crosswalk checks and deterministic read-only analytics.
- **PR #127:** semantic relationship integrity validator; exact-head CI passed on its current head, but integration review requires it to reuse the shared normalizer introduced in #121.
- **PR #128:** source coverage discovery matrix; CI currently fails on missing class-D security coverage and missing canonical-domain/territory crosswalk. Keep open until both are corrected.
- **PR #124:** workstream registry and coordination refresh; exact-head validation pending after latest registry updates.
- **PR #129:** reference and engineering assurance schema; CI passed, but its base is a non-main processing-adapter stack and it lacks dedicated schema fixtures. Rebase before merge.
- **PR #7:** archive intake; Draft / BLOCKED. Only 1 of 15 source records is staged; EKTA-CON-000008 collides with the canonical Hardware Knowledge Atlas ID; source metadata is empty and the branch is stale. Preserve original bytes and hashes; do not merge or renumber.

Earlier attempts #116, #119, #122 and #123 were closed without merge and are superseded by current branches or remain blocked. Re-fetch exact heads and checks before any merge decision. This audit branch does not merge or close them.

## 11. Acceptance gates for the next implementation increment

- [ ] Exact-head CI passes for graph ambiguity tests and existing graph tests.
- [ ] Registry-count validation derives counts from canonical YAML rather than duplicated prose.
- [ ] Alias collisions are surfaced in a repository-wide identity report using the shared Unicode/Persian normalization helper across search, graph and analytics.
- [ ] Every graph edge has traceable provenance or an explicit missing-provenance state.
- [ ] A deterministic corpus inventory reports counts by root and record family, with explicit selective-index exclusions.
- [ ] Search and graph coverage receipts are generated from the same source revision.
- [ ] No destructive deduplication, ID renumbering, bulk moves or unreviewed taxonomy changes.
- [ ] No vector database or hosted data service is added before baseline quality and retrieval evaluation.

**Determination:** EKTA has a viable Git-native foundation and now includes a first deterministic, read-only analytics projection. It is not yet a complete big-data analytics platform or repository-wide knowledge graph. The immediate next work is to execute the analytics CLI on exact main, review its measured corpus output, extend typed artifact coverage under schemas, and add evidence-grade edge provenance without changing canonical source authority.


## 12. Analytics implementation addendum — mainline continuation

**Implementation branch:** `feat/ekta-analytics-inventory-mainline-2026-12-11`  
**Port base:** current `main` at `3cb231defecd012bcc6139142e7f9e9e92fc9deb`  
**Scope:** additive continuation after the original data/graph integrity changes were merged in PR #121.

The deterministic analytics projection now additionally reports:
- Git-tracked file count and working-tree byte total, grouped by repository root and file extension;
- concept classification rates by domain, layer and knowledge type;
- duplicate concept/node/edge identifiers and dangling graph endpoints;
- resolved-edge rate and edge source-file provenance completeness;
- an explicit tracked-file inventory status and limitation note.

The inventory uses `git ls-files -z`; it counts tracked paths only, does not read file contents, and excludes untracked/generated artifacts. The generic document search remains selective and is not represented as full repository search.

CI concurrency now avoids cancelling an in-progress full validation run during successive branch updates. The exact-head workflow and runtime test suite must still pass before the new increment is considered validated. No merge is performed by this addendum.


## 13. Measured repository baseline

**Source revision:** `8153001ad93c0e73884b8df39dcb7f286b4ecd4b`  
**Workflow run:** `48718672006` — successful  
**Artifact:** `ekta-graph-analytics-8153001ad93c0e73884b8df39dcb7f286b4ecd4b`

### 13.1 Repository inventory

| Metric | Measured value |
|---|---:|
| Git-tracked paths | 787 |
| Regular tracked files | 785 |
| Tracked directory paths (submodule entries) | 2 |
| Missing worktree paths | 0 |
| Working-tree bytes across regular tracked files | 3,741,570 |
| Indexed documents | 453 |
| Canonical concepts | 35 |
| Searchable items (concepts + indexed documents) | 488 |

Largest tracked roots by path count: `docs/` 307, `projects/` 107, `encyclopedia/` 91, `runtime/` 57, `tests/` 53, `schemas/` 43. The inventory includes two submodule directory entries; it does not recursively count their nested repository files. The generic document index remains selective and must not be conflated with all 785 tracked files.

### 13.2 Taxonomy coverage

| Registry / measure | Value |
|---|---:|
| Territories | 26 |
| Operational domains | 28 |
| Engineering layers | 10 |
| Knowledge types | 30 |
| Relationship predicates | 20 |
| Domains without a territory | 0 |
| Concept records with domain classification | 100% |
| Concept records with layer classification | 100% |
| Concept records with knowledge-type classification | 100% |

Classification rates measure field presence, not semantic correctness of each assignment. Domain/territory mapping completeness is a separate structural check.

### 13.3 Graph integrity

| Metric | Measured value |
|---|---:|
| Nodes | 35 |
| Edges | 28 |
| Resolved edges | 2 |
| Unresolved edges | 26 |
| Ambiguous targets | 0 |
| Invalid predicates | 0 |
| Isolated nodes | 28 |
| Duplicate concept IDs | 0 |
| Duplicate node IDs | 0 |
| Duplicate edge IDs | 0 |
| Alias collision clusters | 0 |
| Dangling source endpoints | 0 |
| Dangling target endpoints | 0 |
| Edges with source-file path | 100% |
| Resolved-edge rate | 7.14% |

The 26 unresolved targets are not automatically 26 missing concepts. Inspection of the generated graph shows that several relationship values are descriptive phrases (for example, resource/state descriptions or context-dependent roles), while others may represent concepts not yet registered. The next graph increment must classify target intent explicitly before attempting bulk concept creation or changing relationship semantics.

The 100% edge provenance metric here means only that every edge carries a source-file path. It does **not** mean source spans, source revision, evidence references or human review state are complete.

### 13.4 Engineering decision

The measured bottleneck is semantic graph coverage and edge target quality, not raw repository size. Prioritize:
1. explicit relationship target kinds (canonical concept, external entity, descriptive role/value, unresolved candidate);
2. source-span and revision-bound edge provenance;
3. graph expansion to governed artifact types only after schema and identity contracts exist;
4. measured retrieval evaluation before adding vector infrastructure.

Do not convert descriptive relationship values into canonical concepts by heuristic or bulk generation. Preserve the current canonical source authority and expose unresolved candidates for reviewed classification.
