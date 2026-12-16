# ORCHESTRATION-ATLAS — Tool and Engine Matrix

**Document ID:** EKTA-OA-TM-0001  
**Version:** 0.1.0  
**Status:** PRELIMINARY / RESEARCH_REQUIRED  
**Review date:** 2026-12-16

This matrix is a role-based shortlist, not a final ranking or compatibility certification. Tool selection must account for exact version, license, governance, supported platforms, resource footprint, security model and operational burden.

## 1. Workflow and durable execution

| Project | Primary role | Execution model | Initial fit |
|---|---|---|---|
| Temporal | Durable application workflows | Durable workflow runtime | Long-running, failure-resilient business/process workflows |
| Apache Airflow | Data pipeline scheduling | DAG scheduler and executors | Batch and scheduled data pipelines |
| Prefect | Python workflow orchestration | Python-native flows | Dynamic Python workflows |
| Dagster | Asset-centric data orchestration | Asset/job orchestration | Data assets, lineage and materialization |
| Kestra | Declarative event/workflow automation | YAML flows and plugins | Cross-language event-driven automation |
| Argo Workflows | Kubernetes-native workflows | Container steps on Kubernetes | Containerized cluster jobs |
| Flyte | Typed data/ML workflows | Kubernetes-oriented tasks | Reproducible ML and data workloads |
| Luigi | Dependency-driven batch pipelines | Python task graph | Lightweight batch dependency management |

## 2. Automation and integration

| Project | Primary role | Important boundary |
|---|---|---|
| n8n | Visual workflow automation | Review license terms for intended commercial use |
| Node-RED | Event and device flow programming | Not a general durable workflow engine |
| Activepieces | Integration automation | Verify core/enterprise feature boundaries |
| Apache NiFi | Dataflow management | Optimize for data movement and provenance |
| StackStorm | Event-driven operations automation | Strong operational automation focus |
| Windmill | Script and internal-tool workflows | Evaluate worker/runtime deployment model |

## 3. AI and agent orchestration

| Project | Primary role | Important boundary |
|---|---|---|
| LangGraph | Stateful graph-based agent workflows | Framework; surrounding production services remain separate |
| CrewAI | Role/task-based multi-agent workflows | Validate control and determinism for critical operations |
| Microsoft Agent Framework | Agent and multi-agent application framework | Evaluate SDK/runtime and Microsoft ecosystem fit |
| OpenAI Agents SDK | Tool-using agents, handoffs and tracing | Provider ecosystem and deployment boundary |
| Haystack | Retrieval and AI pipelines | Strong retrieval/data pipeline orientation |
| LlamaIndex | Data-connected LLM applications and agents | Knowledge/data integration focus |
| Dify | Visual AI application and workflow platform | Review exact license and edition boundaries |
| Langflow | Visual AI flow construction | Validate production execution and governance needs |
| Pydantic AI | Typed Python agent applications | Code-first framework, not a full orchestration platform |

## 4. Infrastructure and deployment

| Project | Primary role | Initial fit |
|---|---|---|
| Kubernetes | Container cluster orchestration | Multi-node production/edge clusters |
| K3s | Lightweight Kubernetes distribution | Resource-constrained edge/lab nodes |
| Docker Compose | Multi-container application definition | Local development and small deployments |
| Podman | Container engine and pod management | Daemonless/local container workflows |
| Nomad | Workload scheduler | Mixed workload scheduling |
| Ansible | Configuration and task automation | Host configuration and repeatable operations |
| OpenTofu | Infrastructure as code | Declarative infrastructure lifecycle |
| Pulumi | Infrastructure as code | Programmatic infrastructure definitions |

## 5. Messaging, state and observability

| Project | Primary role | Selection concern |
|---|---|---|
| NATS | Messaging and request/reply | JetStream needs and durability configuration |
| RabbitMQ | Message broker | Queue semantics and operational topology |
| Apache Kafka | Distributed event streaming | Operational and storage overhead |
| Redpanda | Kafka-compatible event streaming | Compatibility and license/edition review |
| PostgreSQL | Relational state and metadata | Durable job/control-plane state |
| SQLite | Embedded local state | Single-host and concurrency constraints |
| Valkey | In-memory data structure store | Persistence and failover requirements |
| OpenTelemetry | Telemetry instrumentation/specification | Pair with compatible collectors/backends |
| Prometheus | Metrics collection | Metrics, not full trace/log storage |
| Grafana | Observability visualization | Requires configured data sources |

