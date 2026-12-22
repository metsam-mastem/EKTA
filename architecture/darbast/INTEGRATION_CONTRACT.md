# DARBAST Registry Integration Contract

**Document ID:** EKTA-DARBAST-INT-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — integration rules; cross-record enforcement NOT IMPLEMENTED  
**Applies to:** DARBAST Context Frames and existing EKTA canonical registries

## 1. Purpose

Define how a DARBAST Context Frame references existing EKTA entities, classifications, relationships, sources, claims, evidence and traceability records. This contract prevents DARBAST from creating parallel identity registries or collapsing distinct semantic authorities.

DARBAST is a context and context-governance layer. It does not own the canonical identity or lifecycle of the entities it contextualizes.

## 2. Authority and ownership

| Concern | Canonical owner | DARBAST integration rule |
|---|---|---|
| Concept identity and labels | `encyclopedia/concepts/`, `schemas/concept.schema.json` | Reference stable concept IDs; never mint a second concept for a contextual view. |
| Source identity and metadata | `schemas/source-record.schema.json` and governed source records | `source_refs` resolve to source IDs; a source record is not proof of every claim. |
| Claim identity and assertion state | `schemas/claim.schema.json` | `claim_refs` resolve to claim IDs; preserve scope, confidence, limitations and status. |
| Evidence event identity | `schemas/evidence.schema.json` | `evidence_refs` resolve to evidence-event IDs and exact revision/method/environment. |
| Cross-artifact traceability | `schemas/traceability-link.schema.json` | Use traceability links for requirement, implementation, test and evidence paths. |
| Concept-semantic predicates | `taxonomy/relations.yml` | Use only the 20 registered predicates for concept graph edges. |
| Classification | `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml` | Reference existing values; do not encode classification as invented graph edges. |
| System/entity model and views | UMSF | Preserve stable identity independently from layer, module, depth, address and view. |
| Context frame identity | DARBAST schema and future governed ID allocation | `EKTA-CTX-NNNNNN` is a schema-constrained namespace; allocation remains subject to repository-wide collision and namespace governance. |

## 3. Identifier and reference crosswalk

The following mapping is a format/ownership crosswalk, not proof that every referenced record already exists.

| DARBAST field | Target record family | Expected identifier form | Resolution rule |
|---|---|---|---|
| `id` | Context Frame | `EKTA-CTX-NNNNNN` | Unique declaration; collision scan required before allocation. |
| `subject.entity_id` | Typed EKTA entity | Existing canonical ID for declared `entity_type` | Resolve against the owning registry; never infer type from label alone. |
| `subject.revision_ref` | Git/source revision | Exact immutable revision reference | Preserve the distinction between entity identity and the revision being contextualized. |
| `evidence.source_refs[]` | Source record | `EKTA-SRC-NNNNNN` | Resolve against governed source records. |
| `evidence.claim_refs[]` | Claim | `EKTA-CLM-NNNNNN` | Resolve against claim records; proposed namespace allocation rules still apply. |
| `evidence.evidence_refs[]` | Evidence event | `EKTA-EVT-NNNNNN` | Resolve against evidence-event records. Do not silently reinterpret legacy `EKTA-EVD-` IDs as `EKTA-EVT-`. |
| `dependencies[]` | Typed EKTA entity or artifact | Existing canonical ID | A dependency is not automatically a concept-semantic edge; declare target type and semantics in the owning record/adapter. |
| `supersedes[]` | Prior Context Frame | `EKTA-CTX-NNNNNN` | Must resolve to a prior frame; preserve historical records. |

Namespace prefixes are not a substitute for a registry lookup. A syntactically valid identifier may still be missing, duplicated, stale, out of scope or of the wrong entity type.

## 4. Predicate separation

EKTA has two distinct relationship contracts:

1. **Concept-semantic graph predicates** in `taxonomy/relations.yml` (currently 20): describe the semantic or structural relationship between canonical concepts.
2. **Traceability predicates** in `schemas/traceability-link.schema.json` (currently 9): connect artifacts such as requirements, claims, decisions, implementations, tests and evidence.

Some predicate labels occur in both vocabularies, including `VERIFIED_BY`, `DERIVED_FROM`, `SUPERSEDES` and `RELATED_TO`. Matching text does not make the predicates interchangeable. Their record type, endpoint types, purpose and validation authority determine their semantics.

