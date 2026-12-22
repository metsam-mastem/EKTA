# RAG–MCP Integration Contract — EKTA

**Document ID:** EKTA-KI-INT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Boundary

RAG owns retrieval planning and evidence assembly. MCP owns interoperable discovery and request/response exchange. Plugin Orchestration and the shared policy layer own capability authorization and workflow governance. The canonical knowledge store owns authoritative records.

MCP tools must call typed EKTA service interfaces; they must not implement a second retrieval engine or bypass the service policy.

## 2. Initial read-only MCP surface

Suggested stable tool names (subject to naming review):
- `ekta.search_knowledge` — hybrid/lexical search over authorized sources.
- `ekta.retrieve_evidence` — return source-linked chunks and locators.
- `ekta.get_concept` — retrieve one canonical concept by stable ID.
- `ekta.get_graph_neighbors` — return typed edges within a bounded depth.
- `ekta.trace_claim` — return supporting and conflicting evidence for a claim.
- `ekta.inspect_capabilities` — list approved capability metadata, not execute it.

Suggested resources:
- `ekta://concept/{concept_id}`
- `ekta://source/{source_id}`
- `ekta://evidence/{evidence_id}`
- `ekta://graph/{entity_id}`
- `ekta://catalog/capabilities`

Suggested prompts are versioned, task-specific templates (e.g. compare two sourced engineering options, audit a design claim, or prepare a verification plan). Prompts must not contain credentials or implicit authorization.

## 3. Request/response contract

Every retrieval request includes query, requested scope, filters, result limit and optional retrieval profile. Effective permissions are derived from authenticated caller context, not trusted from user-supplied request fields.

Every result includes:
- request/correlation ID and retrieval pipeline revision;
- canonical/source IDs and source revision/digest;
- chunk ID and precise locator;
- concise excerpt or structured payload;
- retrieval channel and score semantics;
- access/license metadata safe to disclose;
- warnings for extraction gaps, unresolved links or stale indexes.

Tool errors use stable categories: INVALID_ARGUMENT, UNAUTHENTICATED, UNAUTHORIZED, NOT_FOUND, RATE_LIMITED, TIMEOUT, SOURCE_UNAVAILABLE, INDEX_STALE, VALIDATION_FAILED and INTERNAL_ERROR. Do not return stack traces, secrets or private filesystem paths.

## 4. Data-flow sequence

1. Host requests tool discovery from the MCP client/server.
2. Client displays the discovered surface and applies local trust policy.
3. Caller invokes a read-only retrieval tool.
4. MCP adapter validates schema and forwards to Knowledge Retrieval API.
5. Policy layer resolves caller identity and effective source permissions.
6. Retrieval orchestrator queries allowed lexical/vector/graph/structured indexes.
7. Evidence assembler attaches canonical source identity, revision and locator.
8. Adapter serializes a bounded response.
9. Audit service records actor, tool, scope, decision, timing, result digest and status.
10. Host/model synthesizes an answer and preserves evidence references.

## 5. Mutating operation rule

Any mutating tool must declare target resource, requested capability, input digest, expected revision, side effects, reversibility, approval requirement and output evidence contract. It must pass through Plugin Orchestration's authorization/execution path. MCP tool discovery or a successful handshake never grants permission.

## 6. Compatibility and evolution

Version tool names and schemas deliberately. Prefer additive optional fields; reject unknown critical semantics; publish deprecation windows and compatibility tests. Resource URIs must be stable and resolve to explicit revisions or current pointers with the revision returned in the payload.
