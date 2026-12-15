---
id: EKTA-CON-000058
canonical_name: REST Architectural Style and RESTful API
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [software-engineering, networking-telecommunications, systems-engineering]
layers: [service-data, application-agent]
knowledge_types: [concept, architecture, interface, standard]
aliases: [REST, RESTful API, Representational State Transfer]
confidence: medium
sources:
  - id: FIELDING-REST-2000
    url: "https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm"
    title: "Fielding Dissertation, Chapter 5: Representational State Transfer"
    source_type: doctoral_dissertation
    accessed: 2026-12-15
    relevance: "Primary definition of REST as an architectural style and its constraints."
  - id: RFC-9110
    url: "https://www.rfc-editor.org/rfc/rfc9110.html"
    title: "RFC 9110: HTTP Semantics"
    source_type: internet_standard
    accessed: 2026-12-15
    relevance: "HTTP methods, status semantics, fields and protocol behavior."
---
# REST Architectural Style and RESTful API

## Definition
Representational State Transfer (REST) is an architectural style for distributed hypermedia systems, defined by a coordinated set of constraints on components, connectors and data. A RESTful API applies those constraints to an interface exposed to clients.

## Scope and disambiguation
REST is not synonymous with HTTP, JSON, CRUD or any URL-based API. An API using HTTP and JSON may violate REST constraints. HTTP is a protocol with standardized semantics; REST is an architectural style.

## Purpose
Support scalable interaction, a uniform interface, independent evolution of clients and servers, and intermediaries that can improve performance, security and manageability.

## Role
A REST interface exposes resources and representations through a uniform interaction model. Clients act on representations and links while servers remain authoritative for resource state.

## Architecture and components
Relevant constraints include client-server separation, stateless interaction, cacheability, a uniform interface and layered system. Code-on-demand is optional. Resource identification, representations, self-descriptive messages and hypermedia controls are central to the original model.

## Mechanism
A client identifies a resource and sends a request using protocol semantics. The server evaluates the request and returns a representation, status and relevant metadata. Caches and intermediaries may participate under the protocol's defined rules.

## Lifecycle
Define resource model → define representations and methods → specify status/error semantics → implement authorization and caching policy → version/evolve contracts → observe compatibility.

## Inputs and outputs
Inputs include resource identifiers, method, headers, body and authentication context. Outputs include status, headers, representations, links and cache directives.

## Interfaces and dependencies
REST APIs commonly use HTTP, URI and media types. HTTP semantics must be followed independently of the application's resource model.

## Relationships
- USES: HTTP semantics and URI identification.
- IMPLEMENTS: application resource interface.
- RELATED_TO: RPC, GraphQL and event APIs, which have different interaction models.
- REQUIRES: explicit authorization, validation and error semantics for secure deployments.

## Patterns and techniques
Resource-oriented modeling, idempotent methods where defined, conditional requests, pagination, content negotiation, problem details and hypermedia controls may be appropriate.

## Implementations
Many web APIs are described as RESTful; conformance must be evaluated against the actual constraints, not the marketing label.

## Standards
RFC 9110 standardizes HTTP semantics. It does not define a REST API's complete resource model or prove that a particular API is RESTful.

## Trade-offs and limitations
Uniform interfaces and statelessness can improve evolvability and caching but may require extra requests or explicit client state. REST does not solve authorization, data consistency or business workflow design automatically.

## Verification
Test method semantics, status codes, cache behavior, statelessness, resource identifiers, content negotiation, link behavior, authorization, compatibility and error responses. Document any intentionally relaxed REST constraint.

## Sources and evidence
Fielding's dissertation is the primary architectural source; RFC 9110 defines HTTP semantics. This record deliberately separates REST from the HTTP protocol.
