# AI Business Ecosystem — Source Register

**Status:** RESEARCHED CANDIDATES · **Access date:** 2026-12-16  
Official project documentation and repository metadata take precedence. URLs are discovery entry points; each dependency requires exact release, license, security, compatibility and business-use review before adoption.

## Model serving and gateway
- Ollama — https://github.com/ollama/ollama
- vLLM — https://github.com/vllm-project/vllm
- llama.cpp — https://github.com/ggml-org/llama.cpp
- LiteLLM — https://github.com/BerriAI/litellm

## Agent frameworks
- LangGraph — https://github.com/langchain-ai/langgraph
- CrewAI — https://github.com/crewAIInc/crewAI
- Microsoft Agent Framework — https://github.com/microsoft/agent-framework
- Pydantic AI — https://github.com/pydantic/pydantic-ai

## Knowledge and retrieval
- LlamaIndex — https://github.com/run-llama/llama_index
- Haystack — https://github.com/deepset-ai/haystack
- Dify — https://github.com/langgenius/dify
- Qdrant — https://github.com/qdrant/qdrant
- pgvector — https://github.com/pgvector/pgvector

## Workflow and integrations
- n8n — https://github.com/n8n-io/n8n
- Activepieces — https://github.com/activepieces/activepieces
- Node-RED — https://github.com/node-red/node-red
- React Flow — https://github.com/xyflow/xyflow

## Data, identity and governance
- PostgreSQL — https://www.postgresql.org/
- Valkey — https://github.com/valkey-io/valkey
- Keycloak — https://github.com/keycloak/keycloak
- OpenFGA — https://github.com/openfga/openfga

## Observability and evaluation
- Langfuse — https://github.com/langfuse/langfuse
- Arize Phoenix — https://github.com/Arize-ai/phoenix
- Ragas — https://github.com/explodinggradients/ragas
- OpenTelemetry — https://opentelemetry.io/

## Business systems and billing candidates
- ERPNext — https://github.com/frappe/erpnext
- Odoo — https://www.odoo.com/
- HubSpot developer platform — https://developers.hubspot.com/
- Zoho CRM API — https://www.zoho.com/crm/developer/docs/api/
- Lago — https://github.com/getlago/lago
- PostHog — https://github.com/PostHog/posthog

## Security and regulatory references
- OWASP GenAI Security Project — https://genai.owasp.org/
- NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework
- NIST SSDF — https://csrc.nist.gov/pubs/sp/800/218/final
- EU AI Act — https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- GDPR — https://eur-lex.europa.eu/eli/reg/2016/679/oj

## License and source policy

- Do not infer “open source” from a public GitHub repository.
- n8n uses a Sustainable Use License; assess SaaS, embedded and customer-editable workflow scenarios before adoption.
- MinIO is AGPLv3; include only after a deliberate copyleft/commercial review.
- Redis licensing changed; Valkey is listed as an alternative candidate, but exact package and module licenses still require review.
- Dify, Lago, PostHog and other projects may have edition-specific, dual-license or changing terms. Verify the exact tag and dependencies.
- Model weights, datasets, custom nodes, connector APIs and SaaS services have separate terms from the framework code.
- Record SPDX identifier, source commit/tag, dependency tree, notices, SBOM and legal decision in the future canonical adapter manifest.

## Research limitations

This register is a curated starting inventory, not an exhaustive web crawl, license opinion, security audit or proof that any candidate was installed, benchmarked or tested. Do not redistribute third-party source, weights, datasets or media based on this list alone.
