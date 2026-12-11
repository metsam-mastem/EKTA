# UAPGE Application Builder — Human and AI Input Contract

**Document ID:** EKTA-UAPGE-INPUT-0001  
**Version:** 0.2.0  
**Status:** IMPLEMENTATION BASELINE; runtime scope limited to deterministic Web/PWA scaffolding

## Product boundary

UAPGE is EKTA's cross-platform application intake, generation, packaging and route-planning subsystem. JARYAN Android Forge remains the Android build authority. UAPGE does not promise arbitrary source-to-target translation.

## Supported request channels

Human users and AI agents submit the same canonical JSON Application Brief. Natural-language prompts are an intake format, not a trusted execution format. An AI agent must translate a request into the schema, preserve unknowns as unresolved fields, and present a reviewable brief before any privileged operation.

## Human input procedure

1. State the product type and intended users.
2. Describe the problem and primary user journey.
3. List required features and explicitly separate later enhancements.
4. Select target platforms and expected deliverables.
5. Specify interface language, RTL/LTR direction, accessibility and responsive requirements.
6. Describe data ownership and offline/local-first requirements.
7. Identify external APIs, accounts, integrations and licensing constraints.
8. Define acceptance criteria and examples of successful use.
9. Review the normalized brief and approve generation separately from build, install, signing or publishing.

## AI-agent input procedure

1. Read this contract, schema, adapter registry, security policy and project-local instructions.
2. Parse the user request into a schema-valid brief without inventing requirements.
3. Mark assumptions and missing values explicitly in the agent's accompanying report.
4. Produce a route plan from registered adapter capabilities; do not infer support from file extensions.
5. Separate safe inspection/scaffolding from process execution, network, dependency installation, signing, installation and publication.
6. Request explicit approval at each privileged boundary.
7. Emit artifact hashes, tool versions, logs, test results and evidence references.
8. Never report build or validation success unless the operation ran and evidence exists.

## Canonical brief

The machine-readable contract is `schemas/uapge-app-brief.schema.json`. Both human-facing forms and AI tool calls must normalize to that schema. Fields are stable, versioned and independent of UI.

## Current executable capability

`uapge validate --brief brief.json` validates a brief.  
`uapge generate --brief brief.json --output ./generated-app` generates a static Web/PWA starter.  
`uapge engines` reports the current capability boundary.

Web/PWA scaffold generation is not a production build. Android APK, Windows EXE, native installers, dependency resolution, tests, signing, installation and publishing remain adapter-gated and are not activated by this release.

## Security and non-destructive rules

- No arbitrary command or generated script execution.
- No network access or dependency installation.
- Existing output paths are rejected; no overwrite or recursive deletion.
- All generated text is escaped where inserted into HTML.
- Secrets and signing credentials are prohibited in briefs.
- Signing, installation and publication require separate explicit approvals.

## Acceptance criteria

- Schema rejects unknown fields and unsafe policy values.
- CLI validates valid and invalid briefs with deterministic exit codes.
- Web/PWA generation creates a minimal, inspectable project.
- Existing destinations remain unchanged.
- Untrusted text is escaped.
- Tests run in EKTA's existing pytest suite and CI before status is promoted to VALIDATED.
