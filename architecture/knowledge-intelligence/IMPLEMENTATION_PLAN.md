# Knowledge Intelligence — Implementation and Validation Plan

Document ID: EKTA-KI-PLAN-0001  
**Status:** PROPOSED — no runtime implementation is claimed  
**Version:** 0.1.0  

## 1. Delivery strategy

Implement incrementally inside the existing EKTA Modular Monolith and repository/runtime boundaries. Reuse the canonical repository facade, taxonomy registries, concept relation registry, evidence/provenance structures, current lexical search, graph export and validation utilities.

Do not select a graph database or vector database before workload measurement. Start with rebuildable local projections and adapter interfaces. Storage selection is an ADR gate, not an assumption.

## 2. Work packages

| ID | Work package | Deliverables | Exit criteria |
|---|---|---|---|
| KI-01 | Authority and coverage inventory | Existing schema/registry map; record-family coverage baseline | No duplicate authority; gaps quantified |
| KI-02 | Identity and normalization | Alias resolution, canonical reference checks, ambiguity report | Stable IDs preserved; collision tests pass |
| KI-03 | Forest projection | Axis-driven forest snapshots and navigation API | Multi-view projection without duplicate canonical records |
| KI-04 | Graph projection | Typed directed edge projection and bounded traversal | Predicate/direction/type/provenance tests pass |
| KI-05 | Vector retrieval | Embedding adapter, chunk manifest, vector index adapter | Revision invalidation, access filtering and rebuild tests pass |
| KI-06 | Hybrid retrieval | Candidate fusion, deduplication, calibrated ranking, abstention | Benchmarked against lexical baseline |
| KI-07 | Interpretation pipeline | Claim extraction, source spans, conflict and uncertainty reports | Traceability and human-review gates pass |
| KI-08 | Lifecycle management | Intake/review/acceptance/supersession state transitions | Immutable history and authorization tests pass |
| KI-09 | Quality observability | Coverage, freshness, orphan, drift and retrieval metrics | Reproducible reports and CI gates |
| KI-10 | Runtime integration | Read APIs and EEF participant contract | Compatibility and permission tests pass |

## 3. Required benchmark dataset

Construct a versioned evaluation set from permitted EKTA content, with representative:
- Persian, English and mixed Persian-English records;
- abbreviations, aliases, transliteration and spelling variants;
- exact identifiers, part numbers, standards and versioned sources;
- cross-domain questions and multi-hop dependencies;
- conflicting and superseded claims;
- negative and unanswerable queries;
- access-restricted and intentionally excluded records.

Each query must have reviewed relevant-record labels and evidence spans. Preserve train/development/test separation if any ranking model is tuned.

## 4. Metrics and gates

| Area | Metric | Required interpretation |
|---|---|---|
| Identity | canonical ID collision count | Must be zero for accepted canonical namespace |
| Forest | unreachable canonical record rate | Report by record family and view axis |
| Graph | edge type coverage; invalid edge rate; orphan endpoint rate | Coverage is not correctness; validate sampled edges |
| Vector | Recall@k; Precision@k; stale vector rate | Compare with lexical baseline |
| Hybrid search | nDCG@k; MRR; Recall@k; zero-result rate | Report per language and query class |
| Interpretation | claim traceability; unsupported claim rate | Unsupported claim rate must be measured independently |
| Evidence | source-span resolution rate | Required for citation-bearing summaries |
| Lifecycle | unauthorized transition count | Must be zero in negative-path tests |
| Security | cross-scope retrieval leakage | Must be zero in adversarial tests |
| Operations | projection build time; rebuild success; freshness lag | Measure on documented hardware/data scale |

Thresholds must be set after establishing a baseline and owner-approved risk targets. Do not invent numerical pass thresholds before measurement.

## 5. Test matrix

- Schema compatibility and unknown-field rejection.
- Stable identity and alias collision handling.
- Directed edge orientation and inverse-predicate semantics.
- Symmetric versus asymmetric predicate behavior.
- Graph traversal depth limits and cycle handling.
- Forest acyclicity per projection and multi-view membership.
- Vector model/version mismatch and source revision invalidation.
- Access-policy filtering before candidate/snippet exposure.
- Multilingual retrieval and transliteration behavior.
- Duplicate candidate fusion and ranking calibration.
- Abstention on unanswerable or insufficient-evidence queries.
- Prompt-injection and poisoned-source isolation.
- Conflicting claim preservation and provenance separation.
- Lifecycle authorization, audit and supersession preservation.
- Clean rebuild from canonical repository inputs.
- Deterministic output where deterministic behavior is promised.

## 6. Phased rollout

### Phase A — Inventory and contract
Read-only inventory of existing schemas, relation registry, taxonomy, runtime search, graph export, source/evidence records and test suite. Produce coverage baseline and compatibility map.

### Phase B — Deterministic projections
Build forest and graph projections from existing canonical records. No new database requirement. Add integrity validators and export snapshots.

### Phase C — Vector proof of value
Run a bounded offline/local embedding experiment on a permitted dataset. Compare retrieval quality, latency, memory/disk cost, model licensing and privacy constraints against lexical retrieval. Keep the vector adapter optional.

### Phase D — Hybrid retrieval and interpretation
Fuse retrieval channels only after channel-specific metrics and calibration. Add source-span traceability, conflict reporting and abstention.

### Phase E — Governed lifecycle integration
Connect candidate intake and interpretation outputs to staging, review and canonical acceptance controls. Preserve human approval and audit evidence.

### Phase F — Runtime integration
Expose read-only APIs first. Add write or execution capabilities only under separately approved permission scopes and EEF contracts.

## 7. Release evidence

For every phase, record:
- exact base and head commit;
- changed paths and schema versions;
- test commands and exact outputs;
- benchmark dataset version and digest;
- model/provider and configuration identifiers;
- hardware profile and resource measurements;
- known limitations and excluded content;
- security/privacy review findings;
- status per gate: PASS, FAIL, NOT_RUN or BLOCKED.

Documentation completion is not runtime completion. A successful unit test is not evidence of semantic correctness, full repository coverage or production readiness.
