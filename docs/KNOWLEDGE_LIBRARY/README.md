# EKTA Knowledge Library, Lexicon and Reference System

**Status:** PROPOSED / additive integration package  
**Baseline:** `d66c1d5129df14901922e8f5433568971f2fe44d`  
**Scope:** All tracked EKTA knowledge assets, specialist atlases, research material, standards indexes, source records, schemas, maps, methods, procedures and evidence.

## Purpose

Provide one governed discovery and navigation layer over the existing repository. The system connects library assets, canonical concepts, multilingual lexical senses, source records, citations, claims, evidence and typed graph relations without copying or relocating existing content.

## Existing foundations reused

- `encyclopedia/concepts/` and `schemas/concept.schema.json`: canonical concept identity.
- `taxonomy/`: territories, domains, layers, knowledge types and controlled relations.
- `references/`, `research/`, specialist `SOURCE_REGISTER.md` files and `data/inventions/source-register.json`: source discovery and provenance.
- `schemas/source-record.schema.json`, `schemas/evidence.schema.json`, `schemas/claim.schema.json`: source, evidence and claim contracts.
- `maps/KNOWLEDGE_GRAPH.md`, `maps/CROSS_LAYER_CONCEPTS.md`: graph and cross-layer navigation.
- `docs/GLOSSARY_POLICY.md` and `docs/UNIVERSAL_KNOWLEDGE_ATLAS/GLOSSARY.md`: terminology policy and universal lexical baseline.
- Existing runtime search, facets, document retrieval and taxonomy endpoints remain authoritative where implemented.

## System components

| Component | Responsibility | Canonical data |
|---|---|---|
| Repository Library Index | Inventory and locate files without moving them | `content-inventory.json` |
| Knowledge Asset Catalog | Describe document, concept, dataset, method, project, standard and artifact assets | Existing files + additive asset metadata |
| Lexical Registry | Language-specific terms, senses, aliases, translations and disambiguation | Canonical concept IDs + lexical records |
| Reference Catalog | Normalize bibliographic/source metadata and stable source IDs | Existing source registries |
| Citation and Claim Links | Connect exact claims to source locations and evidence | Claim/evidence/traceability schemas |
| Graph Navigation | Traverse concept, source, asset and method relationships | Existing controlled predicates |
| Quality and Coverage | Detect missing metadata, broken references, stale sources and coverage gaps | Validators and reports |

## Operating rules

1. A file path is an asset locator, not a concept identity.
2. A term is not a concept; one term may have multiple senses and one concept may have multiple language forms.
3. A source is not evidence for every claim in it. Citations must identify the supported claim and, where possible, exact section/page/locator.
4. A citation establishes traceability, not truth. Source quality and claim support require review.
5. Existing IDs, taxonomies, source records and paths are preserved. No bulk move, rewrite, deduplication or ID reassignment.
6. Generated indexes are derived artifacts; canonical source content remains in its existing location.
7. Copyrighted books and proprietary datasets are cataloged by metadata and lawful links, not copied wholesale.
8. AI-generated entries remain candidates until reviewed under EKTA governance.

## Source and maturity states

Use repository status vocabulary: `PROPOSED`, `RESEARCHED`, `VERIFIED`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, `BLOCKED`, `DEPRECATED`. Evidence execution states remain `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`.

## Navigation entry points

- [Repository content inventory](content-inventory.json)
- [Library architecture](ARCHITECTURE.md)
- [Lexicon and terminology registry design](LEXICON.md)
- [Reference and citation model](REFERENCE_CATALOG.md)
- [Integrated glossary](GLOSSARY.md)
- [Culture and Philosophy — Concept and Lexicon Domain](CULTURE_AND_PHILOSOPHY/README.md)
- [Existing glossary policy](../GLOSSARY_POLICY.md)
- [Universal Knowledge Atlas](../UNIVERSAL_KNOWLEDGE_ATLAS/README.md)
- [Primary sources](../../references/PRIMARY_SOURCES.md)
- [Independently researched engineering concept series (2026-12-15)](../CONCEPT_SERIES_INDEPENDENT_REBUILD_2026-12-15.md)
- [Standards index](../../references/STANDARDS_INDEX.md)

## Implementation boundary

This package establishes a repository-level architecture, glossary baseline, metadata contracts and a reproducible inventory snapshot. It does not claim that all 659 tracked files have been semantically extracted, that all references have been verified, or that the current runtime exposes a complete library/lexicon UI. Runtime ingestion, citation validation, search integration and coverage dashboards require separate tested implementation work.
