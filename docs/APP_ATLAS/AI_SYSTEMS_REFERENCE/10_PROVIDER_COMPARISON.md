# 10 — Provider and Product Comparison Method

## Comparison unit
A consumer product, developer API, model family and cloud platform are different units. State which one is compared. Compare public capabilities, not presumed private internals.

## Dimensions
Model families/modalities; API/structured output; tool calling; agent runtime; context/state; files/search; customization/hosting; local/self-hosted licensing; privacy/retention/residency; evaluation/monitoring; limits/availability/support; pricing/throughput/cost per completed task; portability; documentation/ecosystem.

## Public ecosystem map
| Ecosystem | Public direction | Qualification |
|---|---|---|
| OpenAI / ChatGPT | Consumer assistant, model APIs, Responses API, tools, Agents API/SDK, multimodal features | ChatGPT internals are not identical to API architecture; private topology is not public |
| Anthropic / Claude | Claude products/API, tool use, computer-use features, Claude Code | Availability varies by model, plan and API surface |
| Google / Gemini | Gemini products/APIs, multimodal models, Vertex AI/Agent Platform, ADK | Consumer product, AI Studio and Cloud have different boundaries |
| DeepSeek | Chat and model APIs, reasoning/coding models, tool calls, open model releases | Open weights, API features, hosting terms and variants must be evaluated separately |
| Open-weight ecosystem | Local runtimes and self-hosted models | Open weights do not imply unrestricted data/code/commercial rights |

This is a qualitative map, not a live benchmark or feature parity claim. Check current docs and terms before procurement.

## Scorecard
Score 1–5 only after evidence; unknown = NOT EVALUATED.
| Criterion | Weight | Evidence |
|---|---:|---|
| Task quality | 25% | Representative benchmark |
| Reliability | 15% | Repeated runs/failure analysis |
| Security/privacy | 15% | Contract and technical review |
| Latency/throughput | 10% | Target workload benchmark |
| Cost per success | 15% | End-to-end measurement |
| Interoperability | 10% | Adapter conformance |
| Local/offline | 5% | Deployment test |
| Governance/support | 5% | Docs/support evidence |

## Lock-in controls
Provider-neutral internal request/response contract, adapter conformance tests, capability discovery, routing policy and portable evaluation data. Preserve provider-specific capabilities behind explicit extensions; do not flatten material differences.

## Official sources
[OpenAI API](https://developers.openai.com/api/docs) · [OpenAI Agents architecture](https://developers.openai.com/api/docs/guides/agents-api/architecture) · [Anthropic docs](https://docs.anthropic.com/) · [Gemini API](https://ai.google.dev/gemini-api/docs) · [Google Agent Platform](https://cloud.google.com/products/agent-platform) · [DeepSeek API](https://api-docs.deepseek.com/) · [Hugging Face models](https://huggingface.co/models).
