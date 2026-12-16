# Relation Semantics

## Relation record contract
Each relation has: `id`, `source_id`, `predicate`, `target_id`, `directionality`, `definition`, `evidence_refs`, `confidence`, `status`, `created_at`, `updated_at`, and `schema_version`.

## Directionality
- DIRECTED: source → target; reverse traversal is not implied.
- SYMMETRIC: the relation is semantically equivalent in both directions.
- INVERSE_PAIR: two predicates are declared inverses, e.g. part_of / has_part.
- ORDERED: sequence relation with explicit precedence.
- HYPEREDGE: reserved for future n-ary relations; not required by MVP.

## Predicate families
- Taxonomic: is_a, instance_of, subclass_of
- Partitive: part_of, has_part
- Derivational: derived_from, derives
- Causal: causes, caused_by, contributes_to
- Dependency: depends_on, required_by
- Sequence: precedes, follows, next_step
- Functional: performs, used_for, produces, consumes
- Semantic: synonym_of, antonym_of, contrasts_with, related_to
- Analogy: analogous_to, structurally_similar_to
- Evidence: supported_by, refuted_by, qualified_by
- Spatial/material: connected_to, adjacent_to, composed_of

## Constraints
1. No relation may point to a missing concept.
2. Predicate must exist in the PARSEH predicate registry.
3. Source/target types must satisfy predicate domain/range.
4. Symmetric relations must be normalized or rendered consistently.
5. Inverse predicates must be mutually declared.
6. A directed edge must never be silently traversed backwards.
7. Cycles are allowed only where predicate semantics permit them; taxonomy cycles are rejected.
8. Duplicate semantic triples are rejected unless provenance or qualifiers make them distinct.
9. Relation labels in the UI are generated from predicate metadata, not hardcoded ad hoc.

## Graph algorithms
Traversal must accept direction mode (outgoing, incoming, both), predicate filters, confidence threshold and maximum depth. Pathfinding must respect direction and edge costs. Visual layout must not imply hierarchy where none exists.