## 6. Hardware, embedded, robotics and industrial

| Project / standard | Primary role | Selection concern |
|---|---|---|
| ROS 2 | Robotics middleware and distributed graph | Real-time guarantees depend on platform and configuration |
| Eclipse Zenoh | Distributed communication/data fabric | Evaluate transport and deployment constraints |
| Eclipse Mosquitto | MQTT broker | Lightweight IoT messaging |
| Eclipse Kura | IoT edge gateway | Hardware and platform support |
| OpenPLC | PLC runtime/tooling ecosystem | Safety certification and hardware support must be assessed separately |
| Node-RED | IoT flow integration | Not a safety PLC |
| OPC UA | Industrial interoperability standard | Security profiles and information models |
| Modbus | Industrial device protocol | Limited native security; isolate and protect network |
| EtherCAT | Real-time industrial Ethernet | Specialized controller/network hardware |
| Zephyr RTOS | Embedded operating system | Board support and safety qualification requirements |
| FreeRTOS | Embedded real-time kernel | Integration and certification depend on target/application |

## 7. Preliminary selection guidance

- Mobile/local MVP: existing EKTA Python runtime, SQLite, FastAPI, deterministic plan-only workflow service; avoid Kubernetes and heavyweight brokers initially.
- Workstation: add a durable workflow engine only when retries, long-running jobs or recovery justify its operational cost.
- Data pipelines: compare Airflow, Dagster, Prefect and Kestra using the actual data lifecycle and operator skill.
- Agent workflows: compare LangGraph, CrewAI, Microsoft Agent Framework and provider SDKs using state persistence, control flow, evals, tool isolation and handoff requirements.
- Edge/robotics: evaluate ROS 2, Zenoh and MQTT by latency, topology, QoS, platform support and failure behavior.
- Industrial control: separate supervisory orchestration from safety-critical control loops. Do not route hard real-time or safety interlocks through a general-purpose cloud workflow engine.

## 8. Scoring rubric for the next research increment

Score each candidate from 0–5, with evidence:
1. Functional fit (20%)
2. Reliability and recovery (15%)
3. Security and governance (15%)
4. Platform and hardware compatibility (10%)
5. Resource footprint (10%)
6. License and commercial rights (10%)
7. Integration/API quality (10%)
8. Community and maintenance health (5%)
9. Observability and testability (5%)

Do not compute an aggregate score until each criterion has source-backed observations. Unknown values remain UNKNOWN, not zero or inferred.


## 9. Additional candidates identified during discovery

These candidates should be included in the next evidence review rather than silently omitted from the landscape.

| Project | Primary role | Research question |
|---|---|---|
| Netflix Conductor | Microservice/workflow orchestration | Compare event/task model, persistence, deployment and license |
| Trigger.dev | Durable background jobs and AI workflows | Compare TypeScript ergonomics, durability, self-hosting and edition boundaries |
| Hatchet | Background task and workflow orchestration | Compare worker model, retries, concurrency and license |
| Inngest | Event-driven durable functions | Verify exact license/terms and self-hosted feature parity |
| Dapr Workflows | Workflow capability within distributed application runtime | Compare state store, pub/sub and sidecar operational cost |
| Apache DolphinScheduler | Distributed data workflow scheduling | Compare UI, worker architecture, resource needs and connector ecosystem |

Discovery references:
- https://github.com/Netflix/conductor
- https://github.com/triggerdotdev/trigger.dev
- https://github.com/hatchet-dev/hatchet
- https://github.com/inngest/inngest
- https://github.com/dapr/dapr
- https://github.com/apache/dolphinscheduler

Discovery evidence includes current orchestration landscape comparisons and project listings; it does not replace primary-source license, release, security and compatibility review. See https://awesome-alternatives.com/categories/workflow-orchestration/ and https://prosperinoss.com/open-source/workflow-orchestration.
