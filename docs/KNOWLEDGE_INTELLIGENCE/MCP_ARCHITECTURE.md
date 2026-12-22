# MCP Architecture — EKTA Client, Server and Gateway

**Document ID:** EKTA-KI-MCP-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — general-purpose interoperability architecture

## 1. Protocol scope

Model Context Protocol (MCP) standardizes communication between AI hosts, clients and servers. EKTA treats MCP as an interoperability protocol, not as an authorization system or an execution engine.

The protocol has a JSON-RPC data layer and transport layer. Core server primitives include Tools, Resources and Prompts; client-side features and optional utilities/extensions must be capability-negotiated and version-aware. Transport profiles include local stdio and remote Streamable HTTP. Protocol support must be pinned to an explicit specification revision and SDK version.

Primary reference: https://modelcontextprotocol.io/specification/

## 2. EKTA roles

| Role | EKTA responsibility |
|---|---|
| MCP Host | External AI application that owns user interaction and model orchestration |
| MCP Client | EKTA connector that discovers and invokes approved external servers |
| MCP Server | EKTA service exposing approved knowledge resources, prompts and bounded tools |
| MCP Gateway | Optional policy-enforcing ingress/egress, routing and observability layer |
| Server Registry | Reviewed server identity, endpoint/command, transport, version and trust metadata |
| Tool Registry | Tool name, schema, capability, risk class, owner and adapter binding |
| Resource Registry | Stable resource URI, media type, access class, revision and provenance |
| Prompt Registry | Versioned templates with purpose, input schema and safety notes |

## 3. Server feature classes

### Read-oriented resources
- Canonical concept and technique records.
- Source/evidence records and provenance metadata.
- Graph neighborhoods and dependency views.
- Search results and retrieval evidence bundles.
- Repository maps, capability catalogs and approved project documentation.

### Bounded tools
- Search concepts and sources.
- Retrieve evidence with citations.
- Inspect typed graph relations.
- Validate a schema or record.
- Preview a workflow plan.
- Inspect subsystem status and validation evidence.

### Mutating tools
- Create/update drafts, change records, execute workflows, publish or control devices.

Mutating tools are disabled by default and must route through existing policy, approval, execution and evidence services. Do not expose generic shell, arbitrary filesystem, unrestricted HTTP, Git write, secret retrieval or hardware-control tools as convenience endpoints.

## 4. Client lifecycle

`CONFIGURE → VERIFY IDENTITY → CONNECT → INITIALIZE → NEGOTIATE → DISCOVER → REVIEW → GRANT → INVOKE → VALIDATE RESULT → AUDIT → DISCONNECT`

The client must:
- pin or constrain protocol and SDK compatibility;
- verify server identity, endpoint and transport configuration;
- validate tool/resource/prompt schemas;
- display tool descriptions and requested authority to the user;
- apply per-server and per-tool allowlists;
- enforce deadlines, cancellation, output-size and concurrency limits;
- treat all server content and tool annotations as untrusted;
- record request/response metadata without logging secrets or private payloads unnecessarily.

## 5. Gateway responsibilities

A gateway is optional for direct local stdio connections, but useful for shared, remote or federated deployments. It must not become a hidden authority bypass.

Responsibilities: endpoint and transport routing; authentication integration; server and tool allowlists; per-principal authorization; rate/concurrency/size limits; request correlation; protocol/version compatibility; audit event emission; health and capability inventory; safe error normalization; secret isolation; egress controls.

The gateway must not forward a caller token to a downstream resource. Upstream credentials are separately acquired and audience-bound. For HTTP authorization, follow the applicable MCP specification and OAuth security requirements.

## 6. Transport profiles

| Profile | Use | Required controls |
|---|---|---|
| stdio | Local process and workstation/Termux integration | Executable/path pinning, environment allowlist, process isolation, bounded stdio, no secret logging |
| Streamable HTTP | Remote or shared service | TLS, origin validation, authentication, audience-bound tokens, authorization, CSRF/rebinding protections as applicable, rate limits |
| In-process adapter | Internal runtime integration, not an MCP transport | Typed API contract, same policy and audit enforcement |

Do not describe a generic WebSocket endpoint as MCP transport unless a separately negotiated supported extension explicitly defines it.

## 7. Versioning and interoperability

Record protocol revision, SDK package/version, server implementation/version, transport, declared capabilities, extensions and tested client matrix. Capability discovery is not proof of correct behavior. Maintain conformance fixtures for initialization, negotiation, list/invoke, errors, pagination/progress where supported, cancellation, reconnect and authorization.

## 8. Current EKTA integration points

- ICI provides a bounded local stdio MCP server for its own media intake/inspection functions.
- Plugin Orchestration provides a declarative registry and plan-only workflow control plane; it does not yet execute arbitrary external plugins.
- JARYAN Intelligent Browser currently documents MCP registry/plan preview; client transport and tool invocation remain planned.
- JARYAN Workstation architecture includes an MCP gateway adapter boundary; the adapter remains planned.
- EKTA-wide MCP Client, general-purpose Server, Gateway and federated registry are target capabilities, not established by this document.

## 9. External references

- Specification: https://modelcontextprotocol.io/specification/
- Protocol architecture: https://modelcontextprotocol.io/docs/learn/architecture
- Authorization: https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization
- Security guidance: https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/SECURITY.md

The current specification revision must be checked at implementation time; do not freeze an older revision merely because it appears in this reference list.
