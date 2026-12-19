# JARYAN Capability Integration Matrix

**Version:** 0.1.0  
**Status:** Initial registration; runtime adapter coverage not yet verified

| Capability family | Primary responsibility | EKTA integration point | Current state | Next verification |
|---|---|---|---|---|
| Plugin Autopilot | Discover and audit agentic repositories and plugins | Plugin registry + workflow compiler | Skill guidance registered | Validate actual host tools and manifest output |
| Plugin Creator | Author plugins, MCP apps and app extensions | Plugin manifest + app package | Skill guidance registered | Build a minimal local plugin package |
| Plugin Creator Plus | Coordinate authoring, tests and packaging | Package pipeline | Skill guidance registered | Run package validation and artifact inspection |
| GPTs to Plugin | Preserve intent and decompose capabilities | Skill and workflow compiler | Skill guidance registered | Compare generated skill behavior with source scenarios |
| Plugin Eval | Positive, negative, edge and regression evaluation | Evaluation profile and CI | Skill guidance registered | Run a real benchmark against a local artifact |
| Universal Plugin Installer | Inspect untrusted plugin candidates | Installer preflight | Skill guidance registered | Test path traversal, manifest spoofing and dependency pinning |
| Personal Control Plane | Route durable actions to the correct connected system | Workflow planner and external connectors | Skill guidance registered | Verify connected tools, authorization and persistence |
| JARYAN REA Lab | Evidence-led clean-room reconstruction | Evidence registry and architecture records | Skill guidance registered | Verify source provenance and clean-room boundary |
| JARYAN Reverse Engineering Lab | Authorized capability reconstruction | REA case records and test plans | Skill guidance registered | Validate legal scope and reproducibility |
| Engineering Atlas Research | Cross-domain engineering research | EKTA knowledge/evidence graph | Skill guidance registered | Attach claim-level sources and validation status |

## Execution state vocabulary

- `REGISTERED`: metadata and ownership are recorded.
- `AVAILABLE`: an executable adapter is installed and health-checked.
- `VALIDATED`: contract and scenario tests pass for a pinned version.
- `BLOCKED`: required capability, account entitlement, permission or evidence is missing.
- `DISABLED`: adapter is intentionally unavailable.
- `DEPRECATED`: adapter is retired; provenance remains.

Do not upgrade a row's state based on a skill file being present. Skill instructions are not executable integration evidence.

## Integration dependencies

1. Capability catalog must validate against the current manifest schema.
2. Workflow payloads must validate against the current workflow schema.
3. The planner must reject cycles, missing dependencies and unsupported capabilities.
4. Authorization must be checked at execution time, not inferred from a plan.
5. Each adapter must expose bounded I/O, timeout, cancellation and structured results.
6. CI must run positive, negative and edge-case scenarios.
7. Host-specific app UI must be tested separately from generic MCP transport.

## External platform limits

The architecture can improve our own adapters and workflow portability. It cannot override a platform's account tier, supported client, app registration requirements, Android sandbox, or permission model. Such constraints must be recorded as compatibility results, not hidden behind retries or alternate naming.