DARBAST context-frame relations are contextual assertions and lifecycle links. They must not be inserted into `taxonomy/relations.yml` merely because they connect two records. Proposed DARBAST terms such as `CONTEXTUALIZES`, `SPECIALIZES`, `GENERALIZES`, `COMPOSES`, `CONFLICTS`, `INVALIDATES` and `APPLIES_UNDER` remain DARBAST-level vocabulary candidates until a typed contract and use cases justify their representation. No new canonical predicate is allocated by this document.

## 5. Context ownership and composition

A frame may contextualize an entity without changing that entity's canonical definition, taxonomy, status or identity.

- Context selection policy, viewpoint, assumptions, exclusions, uncertainty and review policy belong to DARBAST Meta-Context.
- Engineering layer, domain, territory and knowledge type remain in their respective EKTA registries.
- Entity decomposition, module identity and view-relative addresses remain under UMSF.
- Source authority, claims, evidence and traceability remain under their existing schemas.
- Runtime indexes and graph projections remain derived artifacts and must disclose source revision, generator/version, scope and exclusions.

A context frame must not copy a full source/concept/claim/evidence record as a second authoritative record. It stores references and contextual qualifications.

## 6. Temporal and status semantics

DARBAST `valid_from` / `valid_to` describe the validity interval of the contextual assertion. `recorded_at` describes when the assertion was captured. These fields do not replace Git commit history or the source/evidence timestamps.

Frame lifecycle status is independent from the status of its subject, claim, source or evidence. An ACTIVE frame does not promote a claim to VERIFIED or evidence to PASS. A STALE frame does not invalidate its subject entity.

## 7. Required validation increments

| Gate | Required behavior | Current status |
|---|---|---|
| Schema validation | Validate the frame shape and field formats | Implemented on DARBAST feature branch; exact-head CI evidence is tracked by PR #145. |
| Temporal semantics | Require timezone-aware timestamps and valid interval ordering | Implemented in DARBAST validator on PR #145. |
| Identifier syntax | Validate known identifier families and preserve unknown typed IDs as explicit unresolved findings | NOT IMPLEMENTED |
| Referential integrity | Resolve subject, source, claim, evidence, dependency and supersession references to canonical records | NOT IMPLEMENTED |
| Entity-type consistency | Reject a valid ID whose resolved record family conflicts with `entity_type` | NOT IMPLEMENTED |
| Predicate-domain validation | Validate edge vocabulary against the correct relation contract and endpoint types | NOT IMPLEMENTED |
| Cross-frame lifecycle | Detect missing superseded frames, cycles requiring review and conflicting active frames | NOT IMPLEMENTED |
| Bitemporal history | Preserve corrections as new recorded assertions without rewriting prior valid-time history | NOT IMPLEMENTED |
| Change impact | Identify frames affected by source/entity/schema revision changes | NOT IMPLEMENTED |

## 8. Non-goals and safety constraints

- Do not create a second concept, source, claim, evidence, traceability or classification registry.
- Do not add DARBAST predicates to the concept relation registry without a separate reviewed taxonomy change.
- Do not auto-resolve ambiguous labels or promote unresolved references.
- Do not mutate canonical records when a context frame changes.
- Do not infer correctness from successful parsing, schema validation or graph connectivity.
- Do not mint identifiers until collision checks and namespace allocation controls pass.
- Do not implement persistent storage, autonomous mutation or write APIs in this integration increment.

## 9. Acceptance criteria

- Every referenced record family has one declared canonical owner.
- Context references preserve existing stable identifiers and record authority.
- Concept-semantic and traceability predicates remain distinct even when labels overlap.
- Missing or ambiguous references remain explicit findings.
- Context status cannot promote subject, claim or evidence status.
- CI validates the crosswalk document and any future machine-readable mapping before runtime integration is claimed.

## 10. Implementation status

This document establishes integration boundaries and a target crosswalk only. It does not implement cross-record resolution, graph composition, temporal persistence, conflict adjudication or change-impact analysis. Those capabilities remain NOT IMPLEMENTED until code, tests and exact-head CI evidence are present.
