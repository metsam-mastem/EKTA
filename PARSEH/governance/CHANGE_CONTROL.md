# Change Control

## Change classes
- DATA: concept, relation, taxonomy, source or learning records
- SCHEMA: contract and validation changes
- APPLICATION: UI, state, search and interaction behavior
- PLATFORM: build, PWA, storage, deployment and adapters
- CONTENT: narrative, glossary, editorial and educational content
- SECURITY: permissions, sanitization, privacy and threat controls

## Required change record
Every non-trivial change must state:
- change ID and class
- affected paths and schema versions
- reason and expected outcome
- source/evidence references
- compatibility impact
- migration and rollback plan
- tests executed and results
- reviewer/status

## Status lifecycle
PROPOSED → REVIEWED → ACCEPTED → IMPLEMENTED → VERIFIED → RELEASED

A change may move to REJECTED or DEFERRED. IMPLEMENTED is not VERIFIED.

## Protected operations
Repository rename, default-branch writes, merge, deletion, release publication, external deployment, secret changes and irreversible data migration require explicit user approval for the specific action.
