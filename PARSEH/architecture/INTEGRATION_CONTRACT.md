# Future Integration Contract

Integration is not enabled by this document. It defines prerequisites for a future adapter only.

## Contract version
`parseh.integration.v1`

## Required mapping
- Concept identity and aliases
- Domain and facet mapping
- Relation predicate mapping and directionality
- Evidence and source provenance
- Lifecycle and confidence semantics
- User data isolation
- Asset license and attribution data

## Compatibility levels
- COMPATIBLE: lossless mapping with tests.
- COMPATIBLE_WITH_LOSS: explicit, documented loss accepted by an approved migration.
- INCOMPATIBLE: semantics cannot be preserved.
- NOT_ASSESSED: mapping not yet tested.

## Migration protocol
1. Freeze source snapshot and hash.
2. Generate mapping proposal.
3. Detect collisions and semantic loss.
4. Produce dry-run report.
5. Obtain explicit approval.
6. Execute on a separate migration branch.
7. Validate counts, referential integrity and semantic fixtures.
8. Keep rollback snapshot and migration log.

No host-repository integration, merge, or rename is authorized by this contract.
