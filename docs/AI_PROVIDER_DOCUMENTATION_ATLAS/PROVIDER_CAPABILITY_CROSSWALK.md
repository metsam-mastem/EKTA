# Provider Capability Crosswalk

**Document ID:** EKTA-AIPDA-XW-0001  
**Status:** RESEARCH BASELINE — NOT A FEATURE-PARITY MATRIX  
**As of:** 2026-12-23

## Comparison method

Compare the exact product/API surface and model/version. A capability documented for one API, model, cloud region or plan must not be generalized to every surface from that vendor. UNKNOWN is not equivalent to UNSUPPORTED.

| Capability domain | OpenAI | Anthropic Claude | DeepSeek | Gemini API | Google Cloud Gemini platform |
|---|---|---|---|---|---|
| Direct model API | Responses API; Chat Completions supported | Messages API | Chat Completions and compatibility surfaces | GenerateContent and Interactions APIs | Platform model APIs |
| Agent runtime | Agents API / Agents SDK | Managed Agents / Agent SDK | Application-managed loop unless a surface documents otherwise | Interactions API and SDK paths | Managed Agents / ADK / Studio |
| Tool invocation | Function calling, built-in tools, remote MCP | Tool use, MCP connector | Tool calls in API schema; verify per model | Function calling and tools | MCP servers and platform tool governance |
| Stateful sessions | Response chaining / Conversations | Managed Agent sessions; application-managed Messages history | Application-managed unless endpoint documents otherwise | Interactions API stateful surface | Managed agent sessions |
| Multimodal | Text, image and modality-specific endpoints | Model/API-specific content blocks | Verify per current model and endpoint | Model-dependent text, image, audio and video | Model and platform dependent |
| Retrieval / files | File search and vector stores | Surface-specific files and tools | Application-side retrieval unless API docs state otherwise | File search / grounding features are API- and model-specific | Cloud data integrations and platform services |
| Structured output | Structured Outputs / JSON schema | Model/API-dependent structured output | JSON Output documented | Structured output by API/model | API/model dependent |
| SDKs | Official SDKs and platform tooling | Official multi-language SDKs and CLI | OpenAI-compatible client patterns; verify official SDK status | Google Gen AI SDKs | Cloud libraries, ADK and CLI |
| MCP | Remote MCP tools on supported surfaces | Remote MCP connector | No blanket native MCP claim | Depends on host/platform surface | Official remote MCP servers and Developer Knowledge MCP |
| Enterprise governance | Project controls and supported security features | Organization/workspace controls; platform-specific | Contract/API controls assessed separately | AI Studio and Cloud governance differ | IAM, Agent Gateway, Model Armor and observability |

## Adapter design consequences

1. Keep provider-native request and response payloads lossless at the adapter boundary.
2. Use a normalized capability vocabulary only as an index; retain provider-specific extensions and evidence.
3. Track capability at provider + product surface + model ID + model revision + region + observed date.
4. Distinguish model tool-call generation from application authorization and tool execution.
5. Distinguish consumer product features from public developer API features.
6. Keep local/offline capability separate from hosted API compatibility.
7. Record API deprecations and migrations as versioned change events.

## EKTA implementation mapping

- Provider identity, adapter and model selection: docs/AI_PLATFORM_RUNTIME/.
- Agent lifecycle and sandbox: docs/AGENT_ECOSYSTEM/.
- Tool permissions and execution: Plugin Orchestration.
- MCP protocol and retrieval: existing Knowledge Intelligence / MCP authorities.
- Skills packaging: docs/AGENT_SKILLS_STANDARD/.
- Source provenance and acquisition state: SOURCE/.

## Evidence limits

This crosswalk is an initial interpretation of selected official pages. It is not a benchmark, procurement score, security certification, pricing comparison or live integration test. Provider documentation is authoritative for its own interface, not neutral evidence of relative quality.
