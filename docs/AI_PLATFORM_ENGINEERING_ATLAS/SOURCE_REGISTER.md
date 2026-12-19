# AIPEA — Technology and Source Register

**Document ID:** EKTA-AIPEA-SOURCES-0001  
**Version:** 0.1.0  
**Status:** RESEARCHED — initial discovery; compatibility and licensing review remain

This is a curated starting point, not an exhaustive catalog. Upstream projects remain authoritative for release versions, installation requirements, license texts and security advisories. Listing is not adoption.

## Protocols, APIs and integration
- Model Context Protocol: https://modelcontextprotocol.io/specification/
- OpenAPI: https://www.openapis.org/
- gRPC: https://grpc.io/
- OpenAPI Generator: https://github.com/OpenAPITools/openapi-generator
- IBM ContextForge gateway/registry: https://github.com/IBM/mcp-context-forge
- A2A protocol: https://a2a-protocol.org/

## Agent runtime and orchestration
- LangGraph: https://github.com/langchain-ai/langgraph
- LlamaIndex: https://github.com/run-llama/llama_index
- Haystack: https://github.com/deepset-ai/haystack
- Semantic Kernel: https://github.com/microsoft/semantic-kernel
- Dify: https://github.com/langgenius/dify
- Flowise: https://github.com/FlowiseAI/Flowise
- n8n: https://github.com/n8n-io/n8n

## Inference and model serving
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- Ollama: https://github.com/ollama/ollama
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Hugging Face TGI: https://github.com/huggingface/text-generation-inference
- LiteLLM: https://github.com/BerriAI/litellm

## Retrieval, storage and knowledge
- Qdrant: https://github.com/qdrant/qdrant
- pgvector: https://github.com/pgvector/pgvector
- Milvus: https://github.com/milvus-io/milvus
- Weaviate: https://github.com/weaviate/weaviate
- Chroma: https://github.com/chroma-core/chroma
- OpenSearch: https://github.com/opensearch-project/OpenSearch
- Neo4j: https://github.com/neo4j/neo4j
- Kuzu: https://github.com/kuzudb/kuzu
- Apache AGE: https://github.com/apache/age
- DuckDB: https://github.com/duckdb/duckdb
- SQLite: https://sqlite.org/
- LanceDB: https://github.com/lancedb/lancedb
- LightRAG: https://github.com/HKUDS/LightRAG
- Microsoft GraphRAG: https://github.com/microsoft/graphrag
- Docling: https://github.com/docling-project/docling
- RAGFlow: https://github.com/infiniflow/ragflow

## Security, isolation and policy
- OWASP GenAI Security Project: https://genai.owasp.org/
- OWASP MCP Top 10: https://owasp.org/www-project-mcp-top-10/
- Open Policy Agent: https://github.com/open-policy-agent/opa
- Cedar: https://github.com/cedar-policy/cedar
- Keycloak: https://github.com/keycloak/keycloak
- SPIFFE/SPIRE: https://spiffe.io/
- OpenTelemetry: https://opentelemetry.io/
- gVisor: https://github.com/google/gvisor
- Firecracker: https://github.com/firecracker-microvm/firecracker
- Kata Containers: https://github.com/kata-containers/kata-containers

## Evaluation and observability
- Arize Phoenix: https://github.com/Arize-ai/phoenix
- MLflow: https://github.com/mlflow/mlflow
- Ragas: https://github.com/explodinggradients/ragas
- DeepEval: https://github.com/confident-ai/deepeval
- promptfoo: https://github.com/promptfoo/promptfoo
- Inspect AI: https://github.com/UKGovernmentBEIS/inspect_ai
- TruLens: https://github.com/truera/trulens

## User interfaces and delivery
- Open WebUI: https://github.com/open-webui/open-webui
- LibreChat: https://github.com/danny-avila/LibreChat
- AnythingLLM: https://github.com/Mintplex-Labs/anything-llm
- OpenHands: https://github.com/All-Hands-AI/OpenHands
- VS Code Extension API: https://code.visualstudio.com/api
- Tauri: https://github.com/tauri-apps/tauri
- Electron: https://github.com/electron/electron
- Capacitor: https://github.com/ionic-team/capacitor
- GitHub Actions: https://github.com/features/actions
- Dagger: https://github.com/dagger/dagger
- OpenTofu: https://github.com/opentofu/opentofu
- Docker Compose: https://github.com/docker/compose

## Commercial infrastructure
- Lago: https://github.com/getlago/lago
- Kill Bill: https://github.com/killbill/killbill
- Stripe Billing: https://stripe.com/billing
- Keygen: https://keygen.sh/
- OpenMeter: https://github.com/openmeterio/openmeter
- Polar: https://polar.sh/

## Standards and security references
- MCP specification: https://modelcontextprotocol.io/specification/
- OWASP Top 10 for LLM Applications 2026: https://genai.owasp.org/top-10-for-llm-applications-2026/
- OWASP MCP Top 10: https://owasp.org/www-project-mcp-top-10/
- OpenTelemetry semantic conventions: https://opentelemetry.io/docs/specs/semconv/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST Generative AI Profile: https://www.nist.gov/itl/ai-risk-management-framework

## Review requirements
Before selecting a candidate, record exact release/tag, license identifier and obligations, supported platforms, resource footprint, security advisories, maintenance activity, data handling, offline behavior, extension interfaces, migration/export path and measured fit. Recheck upstream documentation at implementation time.
