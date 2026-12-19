# Provider Protocol and Platform Capability Matrix

**Document ID:** EKTA-AIPR-PROTOCOL-0001  
**Version:** 0.1.0  
**Research snapshot:** 2026-12-20  
**Status:** OFFICIAL DOCUMENTATION REVIEWED; adapter implementation partial

## 1. Architecture decision

AIPEA must not reduce every provider to a lowest-common-denominator chat-completions API. The provider adapter boundary normalizes identity, policy, usage and lifecycle while preserving protocol-specific capabilities and typed payloads.

A provider integration has four separate layers:

1. **Provider identity:** organization, endpoint, model family, region, account and service tier.
2. **Protocol adapter:** request/response encoding, streaming events, tool-call lifecycle, errors and provider-specific options.
3. **Capability profile:** text, vision, audio, video, embeddings, structured output, tool use, search, computer use and stateful interactions.
4. **Policy profile:** locality, data egress, retention, credential reference, allowed tools, quotas and approval requirements.

A protocol adapter must not claim capabilities merely because a provider or model name is registered. Capabilities are discovered or verified per model/version and recorded with evidence.

## 2. Official protocol comparison

| Provider / protocol | Primary interface | Platform capabilities documented | Adapter status in EKTA |
|---|---|---|---|
| OpenAI | Responses API | Text and image inputs, stateful response chaining, built-in web/file search and computer use, function calling, remote MCP | Candidate; current generic adapter targets Chat Completions, not Responses |
| Anthropic Claude | Messages API | Message blocks, tool use and streaming events | Candidate; dedicated adapter NOT IMPLEMENTED |
| Google Gemini | generateContent / streamGenerateContent | Multimodal prompts including text, audio and video depending on model | Candidate; dedicated adapter NOT IMPLEMENTED |
| OpenAI-compatible servers | Chat Completions compatibility | Common text/chat surface; capability differences are server/model-specific | Initial adapter implemented with injected transport |
| Ollama / llama.cpp | Existing EKTA local inference interface | Local model inventory and chat | Existing transport reused through LocalInferenceAdapter |

## 3. OpenAI adapter direction

OpenAI recommends Responses for new projects; Chat Completions remains supported. Responses exposes agent-oriented primitives such as built-in tools, stateful interactions, multimodal input and remote MCP. Therefore:

- Keep the existing OpenAI-compatible Chat Completions adapter for compatible local servers and gateways.
- Add a dedicated Responses adapter rather than pretending Chat Completions fully represents Responses.
- Preserve typed response events and tool-call states; do not flatten them into plain text.
- Treat built-in tools and remote MCP as separately authorized capabilities.
- Implement streaming as an event protocol, not a string callback.

## 4. Anthropic adapter direction

Anthropic Messages uses its own request/response model and tool-use blocks. Implement a dedicated adapter that preserves content blocks, tool-use identifiers, tool results, stop reasons and streaming event types. Do not translate Anthropic tool-use state into an OpenAI function-call shape until the semantic mapping has explicit conformance tests.

## 5. Gemini adapter direction

Gemini's generateContent and streamGenerateContent surfaces support multimodal request content according to model capability. The adapter must preserve modality-specific part structures, safety metadata, grounding metadata where returned, usage metadata and candidate/finish semantics. Capability must be model-version-specific.

## 6. MCP integration boundary

MCP is a tool/context protocol, not a model API. It uses JSON-RPC messages, version and capability negotiation, and server-provided resources, prompts and tools. HTTP-based authorization is a separate concern. MCP tool invocation remains governed by EKTA Plugin Orchestration; the model adapter may expose an approved tool description but cannot authorize or directly execute the tool.

## 7. Canonical request evolution

The initial `ModelRequest` is text-only. Before multimodal or advanced provider adapters are declared available, evolve the contract to typed content parts:

- `TextPart`
- `ImagePart` (URI or content reference, MIME type, digest, access scope)
- `AudioPart` (input/output mode, codec, sample rate, duration)
- `VideoPart` (frame/time references, codec and duration)
- `DocumentPart` (media type, source reference, page/range metadata)
- `ToolDefinition` and `ToolResult` (schema, invocation ID, approval reference, result trust)
- `StructuredOutputConstraint`
- `ConversationStateReference`

Do not inline large binary payloads into ordinary chat JSON. Use EKTA artifact references and bounded streaming/upload mechanisms.

## 8. Required conformance per adapter

- Request and response schema validation.
- Model identity and capability verification.
- Error taxonomy with retryability.
- Streaming event ordering and terminal-state handling.
- Tool-call round-trip and denial behavior.
- Usage accounting and cost metadata.
- Timeout, cancellation and response-size limits.
- Credential redaction and secret-reference handling.
- Locality, region and data-egress policy enforcement.
- Multimodal payload integrity and source provenance where applicable.

## 9. Sources

See [PROVIDER_SOURCE_REGISTER.csv](PROVIDER_SOURCE_REGISTER.csv) for the official documentation URLs and review date. The register records documentation provenance, not legal approval, service availability, account access or live compatibility testing.
