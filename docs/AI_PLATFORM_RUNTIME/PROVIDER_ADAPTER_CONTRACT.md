# Provider Adapter Contract

**Document ID:** EKTA-AIPR-PROVIDER-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — adapter boundary and OpenAI-compatible adapter library; provider connectivity NOT RUN

## Responsibilities

A provider adapter translates the normalized EKTA request/response contract to one provider protocol. It must not choose workflow steps, grant tools, alter user permissions, persist memory or silently move data between locality domains.

## Provider registration fields

- Stable provider ID and adapter type.
- Locality: local or remote.
- Explicit endpoint and model identifiers.
- Declared capabilities.
- Enabled/disabled state.
- External secret reference, never a secret value.
- Timeout and provider-specific limits.
- Terms, data retention and region metadata to be added before production onboarding.

## Initial implementation

`OpenAICompatibleAdapter` uses an injected JSON transport and targets the standard `/chat/completions` route. This supports compatible endpoints, including local model servers that expose that API. The adapter does not instantiate an HTTP client or make requests until the caller invokes it.

## Security requirements

1. Remote access is governed by ModelGateway, not by adapter self-declaration.
2. Credentials are injected by the composition root or secret manager.
3. No credential may be written to registry JSON, source control, model context or logs.
4. Endpoint must be explicit HTTP(S); production remote endpoints require TLS.
5. Apply timeouts, response-size limits, network egress allowlists and redaction in the transport.
6. Provider errors must be classified; only transient availability failures may be retryable.
7. Adapter output is untrusted and must be validated before downstream tool execution.

## Conformance tests

Tests use an in-memory fake transport. They verify mapping, usage parsing, secret injection, timeout classification, malformed response rejection and local-only policy. They do not prove compatibility with a live Ollama, vLLM, LiteLLM, OpenAI or other server.
