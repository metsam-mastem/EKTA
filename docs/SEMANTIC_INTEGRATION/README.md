# Semantic Integration and Relationship Integrity

**Document ID:** EKTA-SEM-INT-0001  
**Revision:** 0.1.0  
**Status:** IMPLEMENTED — bounded validation increment; repository-wide semantic coverage remains PARTIAL  
**Canonical repository:** `metsam-mastem/EKTA`  
**Baseline:** `84f90c7d9d8c7ff78c8dfdc056c42476f5c06b17`

## 1. Objective

Establish a single, reviewable semantic integration contract across EKTA's canonical concepts, classification registries, specialist knowledge domains, sources, claims, evidence, traceability records, technical documents and implementation artifacts.

This specification extends existing EKTA authorities. It does not create a parallel ontology, duplicate taxonomy, second concept registry, or competing graph store.

## 2. Canonical authority boundaries

| Semantic concern | Existing authority | Integration rule |
|---|---|---|
| Concept identity | `encyclopedia/concepts/`, `schemas/concept.schema.json` | One stable identity per concept; aliases never create identities. |
| Classification | `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml` | Keep territory, domain, layer and knowledge type orthogonal. |
| Semantic predicates | `taxonomy/relations.yml` | Use only registered predicates; add predicates only through reviewed taxonomy change. |
| Concept graph | `runtime/ekta_runtime/graph.py`, `tools/build_graph.py` | Derived projection of the actual canonical concept source set. |
| Source and claim identity | `schemas/source-record.schema.json`, `schemas/claim.schema.json` | A source record is not proof of every claim attributed to it. |
| Evidence | `schemas/evidence.schema.json` | Evidence is tied to exact revision, environment, method and observation time. |
| Cross-artifact traceability | `schemas/traceability-link.schema.json` | Traceability predicates remain distinct from concept-semantic predicates. |
| Repository path ownership | `docs/REPOSITORY_INTEGRATION_MAP.yml` | Specialist paths remain locally owned and are connected through crosswalks. |

## 3. Relation classes

### 3.1 Concept-semantic relations

The current 20-predicate registry in `taxonomy/relations.yml` expresses conceptual or structural semantics, including type, containment, dependency, implementation, control, execution, observation, production, verification, alternatives, derivation and supersession.

Examples:
- `IS_A`: subtype or instance classification, only where the domain definition makes the distinction explicit.
- `PART_OF`: structural membership; not synonymous with `DEPENDS_ON`.
- `USES`: operational utilization; does not imply ownership or containment.
- `DEPENDS_ON`: a required dependency in a stated context; not merely association.
- `IMPLEMENTS`: realization of a defined contract, specification or abstract capability.
- `EXTENDS`: preserves a base contract while adding bounded behavior.
- `DERIVED_FROM`: derivation lineage; it must not erase the source artifact.
- `SUPERSEDES`: lifecycle succession; the predecessor remains addressable.

### 3.2 Traceability relations

The separate traceability contract uses predicates such as `SUPPORTED_BY`, `SATISFIED_BY`, `IMPLEMENTED_BY`, `VERIFIED_BY`, `BLOCKED_BY` and `DERIVED_FROM` to connect requirements, claims, decisions, implementations, tests and evidence.

Do not insert traceability-only predicates into the concept relation registry merely to make every edge fit one vocabulary. A semantic edge answers “what is the relationship between these knowledge entities?” A traceability edge answers “what artifact supports, realizes, verifies or blocks another artifact?”

### 3.3 Classification is not a relation

Territory, domain, layer and knowledge type are independent classification dimensions. They must not be encoded as invented graph edges or collapsed into one category. Territory membership is derived only through the explicit territory-to-domain mapping.

## 4. Semantic identity and label rules

1. Stable IDs identify entities; canonical names provide preferred labels.
2. Aliases are retrieval labels, not additional concepts.
3. Unicode normalization, case folding, Persian/Arabic glyph normalization and whitespace normalization may be used for comparison and search; they must never rewrite canonical source text automatically.
4. A normalized label resolving to multiple IDs is ambiguous. It must not be resolved by dictionary insertion order or “first match”.
5. A target that cannot be resolved remains an explicit unresolved edge. Do not silently drop it or infer a target from topical similarity.
6. Self-relations and cycles are not automatically invalid: their meaning depends on predicate and domain. They must be reported for review, not silently rewritten.
7. Distinct concepts that share a broad term remain separate when their definitions, scope, context or engineering role differ.

