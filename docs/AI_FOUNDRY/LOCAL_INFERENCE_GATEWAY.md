# EKTA Local Inference Gateway

**Status:** first executable adapter layer; provider runtime installation and model readiness are separate gates.

## Purpose

The Local Inference Gateway connects the existing EKTA runtime to locally hosted model servers without introducing a second agent framework. It is an adapter and API boundary, not an agent executor.

## Supported providers

| Provider | Default loopback endpoint | Discovery | Chat |
|---|---|---|---|
| Ollama | `http://127.0.0.1:11434` | `GET /api/tags` | `POST /api/chat` |
| llama.cpp server | `http://127.0.0.1:8080` | `GET /v1/models` | `POST /v1/chat/completions` |

Optional endpoint overrides:
- `EKTA_OLLAMA_URL`
- `EKTA_LLAMA_CPP_URL`

Only plain HTTP to a literal loopback IP address is accepted. DNS names, remote hosts, HTTPS, URL credentials, redirects and environment proxies are rejected/disabled. The service does not probe providers during import or startup.

## API

- `GET /api/v1/ai/providers` — report configured providers without contacting them.
- `GET /api/v1/ai/models/{provider_id}` — explicitly query one local provider's model list.
- `POST /api/v1/ai/chat` — send a bounded, non-streaming chat request to the selected local model.

Example:

```bash
curl -s http://127.0.0.1:8000/api/v1/ai/providers
curl -s http://127.0.0.1:8000/api/v1/ai/models/ollama
curl -s -X POST http://127.0.0.1:8000/api/v1/ai/chat \
  -H 'Content-Type: application/json' \
  -d '{"provider_id":"ollama","model":"qwen3:4b","messages":[{"role":"user","content":"سلام"}]}'
```

The chat endpoint accepts only `system`, `user` and `assistant` messages. Tool calls, arbitrary functions, remote model endpoints, automatic downloads, model installation and agent execution are not supported.

## Security and operating boundaries

- All API routes require a loopback client and reject cross-origin/cross-site requests.
- Provider endpoints are validated before every request; redirects and proxy environment variables are disabled.
- Requests and responses are size-bounded; network timeouts are enforced.
- Provider output is returned as untrusted text. It is not executed, interpreted as code, or used to authorize tools.
- No credentials are accepted or persisted by this adapter.
- The gateway uses Python standard-library HTTP clients; it adds no mandatory runtime dependency.
- A provider marked `not_probed` is only configured, not proven reachable.
- Model discovery is not model installation. An empty model list is not a successful inference test.

## Acceptance gates still open

1. Install Ollama and/or llama.cpp on a target machine and record exact version and binary hashes.
2. Acquire a model through the governed AI Foundry lock process; verify its SHA-256 manifest and model-specific license.
3. Run a real local model smoke test and record hardware, model revision, quantization, latency and memory use.
4. Verify no network egress with the machine disconnected or firewall-denied.
5. Connect this gateway to agent orchestration only through separately authorized, auditable task policies.

The first increment is tested with a fake loopback HTTP server. It does not claim that a real model runtime or model weights are installed.
