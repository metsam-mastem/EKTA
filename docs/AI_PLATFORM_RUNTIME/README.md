# AI Platform Runtime — Model Gateway Vertical Slice

**Document ID:** EKTA-AIPR-0001  
**Version:** 0.1.0  
**Status:** INITIAL RUNTIME SLICE IMPLEMENTED; focused contract CI passed on code revision 85bdd5902d46c7f4645d4dd904d35988d9654f32; later changes are documentation/source-register only  
**Parent authority:** AI Systems Engineering Atlas (EKTA-AISEA-0001)

## Purpose

This package starts the executable AI Platform runtime without creating a second agent engine, tool registry, memory store, workflow planner or application shell. It composes existing EKTA authorities and adds a provider-neutral model gateway boundary.

## Provider research\n\n- [Provider protocol matrix](PROVIDER_PROTOCOL_MATRIX.md)\n- [Official provider source register](PROVIDER_SOURCE_REGISTER.csv)\n\n## System decomposition

| Capability | Canonical EKTA owner | Integration rule |
|---|---|---|
| System taxonomy and architecture | AI Systems Engineering Atlas | Reference; do not duplicate |
| Provider-neutral model selection | AI Platform Runtime | New bounded gateway |
| Agent definitions and lifecycle | Agent Ecosystem | Reuse existing agent profiles/runtime |
| Workflow planning and capability policy | Plugin Orchestration | Reuse planner and grants |
| Retrieval and MCP | Knowledge Intelligence / RAG Atlas | Reuse retrieval and protocol adapters |
| Durable memory | UCM | Reuse canonical memory contract |
| UI and workspace | EKTA Studio / UWIA | Expose gateway through existing API/workbench |
| Jobs, evidence and audit | EKTA Runtime and evidence contracts | Extend existing records, do not create a parallel ledger |

## Current vertical slice

- runtime/ekta_runtime/model_gateway.py: provider adapter protocol, explicit locality policy, capability filtering, deterministic provider ordering and bounded retryable fallback.
- schemas/ai-platform-request.schema.json: request envelope contract.
- tests/test_model_gateway.py: fake-adapter conformance and policy tests.
- The OpenAI-compatible adapter uses an injected transport. `LocalInferenceAdapter` bridges the gateway to EKTA's existing loopback-only Ollama/llama.cpp inference service; it does not duplicate that HTTP client. No provider SDK, credential discovery, persistent job queue or model download is included.

## Locality and privacy invariants

1. local_only never routes to a remote adapter.
2. Remote adapters are ineligible unless remote_access_enabled=True is explicitly configured.
3. prefer_local orders local providers first; remote fallback requires explicit remote enablement and a retryable provider-unavailable error.
4. Provider hints are exact constraints, not suggestions.
5. The gateway does not read API keys, infer permissions or send data to providers by itself.
6. Adapter implementations must separately implement timeouts, cancellation, redaction, provider-specific limits and secure secret retrieval before production use.

## Worker and tool execution boundary

The gateway is not a worker scheduler. Agent lifecycle, workflow DAG planning, tool grants and human approval remain under Agent Ecosystem and Plugin Orchestration. Any future worker adapter must declare: worker ID/version; accepted job schema; input/output artifact types; resource limits; timeout/cancellation; idempotency; filesystem/network permissions; isolation mode; health state; evidence outputs; and terminal states. The model must never grant its own worker permissions.

## Planned services

| Service | First responsibility | Implementation state |
|---|---|---|
| Model Gateway | Provider-neutral model invocation boundary | Initial library slice added |
| Model Capability Inventory | Normalize model/provider capabilities and locality | NOT IMPLEMENTED |
| Worker Adapter Contract | Bind existing workflow tasks to isolated workers | DOCUMENTED in this package |
| Context Assembly Adapter | Compose session + UCM + RAG evidence | NOT IMPLEMENTED |
| Tool Broker Adapter | Route approved tools through Plugin Orchestration | Existing planner; execution remains gated |
| Run/Evaluation Adapter | Attach traces, metrics and evaluations to runs | NOT IMPLEMENTED |
| Multimodal Job Adapter | Route image/audio/video/document tasks | NOT IMPLEMENTED |
| Billing/Usage Meter | Token, compute and provider cost accounting | NOT IMPLEMENTED |

## API integration sequence

1. Add gateway configuration to the existing EKTA Runtime settings.
2. Extend the existing loopback-only `POST /api/v1/ai/platform/chat` facade to approved remote providers only after credential, egress and policy gates are implemented.
3. Add provider health and capability inventory as read-only endpoints.
4. Add durable job state by extending the existing runtime ledger.
5. Connect context assembly to UCM and Knowledge Intelligence.
6. Connect tool execution only through Plugin Orchestration authorization and broker.
7. Add evaluation, cost accounting and audit references before enabling production traffic.

A loopback-only facade is integrated at `POST /api/v1/ai/platform/chat`; it routes local Ollama/llama.cpp requests through the provider-neutral gateway while reusing the existing local inference transport. Remote routing remains disabled.

## Verification

Run from repository root:

```bash
python -m pytest tests/test_model_gateway.py -q
python -m json.tool schemas/ai-platform-request.schema.json
```

Focused GitHub Actions run #32 passed on the code revision identified above. The full EKTA validation run remains separate. Fake-adapter tests do not verify a real provider, network path, model quality, latency, cost or production security.


## User-facing capability composition

[UCAP](../UNIVERSAL_AI_ACCESSIBILITY/INTEGRATION_CROSSWALK.md) consumes this gateway through a bounded adapter. User experience, task planning, consent, capability resolution and preview remain outside the model gateway; locality policy and provider execution remain authoritative here.