## 5. Document and artifact integration

Specialist documents, standards, research notes, designs, source code, tests, datasets and project records do not become concept nodes merely because they exist in the repository.

Each artifact family must retain its authoritative schema and path owner. Cross-domain integration uses:
- stable concept IDs for canonical concepts;
- source IDs and claim IDs for evidence-bearing knowledge;
- evidence IDs for measured or reviewed outcomes;
- traceability IDs for requirement-to-implementation and implementation-to-verification links;
- specialist crosswalks for domain-specific taxonomies and identifiers;
- repository integration-map entries for path ownership and authority.

A generated index, graph, report or vector projection is derived data. It must disclose its source revision, generator/version, source scope, exclusions and limitations.

## 6. Bounded validator added in this revision

`tools/validate_semantic_integrity.py` audits the existing canonical concept records and relation registry without mutating content.

It reports:
- empty or duplicate canonical concept IDs;
- normalized canonical-name/alias collisions;
- unknown relation predicates;
- unresolved relation targets;
- ambiguous relation targets;
- self-referential relations;
- concept and edge counts by validation outcome.

Duplicate/empty identities and unregistered predicates fail validation. Unresolved or ambiguous labels remain visible warnings until reviewed; this avoids falsely claiming that the current corpus is fully reconciled.

Run:

```bash
python tools/validate_semantic_integrity.py
python -m unittest tests.test_semantic_integrity -v
```

The validator is deliberately bounded to `encyclopedia/concepts/*.md` and `taxonomy/relations.yml`. It does not claim repository-wide ontology coverage or cross-record source/evidence resolution.

## 7. Coverage gaps and next validation increments

| Gap | Current disposition | Required next increment |
|---|---|---|
| Specialist atlas documents as typed nodes | PARTIAL / NOT IMPLEMENTED globally | Define artifact-family adapters and stable IDs only where a canonical schema exists. |
| Cross-domain relation provenance | PARTIAL | Bind each relation to source/evidence and context without changing existing concept IDs. |
| Alias collision disposition | REPORT ONLY | Review each ambiguous label; choose preferred label, contextual qualification or separate concepts. |
| Unresolved relation targets | REPORT ONLY | Resolve from explicit IDs or reviewed mappings; otherwise retain unresolved status. |
| Source/claim/evidence endpoint resolution | Separate validators/contracts exist | Add deterministic cross-record checks across canonical registries. |
| Search coverage | Selective | Publish measured indexed roots, excluded roots and revision. |
| Graph coverage | Canonical concepts only | Publish denominator, node/edge totals, resolved/unresolved counts and generator revision. |
| Semantic equivalence across languages | NOT ESTABLISHED | Use reviewed bilingual lexical entries; do not infer equivalence from translation alone. |

## 8. Acceptance and preservation controls

- No canonical IDs, taxonomy values, source records or concept definitions are rewritten by this validator.
- No files are moved or deleted.
- No unresolved relation is auto-promoted.
- No specialist ontology or graph store is created.
- Tests must cover duplicate IDs, alias ambiguity, invalid predicates, unresolved targets and Unicode comparison.
- CI must execute the validator on the exact pull-request head.
- Repository-wide completeness remains unclaimed until the source denominator and all artifact-family coverage gates are measurable and pass.

## 9. Status

This increment provides a bounded semantic-integrity validator and a shared integration contract. It does not establish full repository-wide semantic reconciliation, universal graph coverage, factual correctness of every claim, or production readiness.


## Integration and validation status

- Base refreshed onto main revision `d5adeb33827c0ab6c6743cc051ab96aac697c31b`.
- Semantic label comparison reuses `ekta_runtime.normalization.normalize_label`; no duplicate normalization algorithm is maintained.
- Predicate validity and target resolution are evaluated independently. Invalid predicates remain errors; unresolved or ambiguous targets are reported separately.
- Exact-head CI for the refreshed branch is pending. Do not mark the validator validated until the workflow passes.
