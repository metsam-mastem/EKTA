# 01 — System Reference Architecture
**Status:** RESEARCHED / PROPOSED

## System definition
An AI product combines learned models, inference software, application code, data, tools, policy, compute, operators and user experience. The model alone does not provide identity, product workflows, durable state, permissions, billing, audit or user interface.

## Logical layers
| Layer | Responsibilities | Typical interfaces |
|---|---|---|
| Experience | Web/mobile/desktop, voice, accessibility, streaming | HTTPS, WebSocket, WebRTC |
| Identity and tenancy | Authentication, authorization, tenant scope | OIDC, OAuth2, RBAC/ABAC |
| Application | Conversation, projects, files, billing, tasks | REST, GraphQL, events |
| API edge | Routing, quotas, validation, rate limits | HTTP, gRPC |
| Context engineering | History selection, prompt assembly, token budgets | Typed context objects |
| Orchestration | Planning, workflow state, retries, handoffs, approvals | State machine, DAG, events |
| Model gateway | Provider adapters, model routing, fallback | Provider APIs |
| Inference | Loading, batching, cache, decoding, streaming | HTTP/gRPC |
| Tool execution | Search, code, browser, files, MCP, APIs | Function calls, MCP |
| Knowledge | Source intake, lexical/vector/graph retrieval | Search/query APIs |
| Memory | Session state, task checkpoints, governed durable facts | DB/event store |
| Multimodal | Image/audio/video/document/spatial pipelines | Media APIs/object storage |
| Trust and control | Safety, policy, approval, audit, provenance | Policy decision/enforcement |
| Evaluation and operations | Quality, latency, cost, reliability, incidents | Logs/metrics/traces |
| Infrastructure | CPU/GPU, network, storage, scheduler, secrets | Cloud/runtime APIs |

These are logical boundaries, not a requirement for one process or microservice per layer.

## Control plane vs data plane
The control plane manages identity, policies, registries, quotas, routing configuration and deployments. The data plane processes live requests, assembles context, invokes models/tools, retrieves evidence and streams responses. Small systems may keep both in one application with separate modules; larger systems may separate them for isolation and scale.

![Control/data plane](../../../assets/ai-systems-atlas/control-data-plane.svg)

## Request lifecycle
1. Receive request; assign request, tenant, session and trace IDs.
2. Authenticate and authorize resources.
3. Validate input, modality, limits and policy.
4. Classify intent and required capabilities.
5. Assemble authorized context and retrieval evidence.
6. Select model and execution profile using capability, locality, quality, latency and cost.
7. Invoke model; stream output or receive a structured tool request.
8. Validate tool name and arguments against a versioned schema.
9. Authorize the requested operation independently of model intent.
10. Execute with bounded time, scope and resources; record side effects.
11. Return tool result to model if another reasoning step is needed.
12. Validate output, safety, citations and format.
13. Persist only permitted state and emit audit/telemetry.
14. Return response and usage.

## Boundary contract
Every boundary specifies request/response schema, identity and tenant scope, timeout/retry/idempotency, payload/token/cost limits, errors, trace IDs, data classification, retention and provenance.

## Failure containment
| Failure | Control |
|---|---|
| Provider outage | Circuit breaker, bounded fallback, degraded response |
| Tool timeout | Deadline, cancellation, retry only if idempotent |
| Retrieval conflict | Report conflict or abstain |
| Context overflow | Deterministic compaction with audit |
| Queue overload | Backpressure and admission control |
| Invalid output | Schema validation and bounded retry |
| Compromised tool | Revoke grant, isolate worker, preserve evidence |
| Cost runaway | Per-task budget and kill switch |

## Architecture decision inputs
Measure concurrency, context length, p95/p99 latency, modality mix, GPU residency, privacy boundary, offline requirement, recovery target, operating skills and budget before selecting topology.
