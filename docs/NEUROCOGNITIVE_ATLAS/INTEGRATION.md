# EKTA Integration Contract — Neurocognitive Atlas

**Status:** PROPOSED  
**Target:** `docs/NEUROCOGNITIVE_ATLAS/`  
**Parent:** `docs/UNIVERSAL_KNOWLEDGE_ATLAS/README.md`

## 1. Ownership and boundaries

- UKA owns universal field-family navigation.
- Existing EKTA taxonomy files own canonical territory, domain, layer, knowledge-type and relation identifiers.
- NCBSA owns specialist navigation, domain-specific definitions, research questions and source register.
- Canonical encyclopedia concept records remain the identity authority once their schema and IDs are assigned.
- Source/evidence registries own provenance and claim support.
- Runtime search and graph indexes are derived projections, not canonical storage.

## 2. Classification

Use UKA family crosswalks as navigation metadata. Do not invent new operational domain IDs or encode a discipline as a new territory without governance review. A record may link to multiple fields. Preserve orthogonality among territory, domain, layer, knowledge type, perspective, application context and evidence maturity.

## 3. Evidence states

Recommended content workflow:
- DISCOVERED: candidate source or topic identified.
- EXTRACTED: claims and metadata captured.
- RESEARCHED: relevant evidence and limitations reviewed.
- REVIEWED: specialist review completed.
- VERIFIED: only when the exact claim has adequate supporting evidence and documented review.
- VALIDATED: only when a defined method or artifact has passed its validation criteria.
- CONTESTED: credible evidence or expert disagreement remains.
- DEPRECATED: superseded or invalidated while preserving history.
- BLOCKED: access, licensing, safety or evidence constraints prevent completion.

Do not treat documentation completeness as scientific validation.

## 4. Graph relationships

Use existing registered predicates only. Likely relationships include `IS_A`, `PART_OF`, `USES`, `DEPENDS_ON`, `RELATED_TO`, `DERIVED_FROM`, `DEFINED_BY` only if actually present in the registry, and other existing predicates as appropriate. Confirm every predicate against `taxonomy/relations.yml` before publishing a graph edge. Do not add a predicate solely because it appears in prose.

## 5. Record requirements

A future canonical record should capture:
- stable concept identity and preferred label;
- multilingual lexical forms and sense boundaries;
- definition, scope and exclusions;
- field-family and cross-domain mappings;
- perspective/paradigm and level of analysis;
- source and claim references;
- evidence maturity, limitations and disagreement;
- related concepts and controlled relations;
- review history and timestamps.

Do not create a parallel concept ID namespace in this documentation package. Allocate canonical IDs only through existing EKTA procedures.

## 6. Quality gates

- No unreferenced factual claims in records promoted as reviewed.
- No diagnostic or treatment advice presented as a general educational definition.
- No conflation of brain anatomy, cognitive function and psychological construct.
- No claim that a brain region uniquely or exclusively causes a complex mental function without strong evidence.
- No claim that heart/ENS are independent conscious brains.
- No triune-brain model presented as current consensus.
- No unsupported neuroscience explanations for behavior (“neuro-babble”).
- No copied copyrighted figures or text without permission or applicable license.
- Every relation endpoint resolves or is explicitly external/unresolved.
- All source records include access date, revision/version and license status where applicable.

## 7. Test plan

1. Taxonomy crosswalk: every referenced UKA family exists.
2. Relation validation: every graph predicate is in the canonical registry.
3. Terminology: key bilingual terms are not conflated.
4. Evidence: every source register entry has URL, bibliographic identity and review status.
5. Scientific integrity: triune brain, heart-brain and ENS claims pass a terminology audit.
6. Coverage: structural coverage is separated from source, content and review coverage.
7. Link integrity: all relative links resolve.
8. Governance: no existing canonical IDs or registry values were changed.

## 8. Non-goals of this change

This package does not:
- modify the runtime API or frontend;
- add canonical concept IDs or new taxonomy values;
- implement clinical decision support;
- assert completeness of neuroscience or psychology;
- merge or rewrite existing specialist atlases.
