# ADR-TSPA-0001: Texture, Structure and Pattern Domain Boundary

- **Status:** PROPOSED
- **Date:** 2026-12-15
- **Decision scope:** EKTA specialist-domain organization

## Context

Texture and pattern knowledge is distributed across art/design, material science, manufacturing, textiles, surface metrology, printing, imaging and computer graphics. Creating a parallel universal taxonomy would duplicate UKA and existing specialist domains. Treating texture, surface topography, microstructure and pattern as synonyms would create invalid records and misleading search results.

## Decision

Establish TSPA as an additive cross-disciplinary knowledge package under docs/TEXTURE_PATTERN_ATLAS/. Keep canonical identity, taxonomies, schemas, relation predicates and evidence governance in existing EKTA registries. Link specialist knowledge rather than copy it.

The atlas distinguishes perceived texture from measured topography; surface morphology from internal microstructure; visual pattern from physical relief; motif from repeat rule; natural pattern from attributed cultural design; and physical surface from digital material maps.

## Consequences

**Positive:** Enables discovery across engineering, art, manufacturing and digital production; supports visual/tactile and measurable/functional descriptions; provides a controlled basis for future schemas, search facets and practical workflows.

**Constraints:** This package does not implement runtime search, validators or measurement tools. New canonical IDs, domains, predicates and schemas require registry review. Standards references require current-edition verification before normative use. Pattern and reference-image rights must be tracked.

## Alternatives considered

1. Add texture/pattern as a single new top-level EKTA territory — rejected; overlaps existing territories and UKA.
2. Place all content under CAEA — rejected; surface metrology and functional engineering exceed the arts domain.
3. Place all content under materials/manufacturing — rejected; cultural, visual, textile and computational pattern knowledge would be underrepresented.
4. Create an independent repository — rejected; fragments the canonical knowledge graph and governance.

## Review conditions

Revisit after Phase 1 corpus review and canonical registry crosswalk validation.
