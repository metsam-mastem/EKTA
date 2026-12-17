# ORCHESTRATION-ATLAS — Research and Source Register

**Document ID:** EKTA-OA-RS-0001  
**Version:** 0.1.0  
**Status:** INITIAL SOURCE SEED  
**Last reviewed:** 2026-12-16

## 1. Source policy

Prioritize primary project documentation, specifications, standards bodies, release notes, repository metadata and license files. Secondary comparisons are discovery aids only. Volatile fields (release, maintenance, stars, governance and license) require date-stamped verification.

## 2. Workflow and infrastructure sources

| Technology | Primary source |
|---|---|
| Temporal | https://docs.temporal.io/ · https://github.com/temporalio/temporal |
| Apache Airflow | https://airflow.apache.org/docs/ · https://github.com/apache/airflow |
| Prefect | https://docs.prefect.io/ · https://github.com/PrefectHQ/prefect |
| Dagster | https://docs.dagster.io/ · https://github.com/dagster-io/dagster |
| Kestra | https://kestra.io/docs/ · https://github.com/kestra-io/kestra |
| Argo Workflows | https://argo-workflows.readthedocs.io/ · https://github.com/argoproj/argo-workflows |
| Flyte | https://docs.flyte.org/ · https://github.com/flyteorg/flyte |
| Kubernetes | https://kubernetes.io/docs/ · https://github.com/kubernetes/kubernetes |
| K3s | https://docs.k3s.io/ · https://github.com/k3s-io/k3s |
| Nomad | https://developer.hashicorp.com/nomad/docs · https://github.com/hashicorp/nomad |
| Ansible | https://docs.ansible.com/ · https://github.com/ansible/ansible |
| OpenTofu | https://opentofu.org/docs/ · https://github.com/opentofu/opentofu |

## 3. Automation and messaging sources

| Technology | Primary source |
|---|---|
| n8n | https://docs.n8n.io/ · https://github.com/n8n-io/n8n |
| Node-RED | https://nodered.org/docs/ · https://github.com/node-red/node-red |
| Activepieces | https://www.activepieces.com/docs · https://github.com/activepieces/activepieces |
| Apache NiFi | https://nifi.apache.org/documentation/ · https://github.com/apache/nifi |
| StackStorm | https://docs.stackstorm.com/ · https://github.com/StackStorm/st2 |
| NATS | https://docs.nats.io/ · https://github.com/nats-io/nats-server |
| RabbitMQ | https://www.rabbitmq.com/docs · https://github.com/rabbitmq/rabbitmq-server |
| Apache Kafka | https://kafka.apache.org/documentation/ · https://github.com/apache/kafka |
| OpenTelemetry | https://opentelemetry.io/docs/ · https://github.com/open-telemetry |

## 4. AI and agent sources

| Technology | Primary source |
|---|---|
| LangGraph | https://docs.langchain.com/oss/python/langgraph/overview · https://github.com/langchain-ai/langgraph |
| CrewAI | https://docs.crewai.com/ · https://github.com/crewAIInc/crewAI |
| Microsoft Agent Framework | https://learn.microsoft.com/agent-framework/ · https://github.com/microsoft/agent-framework |
| OpenAI Agents SDK | https://openai.github.io/openai-agents-python/ · https://github.com/openai/openai-agents-python |
| Haystack | https://docs.haystack.deepset.ai/ · https://github.com/deepset-ai/haystack |
| LlamaIndex | https://docs.llamaindex.ai/ · https://github.com/run-llama/llama_index |
| Dify | https://docs.dify.ai/ · https://github.com/langgenius/dify |
| Langflow | https://docs.langflow.org/ · https://github.com/langflow-ai/langflow |
| MCP | https://modelcontextprotocol.io/specification · https://github.com/modelcontextprotocol |

## 5. Hardware, robotics and industrial sources

| Technology / specification | Primary source |
|---|---|
| ROS 2 | https://docs.ros.org/ · https://github.com/ros2/ros2 |
| Eclipse Zenoh | https://zenoh.io/docs/ · https://github.com/eclipse-zenoh/zenoh |
| Eclipse Mosquitto | https://mosquitto.org/documentation/ · https://github.com/eclipse-mosquitto/mosquitto |
| OpenPLC | https://openplcproject.com/ · https://github.com/thiagoralves/OpenPLC_v3 |
| OPC UA | https://opcfoundation.org/about/opc-technologies/opc-ua/ |
| Modbus | https://modbus.org/specs.php |
| EtherCAT | https://www.ethercat.org/ |
| Zephyr | https://docs.zephyrproject.org/ · https://github.com/zephyrproject-rtos/zephyr |
| FreeRTOS | https://www.freertos.org/Documentation/ · https://github.com/FreeRTOS/FreeRTOS-Kernel |

## 6. Architecture, standards and governance sources

- BPMN: https://www.omg.org/spec/BPMN/
- OpenAPI: https://spec.openapis.org/oas/latest.html
- AsyncAPI: https://www.asyncapi.com/docs/reference/specification/latest
- CloudEvents: https://cloudevents.io/
- OpenTelemetry: https://opentelemetry.io/docs/specs/
- NIST SP 800-82 (OT security): https://csrc.nist.gov/pubs/sp/800/82/r3/final
- IEC 62443: https://www.iec.ch/cyber-security
- ISA-95: https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard
- INCOSE: https://www.incose.org/
- C4 model: https://c4model.com/

## 7. EKTA internal source anchors

- `docs/PLUGIN_ORCHESTRATION/README.md`
- `docs/AGENT_ECOSYSTEM/README.md`
- `docs/AGENT_ECOSYSTEM/SECURITY_MODEL.md`
- `docs/HARDWARE_ENGINEERING/ARCHITECTURE.md`
- `docs/ORCHESTRATION/INTEGRATION_MATRIX.md`
- `orchestration/plugins.yml`
- `orchestration/agents.yml`
- `schemas/plugin-workflow.schema.json`
- `runtime/ekta_runtime/plugin_orchestrator.py`

## 8. Research status

This is an initial source seed, not a completed source audit. Exact versions, release dates, license texts, security advisories, maintenance health, platform support, performance and commercial restrictions remain to be verified candidate-by-candidate. The tool matrix must not be treated as a certified ranking.
