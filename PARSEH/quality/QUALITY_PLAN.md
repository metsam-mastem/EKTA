# Quality Plan

## Quality dimensions
- Semantic correctness: definitions, senses, domain scope and distinctions
- Graph integrity: endpoint validity, predicate typing, direction and cycle policy
- Evidence integrity: citations, provenance, source quality and claim status
- Application correctness: routes, state transitions, import/export and persistence
- UX quality: RTL, responsive behavior, accessibility and reduced motion
- Performance: initial load, search latency, graph rendering and memory
- Reliability: offline startup, recovery, migration and backup
- Maintainability: typed contracts, module boundaries, formatting and lint

## Verification protocol
TEIR: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE.

A check is PASS only with reproducible output. Otherwise record FAIL, NOT RUN or BLOCKED.

## Release gates
1. JSON schema validation and referential integrity.
2. Duplicate ID and duplicate triple detection.
3. Relation domain/range and inverse checks.
4. Typecheck, lint, unit and route tests.
5. Import/export round-trip tests.
6. Keyboard and screen-reader smoke tests.
7. RTL and mobile viewport checks.
8. Offline/PWA and persistence tests.
9. Security checks for imports, URLs and HTML rendering.
10. Bundle and performance budget review.
