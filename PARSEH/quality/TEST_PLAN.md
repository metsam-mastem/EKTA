# Test Plan

## Data tests
- Unique concept, term, source, evidence and relation IDs.
- Every relation endpoint resolves.
- Predicate exists and directionality matches schema.
- Domain/range constraints pass.
- No invalid taxonomy cycles.
- Evidence references resolve.
- Candidate/accepted lifecycle constraints hold.

## Engine tests
- Persian normalization: ي/ی, ك/ک, diacritics and whitespace.
- Search exact, prefix, transliteration and multi-term behavior.
- Directed graph traversal does not infer reverse edges.
- Symmetric relations traverse both ways.
- Pathfinding respects filters and edge costs.
- Graph rendering failure does not block concept detail.

## Application tests
- Deep-link route loading and unknown route handling.
- Concept selection and browser history.
- Import validates before mutation.
- Failed import preserves previous data.
- Export/import round-trip preserves IDs and relations.
- IndexedDB migration and recovery.
- Review scheduler handles new, learning, review and relearning states.

## UX and accessibility tests
- RTL layout and mixed Persian/Latin content.
- Keyboard navigation and visible focus.
- Labels and accessible names.
- Contrast and reduced motion.
- Mobile widths and zoom.
- Empty, loading, error and offline states.

## Current execution status
NOT RUN. This document defines the test plan; it does not claim that any test has passed.
