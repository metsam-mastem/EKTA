# Domain Model

## Core entities
- Concept: stable identity for one normalized concept.
- Term: language-specific lexical expression for a concept.
- Definition: scoped explanation with domain and source context.
- Domain: disciplinary classification.
- Facet: orthogonal classification dimension.
- Relation: typed, directed or symmetric connection between concepts.
- Evidence: source-backed support for a claim or definition.
- Source: bibliographic or digital origin of evidence.
- Example: contextual use of a concept.
- Distinction: explicit contrast with a neighboring concept.
- LearningItem: question, prompt or exercise linked to concepts.
- ReviewState: user-specific learning state, separate from canonical concept data.
- Artifact: generated export, visualization, report or media output.

## Identity rules
Concept IDs are immutable and language-neutral. Labels and translations may change without changing identity. Merging concepts requires an explicit redirect/deprecation record. Deleting a referenced concept is forbidden; deprecate and redirect instead.

## Multi-axis classification
A concept may have multiple domain memberships. The primary domain is a navigation preference, not an exclusive truth.
Separate dimensions:
- domain: where it is studied
- abstraction_level: how general or concrete it is
- epistemic_status: how the claim is supported
- content_kind: term, concept, method, object, process, property, metric, artifact
- lifecycle_status: proposed, reviewed, accepted, deprecated

## Epistemic status
- ATTESTED: supported by cited evidence
- TECHNICAL_DEFINITION: sourced from a recognized disciplinary standard or authoritative reference
- INTERPRETATION: reasoned reading or synthesis
- HYPOTHESIS: testable but not established
- BRAND_METAPHOR: narrative device only
- UNVERIFIED: not yet checked

## Separation
Canonical concept records contain shared knowledge. User review progress, bookmarks and notes are separate user data and must not modify the canonical concept registry.
