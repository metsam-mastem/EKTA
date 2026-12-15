---
id: EKTA-CON-000068
canonical_name: Load Balancer
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [networking-telecommunications, software-engineering, devops-sre]
layers: [service-data, platform-runtime]
knowledge_types: [concept, component, technique]
aliases: [load balancing, traffic distributor, reverse proxy load balancer]
confidence: medium
sources:
  - id: NGINX-LB
    url: "https://nginx.org/en/docs/http/load_balancing.html"
    title: "NGINX: Using nginx as HTTP load balancer"
    source_type: vendor_documentation
    accessed: 2026-12-15
    relevance: "HTTP balancing methods, upstream pools and health-aware routing."
  - id: HAPROXY-ALGORITHMS
    url: "https://www.haproxy.com/glossary/what-are-load-balancing-algorithms"
    title: "HAProxy: Load-balancing algorithms"
    source_type: technical_reference
    accessed: 2026-12-15
    relevance: "Common distribution algorithms and their trade-offs."
---
# Load Balancer

## Definition
A load balancer distributes network connections or application requests across multiple backend targets according to routing, health and balancing policies.

## Scope and disambiguation
Layer 4 balancing operates on transport-level connections; Layer 7 balancing can use application protocol information such as HTTP paths or headers. A reverse proxy may also provide load balancing, but not every proxy is configured to balance traffic. Load balancing does not itself guarantee application availability or security.

## Purpose
Improve resource utilization, throughput, latency distribution and fault tolerance by directing traffic to suitable healthy backends.

## Role
The load balancer selects a backend, forwards traffic, monitors target health and may terminate or pass through transport security depending on deployment.

## Architecture and components
Typical components include listener, frontend, backend pool, health checks, routing rules, balancing algorithm, TLS configuration, connection tracking, metrics and failover policy.

## Mechanism
A client connects to a virtual endpoint. The load balancer evaluates the connection or request and selects an eligible backend using configured policy. Failed or unhealthy targets may be removed from rotation until recovery.

## Lifecycle
Register backends → configure routing and health checks → accept traffic → select targets → monitor → drain or replace unhealthy targets → update capacity and policy.

## Inputs and outputs
Inputs include connections, requests, backend health, weights, resource metrics and routing configuration. Outputs include forwarded traffic, responses, health state, metrics and errors.

## Interfaces and dependencies
Depends on network topology, DNS or service discovery, TLS certificates, backend protocols and health endpoints. Application session state may require affinity or externalized session storage.

## Relationships
- DISTRIBUTES: client traffic to backend targets.
- USES: health checks and balancing algorithms.
- RELATED_TO: reverse proxy, API gateway, ingress and service mesh.
- DEPENDS_ON: network reachability and backend health signals.

## Patterns and techniques
Round robin, weighted round robin, least connections, least time, hashing, active/passive health checks, slow start, connection draining and fail-open/fail-closed policies are context-dependent.

## Implementations
NGINX, HAProxy, Envoy, cloud load balancers and hardware appliances implement different feature sets and failure semantics.

## Standards
Relevant behavior depends on IP, TCP, UDP, TLS and application protocols. There is no single universal load-balancer configuration standard.

## Trade-offs and limitations
A load balancer can become a bottleneck or failure point if not made resilient. Health checks can misclassify overloaded but recoverable targets. Session affinity may reduce distribution flexibility.

## Verification
Test algorithm behavior, unhealthy target removal, failover, connection draining, TLS handling, sticky-session behavior, overload, asymmetric network failure and recovery.

## Sources and evidence
NGINX and HAProxy documentation illustrate common algorithms and deployment behavior. No production topology or availability guarantee is implied.
