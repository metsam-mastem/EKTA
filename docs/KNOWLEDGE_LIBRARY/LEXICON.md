# Multilingual Lexicon and Terminology Registry

## 1. Purpose

Represent terminology precisely across English, Persian and additional languages while preserving the distinction between lexical form, sense and canonical concept.

## 2. Lexical record fields

A future lexical record should include:

- `lexeme_id`: stable governed identifier.
- `language`: BCP 47 language tag where known.
- `script`: ISO 15924 script code where relevant.
- `lemma` and `surface_forms`.
- `part_of_speech` and grammatical features.
- `sense_id`: stable identity for one meaning in context.
- `definition`: concise operational definition.
- `domain`, `layer`, `knowledge_type`: references to existing controlled taxonomies.
- `concept_refs`: zero or more canonical EKTA concept IDs.
- `aliases`: synonym, abbreviation, transliteration, spelling variant or deprecated form, each typed.
- `translations`: language-specific equivalents with equivalence status.
- `pronunciation` and `transliteration`: optional, sourced.
- `disambiguation`: explicit boundary against colliding senses.
- `etymology`: optional and sourced; never guessed.
- `sources`, `review_status`, `revision`.

## 3. Semantic distinctions

- **Exact synonym:** interchangeable in the declared context.
- **Near-synonym:** overlapping but not interchangeable.
- **Translation equivalent:** best available equivalent; may be partial.
- **Transliteration:** script conversion, not translation.
- **Abbreviation:** shortened form of a named expression.
- **Homonym:** same form, unrelated senses.
- **Polysemy:** related senses under one lexical form.
- **Deprecated term:** retained for discovery, not preferred for new writing.
- **False friend:** similar form with materially different meaning.

## 4. Disambiguation protocol

When a term collides across disciplines or layers:
1. Preserve the source-language expression.
2. enumerate distinct senses;
3. assign each sense a context and definition;
4. link to a canonical concept only when the identity match is justified;
5. add contrastive examples and non-examples;
6. attach primary sources and exact locators;
7. record unresolved ambiguity rather than forcing equivalence.

## 5. Editorial policy

Canonical technical terms remain in the language used by standards, source code and established engineering practice. Persian equivalents, transliterations and explanatory notes are aliases or localized labels. Do not translate API names, identifiers, protocol names, product names or standard designations. Expand acronyms on first use and record collisions. Stable IDs are immutable and never recycled.

## 6. Coverage dimensions

Track language, field, sense count, concept-link coverage, source coverage, review status, dialect/register, and unresolved ambiguity. Coverage percentages must state their denominator and extraction method.
