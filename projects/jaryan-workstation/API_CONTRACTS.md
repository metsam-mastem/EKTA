# API Contracts

**Contract set:** JWSTN-API-0001 · **Version:** v1 · **Transport:** HTTP/JSON · **Binding:** loopback only

## Common rules
- Base path: /api/v1.
- UTF-8 JSON; request bodies limited to 8 KiB in MVP.
- Error envelope: {"error":{"code":"...","message":"..."}}.
- No CORS; UI is served by the same origin.
- IDs are stable slugs; timestamps are UTC ISO 8601.
- API version and schema version are distinct.

## GET /health
200 response: {"product":"JARYAN Workstation","version":"0.1.0","status":"LOCAL_RUNTIME_READY","api_version":"v1"}.

## GET /workspaces
200 response: {"items":[Workspace],"count":1}. Workspace has id, name, slug, created_at and schema_version.

## POST /workspaces
Request: {"name":"Firmware Lab"}. Success 201 returns Workspace. Duplicate slug returns 409 WORKSPACE_EXISTS; invalid name/traversal returns 400 INVALID_NAME; body above 8192 bytes returns 413 BODY_TOO_LARGE; non-JSON media type returns 415 UNSUPPORTED_MEDIA_TYPE.

## Planned capability invocation API
POST /capabilities/{capability_id}/invoke will require principal identity, workspace scope, typed input, idempotency key and requested resource budget. It returns an invocation ID and initial state; execution cannot begin until policy authorization succeeds. This endpoint is absent from MVP.

## Compatibility
Within v1, additive optional response fields are permitted. Removing/renaming fields or changing semantics requires v2 or an explicit migration. Clients ignore unknown response fields and safely reject unknown required enum values.

The OpenAPI 3.1 contract is in contracts/openapi.yaml. It describes the implemented MVP subset, not the complete future API.
