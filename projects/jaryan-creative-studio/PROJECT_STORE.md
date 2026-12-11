# Creative Project Metadata Store

**Component:** EKTA-JARYAN-CS-STORE  
**Version:** 0.3.0  
**Status:** IMPLEMENTED — SQLite persistence and loopback-only FastAPI CRUD routes

## Scope

The project store persists Creative Studio project metadata in SQLite under:

`.ekta/creative-studio/projects.sqlite3`

It is a local metadata service, not a media asset store, job queue, model runtime or publishing service. Large media payloads remain outside this database and outside Git.

## Operations

| Operation | HTTP route | Behavior |
|---|---|---|
| Create | `POST /api/v1/creative-studio/projects` | Schema validation; unique project ID; revision 1 |
| Read | `GET /api/v1/creative-studio/projects/{project_id}` | Returns project metadata and current revision |
| Update | `PATCH /api/v1/creative-studio/projects/{project_id}` | Requires `expected_revision`; increments revision |
| Missing record | — | HTTP 404 |
| Stale revision / duplicate ID | — | HTTP 409 |
| Invalid data | — | HTTP 422 |
| Non-loopback / cross-origin request | — | HTTP 403 |

## Consistency and security

- SQLite `BEGIN IMMEDIATE` serializes writers and protects revision checks.
- Every write validates against `schemas/creative-studio-project.schema.json`.
- Project IDs are constrained to a fixed identifier grammar; they are never used as filesystem paths.
- The storage directory and database reject symlinks.
- Project identity and creation timestamp are immutable after creation.
- Updates require the caller's expected revision; stale writes fail closed.
- API requests require a loopback client address.
- Browser Origin and Fetch Metadata headers are checked to reject cross-origin requests.
- This is a local-device boundary, not user authentication or multi-tenant authorization.

## Current limitations

- Authentication and per-project authorization are not integrated; do not expose this API on a non-loopback interface.
- API CRUD is implemented; list/search, delete, backup/restore and schema migration endpoints are not.
- Database backup, migration/versioning, retention and multi-process stress tests remain pending.
- SQLite is the local MVP backend; a future shared deployment may use a separately reviewed PostgreSQL adapter.

## Verification

Focused storage tests cover create/read, duplicate rejection, optimistic revision conflict, immutable identity, invalid IDs, missing records and symlink rejection. API tests cover CRUD, HTTP status mapping, schema rejection, strict revision typing and cross-origin rejection. Repository CI must pass on the exact branch commit before claiming repository-level PASS.
