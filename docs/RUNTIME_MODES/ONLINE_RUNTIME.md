# EKTA Online Runtime Specification

## 1. Definition

Online mode enables explicitly configured external sources and services. Network availability is not blanket permission to transmit user data, execute remote code or publish artifacts.

## 2. Online capability domains

| Domain | Example integration | Required controls |
|---|---|---|
| Source research | Official docs, scholarly indexes, public repositories | Source ranking, retrieval date, license and provenance |
| Git hosting | GitHub API and Git operations | Repository scope, branch policy, token least privilege |
| Cloud inference | OpenAI-compatible or vendor API | Provider allowlist, data classification, cost limit |
| External engineering APIs | CAD/EDA/scientific services | Adapter-specific contract and license review |
| Remote compute | Worker on workstation/VPS | Job signature, bounded resources, isolation and evidence |
| Private device access | VPN/private overlay network | Identity, ACL, TLS and application authorization |
| Object storage | S3-compatible or equivalent | Encryption, retention, access policy and checksums |

## 3. Web research workflow

Recommended flow:
1. Define research question and source requirements.
2. Discover sources from approved search providers.
3. Retrieve content through allowed connectors.
4. Record canonical URL, title, publisher, publication/update date and retrieval time.
5. Extract claims with exact source spans.
6. classify source quality and license constraints.
7. Store source metadata and derived notes separately.
8. Review before promotion into canonical knowledge.

Do not bulk-copy third-party sites or books into EKTA without checking copyright, terms and license. Prefer metadata, links, short attributed extracts and original synthesis where full redistribution is not authorized.

## 4. Cloud AI provider contract

A cloud model adapter must declare:
- endpoint and API compatibility;
- model/provider identifier and revision when available;
- authentication reference, never raw secret;
- data categories permitted for transmission;
- retention/training policy known to the operator;
- request/response size and cost ceilings;
- timeout, retry, cancellation and rate-limit behavior;
- logging/redaction behavior;
- output provenance and model metadata.

If data classification disallows external processing, cloud provider selection must be denied.

## 5. Remote worker contract

A worker must register:
- worker ID, owner and software version;
- OS/architecture and installed adapter inventory;
- available CPU/RAM/GPU/disk quotas;
- supported capabilities and denied capabilities;
- network and filesystem scope;
- heartbeat and lease behavior;
- execution isolation and image/toolchain digest;
- evidence outputs and retention.

Job payloads should be immutable references to versioned inputs, not arbitrary paths. Outputs must be returned as artifacts with hashes and environment metadata.

## 6. Network exposure

Current EKTA setup documentation describes a loopback-only Runtime and explicitly warns that authentication and multi-user hardening are absent. Do not expose it directly on a LAN or public internet.

A private overlay such as Tailscale may provide transport connectivity, but it does not automatically add application-level authorization. Before remote use, implement and validate identity, authorization, TLS termination, CSRF protections where applicable, rate limits, request-size limits, audit records and secret management.

## 7. Cost and quota controls

Every online task should support:
- maximum spend or token budget;
- maximum runtime and response size;
- provider priority and allowed fallback;
- cache policy and freshness;
- retry ceiling;
- user-visible estimate where available;
- usage ledger and failure attribution.

Cloud AI must be optional. Local-only workflows must not require a cloud API key.

## 8. Online acceptance

Validate external connectivity, credential scope, rate-limit behavior, redaction, quota enforcement, provider outage behavior and audit evidence. A successful API response alone does not establish security or correctness.
