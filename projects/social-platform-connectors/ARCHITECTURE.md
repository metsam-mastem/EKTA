# ESPC Architecture

Document ID: EKTA-ESPC-ARCH-0001 | Version: 0.1.0

## Design goals
- Keep Telegram and Instagram provider semantics independent.
- Reuse generic transport, configuration, approval and error primitives only.
- Support local Python, Android/Termux, Linux and future remote deployment.
- Keep secrets outside Git and source code.
- Require explicit approval for every mutating request.
- Keep provider calls deterministic and testable.

## Topology
Client / future CLI or MCP adapter → Connector Facade → TGC or IGC → Shared HTTPS Transport → Official Provider API.

The current release exposes Python classes only. REST, MCP, webhook delivery, polling daemon, background jobs and UI adapters are future integration surfaces.

## Runtime modes
Local: Python process on workstation or server. Android: Termux-compatible Python runtime using private app storage. Remote: separately secured server deployment; TLS ingress, process supervision, webhooks and network policy require a later deployment design.

Hybrid means the same connector contract can run locally or remotely; it does not imply automatic synchronization or an always-on service.

## Request lifecycle
Load and validate provider configuration; validate provider-owned path and method; require explicit approval for mutations; construct fixed-host HTTPS request with finite timeout; decode JSON and normalize failures without echoing credentials; return provider data. Persistence and audit storage are application responsibilities.

## Extension points
OAuth and token refresh; Telegram webhook and single-owner polling; Instagram publishing, comments, insights and messaging where permitted; encrypted secret store; durable approval and audit; MCP/REST adapters; rate-limit coordination and idempotency. Each extension requires provider-specific capability review and acceptance tests.
