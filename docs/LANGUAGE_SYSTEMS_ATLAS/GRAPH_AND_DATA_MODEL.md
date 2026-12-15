# Graph and Data Model

## 1. Design goals

Preserve identity, varieties, multilingual labels, modality, provenance, uncertainty, temporal change and license constraints. Use stable IDs independent of names and external identifiers.

## 2. Core node types

| Node type | Meaning |
|---|---|
| LanguageSystem | Human, animal, formal or computational communication system |
| LanguageVariety | Dialect, sociolect, register, historical stage or other variety |
| LanguageFamily | Genealogical grouping |
| Script | Writing system |
| Modality | Spoken, signed, written, tactile, acoustic, chemical, etc. |
| Community | Speaker/signer community or animal population under study |
| LinguisticFeature | Phonological, morphological, syntactic, semantic or pragmatic feature |
| LexicalEntry | Lexeme, sense, form and usage data |
| Corpus | Curated language data collection |
| Recording | Audio/video/sensor observation with consent/access metadata |
| Grammar | Descriptive or formal grammar |
| Course | Learning unit or course |
| Competency | Observable learner capability |
| Assessment | Instrument, task, rubric and result |
| Standard | Standard or normative specification |
| Tool | Software, instrument or platform |
| ResearchClaim | Explicit claim with evidence and confidence |
| Source | Bibliographic or institutional source |
| Dataset | Versioned structured data resource |

## 3. Typed edge vocabulary

- IS_VARIETY_OF
- DESCENDS_FROM
- RELATED_TO
- USES_SCRIPT
- USES_MODALITY
- USED_BY
- DOCUMENTED_IN
- HAS_FEATURE
- HAS_LEXICAL_ENTRY
- HAS_CORPUS
- ANNOTATED_WITH
- ASSESSED_BY
- TAUGHT_IN
- REQUIRES_COMPETENCY
- IMPLEMENTS_STANDARD
- PROCESSED_BY
- TRANSLATED_TO
- INTERPRETED_INTO
- DERIVED_FROM
- SUPPORTED_BY
- CONTRADICTED_BY
- SUPERSEDES

Edges require source/target type constraints, provenance, confidence and temporal validity where applicable. Do not use generic RELATED_TO where a more precise relation is known.

## 4. Identifier policy

- EKTA IDs are immutable and opaque; use only identifiers issued through the canonical identity registry.
- External identifiers are qualified by namespace and version (ISO 639 code, Glottocode, BCP 47 tag).
- Names are multilingual labels with language tags; never use labels as primary keys.
- BCP 47 tags identify language/locale context; they do not replace a language entity ID.
- Distinguish language entity, variety, script, locale, territory and writing system.
- Never mint an ISO or Glottolog identifier locally. Mark pending identifiers as unassigned.

## 5. Evidence and assertion model

Each assertion records assertion_id, subject_id, predicate, object_id or literal, a scoped research-lead reference or canonical EKTA source ID, plus locator, source_type, source_version, accessed_at, method and sample where empirical, confidence and review_status, valid_from/valid_to, observed_at, license and access_level where relevant.

Animal communication claims also require species, context, signal channel, sampling method, behavioral response and alternative explanations. Machine classification output is a hypothesis, not a decoded translation.

## 6. Graph integrity rules

1. Every edge endpoint must resolve to an existing node.
2. Node IDs and external identifiers must be unique within their namespace.
3. Language family and variety relations must be typed and must not imply unsupported genealogical certainty.
4. USES_SCRIPT is many-to-many; do not encode script as an exclusive language property.
5. TRANSLATED_TO must identify direction and the translation artifact/process where possible.
6. A course competency reference must resolve to a defined competency.
7. A source must resolve to a source-register record.
8. Conflicting evidence remains separately represented; do not overwrite disagreement.
9. Sensitive recordings require access-control and consent metadata before ingestion.
10. Graph export must not silently drop provenance or confidence.

## 7. Graph views and visual encodings

- genealogical tree: language family and descent only;
- feature matrix: language × structural feature;
- geographic map: documented distribution with uncertainty;
- modality network: system × modality;
- curriculum dependency graph: course and competency prerequisites;
- corpus provenance graph: corpus, recordings, consent and derived annotations;
- translation/interpreting network: language pairs, direction and domain;
- programming-language lineage graph: language, specification, implementation and runtime;
- animal signal interaction graph: species, signal, context, receiver and observed response.

Do not mix unrelated relation semantics in one tree. Use separate graph projections over canonical nodes and typed edges.

## 8. Serialization

Use JSON/YAML for compact records, JSON Schema for validation, CSV/TSV for tabular exchange, TEI where appropriate for textual scholarship, and interoperable corpus formats where justified. Select formats by data semantics; no single format fits every modality.

## 9. Validation cases

- duplicate canonical IDs must fail;
- unknown external namespace must warn or fail according to policy;
- dangling edges must fail;
- missing provenance on research claims must fail;
- invalid BCP 47 syntax must fail validation;
- locale used as language identity must fail semantic review;
- animal communication record missing species or observation context must fail;
- sensitive recording lacking access/consent metadata must be blocked;
- unsupported claim that an animal signal is a human-equivalent word must be flagged for expert review.
