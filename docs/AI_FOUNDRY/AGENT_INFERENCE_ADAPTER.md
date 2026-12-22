# Governed Agent Inference Adapter

**Status:** IMPLEMENTED IN PR CANDIDATE  
**Scope:** text-only local model inference through the registered EKTA AgentRuntime.

## Flow

1. A local loopback client submits an objective, provider, model and optional preferred agent ID.
2. The service calls AgentRuntime.plan with the INSPECT capability.
3. Only a registered/available agent matching the request is selected.
4. The service loads that agent's checked-in profile and builds a bounded text-only prompt.
5. The existing LocalInferenceGateway sends one non-streaming request to Ollama or llama.cpp.
6. The result is returned as untrusted draft text.

## API

POST /api/v1/ai/agent/infer

Example request:

~~~json
{
  "provider_id": "ollama",
  "model": "qwen3:4b",
  "objective": "Review this proposed runtime design.",
  "preferred_agent_id": "ekta.orchestrator",
  "max_tokens": 512
}
~~~

The endpoint uses the same loopback and origin checks as the local chat endpoint. Request fields are strict; extra fields such as execute_tools are rejected.

## Safety boundary

- No tool calls, shell, file access, Git writes, downloads, deployment or device actions.
- The model's output is marked UNTRUSTED and never executed.
- AgentRuntime remains a planner; the adapter does not promote agent autonomy.
- Provider and model are explicit request inputs; no model is downloaded or selected automatically.
- If no registered agent matches, the service returns BLOCKED without contacting the provider.
- The endpoint does not claim that a real model is installed or available. A real inference smoke test requires a locally running provider and a selected model.

## Validation

Tests use a fake local HTTP provider and verify routing, output trust labels, no-tool behavior, blocked-agent behavior, loopback restrictions, strict request validation, HTTP failures, timeouts, unavailable providers and missing models.
