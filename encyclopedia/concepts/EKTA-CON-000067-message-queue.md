---
id: EKTA-CON-000067
canonical_name: Message Queue and Message Broker
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [software-engineering, networking-telecommunications, data-engineering]
layers: [service-data, workflow-orchestration]
knowledge_types: [concept, architecture, component, interface]
aliases: [message queue, message broker, asynchronous messaging]
confidence: medium
sources:
  - id: OASIS-AMQP
    url: "https://www.oasis-open.org/standards/"
    title: "OASIS AMQP 1.0 Standard"
    source_type: internet_standard
    accessed: 2026-12-15
    relevance: "Standardized messaging types, transport, messaging and security model."
  - id: RABBITMQ-AMQP
    url: "https://www.rabbitmq.com/docs/amqp"
    title: "RabbitMQ AMQP documentation"
    source_type: vendor_documentation
    accessed: 2026-12-15
    relevance: "Protocol differences, flow control and broker behavior."
---
# Message Queue and Message Broker

## Definition
A message queue is a communication structure that stores messages until consumers process or expire them. A message broker is middleware that routes, stores and delivers messages between producers and consumers.

## Scope and disambiguation
A queue is not the same as a broker, event log, pub/sub topic or database table. Delivery semantics, ordering, durability and routing depend on protocol and broker configuration. Acknowledgment does not necessarily mean a business transaction completed.

## Purpose
Decouple producers from consumers in time and deployment, absorb bursts, support asynchronous workflows and provide controlled message routing.

## Role
The broker accepts messages, applies routing and delivery rules, tracks acknowledgments and exposes operational state. Consumers process messages and report success or failure.

## Architecture and components
Common elements include producers, exchanges or routers, queues or streams, consumers, bindings, acknowledgments, retry/dead-letter policies, persistence, replication and monitoring.

## Mechanism
A producer publishes a message. The broker routes or stores it according to policy. A consumer receives it, processes it and acknowledges or rejects it. Retry and duplicate behavior must be explicitly designed.

## Lifecycle
Define message schema → publish → route/store → consume → acknowledge or retry → expire/archive → observe and evolve schema.

## Inputs and outputs
Inputs include payload, routing metadata, delivery mode and credentials. Outputs include delivery, acknowledgment, rejection, dead-lettering, metrics and operational events.

## Interfaces and dependencies
Protocols include AMQP variants and other broker-specific or standardized transports. Protocol versions are not interchangeable; client and broker support must be verified.

## Relationships
- CONNECTS_TO: producer and consumer services.
- USES: routing, queueing and acknowledgment semantics.
- RELATED_TO: event streaming, publish/subscribe and workflow orchestration.
- DEPENDS_ON: broker storage, network and operational availability.

## Patterns and techniques
Idempotent consumers, outbox, inbox/deduplication, dead-letter queues, bounded retries, back-pressure, schema versioning and poison-message quarantine are common techniques.

## Implementations
RabbitMQ, Apache Kafka, NATS and cloud brokers provide different queue, stream and delivery models. They must not be treated as equivalent solely because they transport messages.

## Standards
OASIS AMQP 1.0 is a standardized messaging protocol. RabbitMQ documents both AMQP 1.0 and AMQP 0-9-1; these protocols differ at the wire and semantic levels.

## Trade-offs and limitations
Asynchronous messaging adds eventual consistency, duplicate handling, ordering complexity and operational burden. Durability and exactly-once claims require careful interpretation and end-to-end design.

## Verification
Test persistence, delivery/acknowledgment, duplicate handling, ordering, retries, dead-letter behavior, back-pressure, broker restart, network partition and consumer idempotency.

## Sources and evidence
OASIS provides the standard; RabbitMQ documents a concrete implementation. This record does not claim that a specific broker provides exactly-once business effects.
