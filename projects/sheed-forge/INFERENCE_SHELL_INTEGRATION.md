# Optional inference shell Integration

**Document ID:** EKTA-SF-INT-0001  
**Status:** PROPOSED / external platform review  
**Source:** user-supplied Hth.pdf plus official inference shell documentation.

## Decision
Treat inference shell as an optional AI orchestration/provider adapter, not as the SHEED-FORGE execution core and not as a mandatory dependency. SHEED-FORGE must remain operable through local CLI and deterministic GitHub/local runners when the provider is unavailable.

## Mapping of platform primitives
| inference shell primitive | SHEED-FORGE use |
|---|---|
| App | A bounded operation such as manifest lint, image preprocessing, mesh inspection or preview rendering |
| Flow | Deterministic sequence: intake → validate → build → QA → package |
| Agent | Interpret ambiguous requests, ask for missing dimensions, choose candidate workflows and explain QA |
| Skill | Reusable CAD, mesh repair, image-to-relief and engineering review procedures |
| Knowledge | Retrieval of EKTA concepts, constraints, engine docs and prior evidence |
| MCP | Tool boundary to GitHub, artifact registry, local runner gateway or CAD service |
| Belt CLI | Developer/operator control surface where supported |
| Python/TypeScript/Swift SDK and REST | Programmatic integration from clients and services |
| Worker / Sandbox | Isolated execution target where supported and cost/resource justified |
| Human-in-the-loop | Approval before release, paid inference, external sharing or destructive operations |

## H2H interpretation
The H2H proposal in Hth.pdf is a reusable orchestration/workspace pattern: a user-facing workspace, an orchestrator, specialized agents, skills, flows, tools, API/SDK, CLI and MCP. For SHEED-FORGE, use only the subset justified by workflow complexity:
- One intake/orchestrator agent for ambiguous natural-language requests.
- Deterministic Flow for build and QA sequence.
- Skills for CAD modeling, mesh QA and source research.
- A reviewer role or agent only where independent review adds measurable value.
- Human approval at publication and high-cost/external execution gates.

Do not create a large multi-agent topology for a simple deterministic build.

## Provider abstraction
Define a provider-neutral interface for agent invocation, app execution and event streaming. Keep provider credentials in the provider's secret store or local environment. The job manifest must never contain API keys. Store provider name, model/app identifier, version, cost metadata and output provenance in the job report.

## Offline fallback
When inference shell or network access is unavailable:
1. Use a user-supplied manifest or local form.
2. Run schema validation locally.
3. Route to installed local engine adapters.
4. Generate QA report and artifacts locally.
5. Queue optional synchronization for a later connected session.

## Risks and controls
- Vendor/API changes: versioned adapter, contract tests and official-doc source review.
- Variable App pricing/quotas: preflight cost estimate and approval threshold.
- Untrusted model output: schema validation and deterministic execution gates.
- Credential leakage: short-lived, least-privilege credentials and secret redaction.
- Provider outage: local deterministic fallback.

The provider's own documentation remains authoritative for current product behavior, API shape, CLI commands and pricing.
