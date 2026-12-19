# AIPEA — Interface and Integration Contracts

**Document ID:** EKTA-AIPEA-CONTRACT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Capability manifest

Each registered capability declares:
- Stable capability ID from its owning registry; do not create duplicate ID namespaces.
- Canonical name, capability type, owner subsystem and interface.
- Contract version and implementation version separately.
- Typed input/output schemas, error model and compatibility policy.
- Authentication principal, authorization scopes and approval requirements.
- Data classification, network profile and tenant boundary.
- Idempotency, timeout, cancellation and retry semantics.
- Observability requirements: correlation ID, trace, metric and audit events.
- License/service terms, source URL, revision, review date and integrity metadata.
- Maturity state and evidence references.

## 2. Integration rules

### MCP
MCP uses JSON-RPC messages, capability negotiation and transport-specific behavior. Keep host, client and server roles distinct. Register tools, resources and prompts separately. Validate schemas, server identity, transport, authentication, scopes, version compatibility and tool output. Use stdio for suitable local process integration and Streamable HTTP for remote services when supported by the pinned specification. Sensitive operations require user-visible approval and audit. Protocol conformance does not imply server trust.

### API and SDK
Define OpenAPI or equivalent machine-readable service contracts. Version APIs and define deprecation policy. SDKs are clients, not a second source of API truth. Apply authentication, authorization, rate limits, timeouts, idempotency and typed error envelopes. Document provider-specific non-portable behavior.

### Plugins and connectors
Plugin manifests declare capability, configuration schema, dependencies, permissions, version, license and lifecycle. Connector manifests declare target system, auth flow, scopes, data mapping, sync direction, pagination, rate limits and deletion behavior. Do not grant write scopes merely because a connector supports them.

### Browser automation and computer use
Separate DOM/protocol browser automation from graphical computer control. Use ephemeral isolated sessions, destination allowlists, download/upload restrictions and secret redaction. Require confirmation before purchases, payments, publication, account changes, deletion or external messaging. Stop on unexpected navigation, permission prompts or ambiguous target state.

### CLI and IDE
CLI commands expose machine-readable output, stable exit codes, dry-run modes and explicit destructive flags. IDE integrations constrain workspace and filesystem scope. Tool invocations should be inspectable and cancellable.

## 3. Retrieval and data contracts
Retrieval results carry canonical source ID, source revision/hash, document/chunk ID, stable locator, owner and access metadata, parser/chunker/embedding versions, retrieval method, rank, score semantics, timestamp, freshness and license metadata.

Embedding records include model identity, dimensions, normalization, distance metric, preprocessing version and source chunk identity. Vector indexes are rebuildable and never the sole canonical record.

Graph records distinguish node type, edge predicate, direction, provenance, validity and unresolved references. SQL and document stores require explicit schema/version and tenant partition rules.

## 4. Security and identity
Authenticate human users, workloads, agents and connectors as distinct principals. Authorize every resource read and tool action at execution time. Use least privilege, short-lived credentials and secret rotation. Apply tenant filters before retrieval and cache reuse. Treat prompt injection as an architectural threat. Sandbox code, shell, browser and file operations. Record policy decisions, denied actions, approval identity and outcomes. Redact sensitive values from traces.

## 5. Observability and evaluation
Correlate traces across session → workflow → model call → retrieval → tool call → external service. Capture latency, token usage, tool status, retries, cache behavior, retrieval source IDs and cost estimates. Avoid raw prompt/document logging by default.

Evaluation suites include task success, retrieval recall/precision and ranking, groundedness, citation correctness, abstention, tool selection/arguments, policy compliance, injection resistance, latency, throughput, availability and cost. Pin datasets, prompts, model versions, decoding parameters, hardware, runtime and scoring method for benchmark comparisons.

## 6. Commercial contract
Usage metering is event-based and idempotent. Separate raw usage events from pricing rules, invoice calculations and payment-provider records. Each event carries tenant, subject, service, model, unit, quantity, timestamp, pricing version, correlation ID and reconciliation status.

Evaluate entitlements and quotas before execution; reconcile billing independently. SLA definitions specify measurement window, exclusions, service boundary, incident process and remedy. License records distinguish EKTA-authored code/content, third-party dependencies, model weights, datasets and hosted-service terms.

## 7. Approval boundaries
Local documentation, non-destructive analysis and branch-scoped repository changes are permitted by this workstream. External account creation, purchases, billing changes, cloud deployment, publication, credential creation, permission expansion, data export and production tool execution require separate explicit approval.
