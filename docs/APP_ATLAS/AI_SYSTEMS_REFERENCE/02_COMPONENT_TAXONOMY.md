# 02 — Component Taxonomy and Architecture Patterns

## Terminology
| Term | Meaning | Not equivalent to |
|---|---|---|
| Model | Learned parameters and model computation | Product or agent |
| Inference runtime | Software loading and executing a model | Model weights |
| Model endpoint | API/network interface to inference | Entire platform |
| Agent | Instructions + model + tools + state + control loop | Any chatbot |
| Agent runtime | Executes agent loop and handoffs | Model |
| Workflow engine | Orchestrates steps and state | LLM |
| Tool | Bounded callable capability | Permission to use it |
| Adapter | Translates an internal contract to provider/system API | Business logic |
| RAG | Retrieval plus evidence-conditioned generation pattern | Vector DB |
| MCP | Protocol for AI apps to use tools/resources/prompts | Agent framework |
| SaaS | Software delivery model | Internal architecture |
| PaaS | Platform delivery model | Microservices |
| IaaS | Infrastructure delivery model | AI model |
| MaaS | Model capability delivered through a service/API | Model architecture |
| Microservices | Independently deployable services with explicit contracts | Mandatory maturity stage |

## Architecture patterns
- **Modular monolith:** one deployable application with strict modules; preferred for a resource-constrained MVP.
- **Service-oriented architecture:** coarse-grained independently managed capabilities.
- **Microservices:** independently deployed units with network contracts, ownership, observability and failure handling.
- **Event-driven:** asynchronous event/message communication; requires idempotency, ordering, replay and dead-letter policy.
- **Serverless:** managed event/request execution; evaluate cold starts, GPU residency and duration limits.
- **Edge/local-first:** user-controlled compute and data; account for thermal, battery, storage and update constraints.
- **Hybrid cloud:** policy-aware routing between local and remote models with explicit data-egress controls.

## Orthogonality
A SaaS product may be a modular monolith or microservices. A model may be MaaS while its consumer is SaaS. A self-hosted app may run on IaaS or a workstation. Record architecture style separately from service-delivery model.

## Service extraction heuristic
Extract a component only when there is measurable independent scaling, security/data-residency boundary, release cadence, ownership, runtime/hardware incompatibility, fault-containment need or reusable API contract. Do not split solely because a diagram has many boxes.

## Decision record
Record context, drivers, alternatives, selection, consequences, reversibility, migration triggers, evidence, owner and operating cost.
