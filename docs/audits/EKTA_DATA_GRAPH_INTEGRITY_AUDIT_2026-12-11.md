# EKTA Data and Graph Integrity Audit — 2026-12-11

**Audit ID:** EKTA-AUDIT-DATA-GRAPH-2026-12-11  
**Inspected revision:** `fb6cce379d17dffdf4dabf6e1a99088ef23cb5c0`  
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

**Remediation in this branch:** retain all candidate IDs per normalized label; mark collisions as `ambiguous_target`; do not assign a target ID when multiple candidates exist; expose candidate IDs and separate ambiguity counts.

### G-02 — Invalid predicates and target resolution were conflated

The previous status selection could report only one failure class. It did not expose predicate validity and target-resolution state as separate fields.

**Remediation in this branch:** add `predicate_valid`, `target_resolution`, `candidate_target_ids` and separate summary counters. A target can remain resolved even when its predicate is invalid, allowing both defects to be diagnosed.

### G-03 — Graph provenance is insufficient for evidence-grade traversal

Current node and edge projections carry source file paths, but do not yet bind each edge to a source span, claim/evidence record, extraction method, source revision or review state.

**Risk:** graph paths may be navigable without being sufficiently auditable for high-consequence decisions.

**Required next contract:** edge provenance must include source record ID, source path, source revision, relation extraction mode, evidence references, review status and optional source span. Missing provenance must be counted, not silently treated as verified.

## 5. Data integration risks

| ID | Finding | Severity | Required action |
|---|---|---|---|
| D-01 | Search coverage excludes several active repository areas | High | Add explicit per-root indexing policy and coverage metrics before expanding scope |
| D-02 | Graph covers concepts, not all typed repository artifacts | High | Introduce typed artifact inventory separately from canonical concept graph |
| D-03 | Domain-count documentation drifted from canonical registry | Medium | Corrected in this branch; add a registry-derived count validator |
| D-04 | Graph edge provenance is not evidence-grade | High | Version the edge contract and preserve source/evidence references |
| D-05 | Runtime graph summary did not distinguish ambiguous targets and invalid predicates | High | Corrected in this branch |
| D-06 | Search index and graph are independent projections with no shared coverage receipt | Medium | Generate a common repository snapshot manifest and per-projection coverage receipts |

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
| Taxonomy registry entry counts | PASS | Direct inspection of four canonical YAML registries |
| Search coverage inspection | PASS | `runtime/ekta_runtime/search.py`, `docs/REPOSITORY_COVERAGE.md` |
| Graph resolution defect inspection | PASS | `runtime/ekta_runtime/graph.py` |
| Alias collision regression tests authored | NOT RUN | Added to `tests/test_tools.py`; exact-head CI pending |
| Full repository analytics generation | NOT RUN | Requires running the repository toolchain against a clean checkout |
| Full graph export and edge metrics | NOT RUN | No generated graph output was available in this audit |
| Corpus-wide semantic duplicate analysis | NOT RUN | Requires a measured run and review of candidate clusters |

## 10. Active integration queue observed at inspected revision

- PR #114: orchestration baseline refresh; Draft. Its body records a base revision older than the inspected current main.
- PR #115: commercial evidence reconciliation; Draft. Its body records base `7159ec14...`, older than inspected current main `fb6cce3...`.
- PR #7: archive intake; Draft and blocked by incomplete archive transfer, provenance checks and canonical ID collision. Preserve staging and source hashes; do not merge or renumber.

These PRs must be refreshed against current main and revalidated on their exact heads before merge. This audit branch does not merge or close them.

## 11. Acceptance gates for the next implementation increment

- [ ] Exact-head CI passes for graph ambiguity tests and existing graph tests.
- [ ] Registry-count validation derives counts from canonical YAML rather than duplicated prose.
- [ ] Alias collisions are surfaced in a repository-wide identity report.
- [ ] Every graph edge has traceable provenance or an explicit missing-provenance state.
- [ ] A deterministic corpus inventory reports counts by root and record family.
- [ ] Search and graph coverage receipts are generated from the same source revision.
- [ ] No destructive deduplication, ID renumbering, bulk moves or unreviewed taxonomy changes.
- [ ] No vector database or hosted data service is added before baseline quality and retrieval evaluation.

**Determination:** EKTA has a viable Git-native foundation, but it is not yet a complete big-data analytics platform or a complete repository-wide knowledge graph. The immediate work is to harden identity resolution, unify measurable coverage, and build reproducible analytics projections without changing canonical source authority.


## 12. Post-inspection reconciliation — 2026-12-11

The preceding active-queue section is a historical snapshot at inspected revision `fb6cce379d17dffdf4dabf6e1a99088ef23cb5c0`; it is not the current PR inventory.

- Current mainline at this reconciliation: `1437143a965d863783cf622c87c784dfc4764568`.
- PR #115 (commercial evidence reconciliation) and PR #118 (integration coordination refresh) are merged.
- PR #116 (bounded processing adapters) remains OPEN / DRAFT. Exact-head EKTA validation passed on `4f17652597fd0dc6625c608ac7b068318979f808` (run `48708711877`), but code-review findings remain unresolved. CI success does not close those findings.
- PR #119 is the selected data/graph integrity change. Its prior head `6bc2b7653462e35add129a2de4389b314303f3cf` failed CI because the relationship-target quote-stripping expression contained an unterminated string literal. This has been corrected in the refreshed branch.
- PR #120 contains the same data/graph change set but lacks the double-quoted relationship-target regression test; it is superseded by #119 and should not be merged.
- PR #7 remains OPEN / DRAFT / BLOCKED because 14 archive records are still absent and the canonical identifier collision is unresolved.

## 13. Validation addendum

The prior exact-head CI run `48708965275` failed in `runtime/ekta_runtime/graph.py` at the relationship-target stripping expression. The failure caused import errors across 13 test modules; it was a syntax error, not a graph assertion failure. The expression is corrected in this branch and the refreshed exact head must pass CI before merge. The current corrected merge commit is `60278e2388e9dc343ffce5b2dd94b768b21d1a72`; validation on that revision is PENDING.
