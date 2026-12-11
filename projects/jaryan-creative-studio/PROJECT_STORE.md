# Creative Project Metadata Store

**Component:** EKTA-JARYAN-CS-STORE  
**Version:** 0.2.0  
**Status:** IMPLEMENTED — local persistence service; API integration pending

## Scope

The project store persists Creative Studio project metadata in SQLite under:

\`.ekta/creative-studio/projects.sqlite3\`

It is a local metadata service, not a media asset store, job queue, model runtime or publishing service. Large media payloads remain outside this database and outside Git.

## Operations

| Operation | Contract | Behavior |
|---|---|---|
| Create | \`create(project)\` | Schema validation; unique project ID; revision 1 |
| Read | \`get(project_id)\` | Returns project metadata and current revision |
| Update | \`update(id, changes, expected_revision)\` | Transactional compare-and-update; increments revision |
| Missing record | — | Raises \`CreativeProjectNotFound\` |
| Stale revision / duplicate ID | — | Raises \`CreativeProjectConflict\` |
| Invalid data / unsafe path | — | Raises \`CreativeProjectError\` |

## Consistency and security

- SQLite \`BEGIN IMMEDIATE\` serializes writers and protects revision checks.
- Every write validates against \`schemas/creative-studio-project.schema.json\`.
- Project IDs are constrained to a fixed identifier grammar; they are never used as filesystem paths.
- The storage directory and database reject symlinks.
- Project identity and creation timestamp are immutable after creation.
- Updates require the caller's expected revision; stale writes fail closed.
- The database is local-only. No network, model, subprocess, package manager or publication operation is performed.

## Current limitations

- Authentication and per-project authorization are not integrated.
- The FastAPI routes in the OpenAPI contract are not mounted.
- Database backup, migration/versioning, retention and multi-process stress tests remain pending.
- SQLite is the local MVP backend; a future shared deployment may use a separately reviewed PostgreSQL adapter.

## Verification

Focused tests cover create/read, duplicate rejection, optimistic revision conflict, immutable identity, invalid IDs, missing records and symlink rejection. CI execution is required before claiming repository-level PASS.
