# Plugin Ecosystem Integration and Governance

## 1. Canonical integration

This package is subordinate to [EKTA Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md) and [Universal Workbench Integration Architecture](../UNIVERSAL_WORKBENCH/README.md). It adds discovery records and Android device-adaptation requirements; it does not introduce a second plugin registry, permission system, workflow planner, or job ledger.

## 2. Registry mapping

Map each ChatGPT plugin to the existing plugin manifest contract:
- stable provider/plugin identifier;
- plugin kind (skill-only, app connector, app template, hybrid);
- listing provenance and retrieval timestamp;
- install state, connection state and authentication state as separate fields;
- capability declarations and required permissions;
- supported ChatGPT surfaces (web/mobile/desktop/Codex) when known;
- data destinations and external network dependencies;
- license/terms and privacy policy references when available;
- EKTA domain/workspace mappings;
- compatibility, evidence and review status.

Never store secrets, OAuth tokens, API keys, refresh tokens or private account data in Git.

## 3. Permission model

Default to ask-before-writes / least privilege. Use read-only actions where sufficient. Sensitive actions (publishing, deletion, external writes, financial operations, hardware control, credential changes) require an explicit bounded approval. No plugin receives blanket access because it is in an approved category.

## 4. Orchestration flow

1. Discover candidates from the current Plugin Directory.
2. Deduplicate by stable plugin ID.
3. Classify skill-only vs app-backed vs hybrid.
4. Check whether provider login, API key, billing, workspace or administrator approval is required.
5. Exclude candidates that violate user constraints from the approval batch.
6. Suggest a small batch through ChatGPT's in-product plugin suggestion flow.
7. Wait for the user to accept each suggestion.
8. Confirm the installed/connected state from current tool availability.
9. Run a bounded, non-destructive capability smoke test.
10. Register exact capabilities and permissions in EKTA.
11. Recheck availability and compatibility periodically.

## 5. Parallelism

Parallelize independent discovery, metadata review and read-only checks. Serialize plugin suggestions if the host limits them to one suggestion batch per turn. Serialize writes to canonical EKTA registries and commits. Never parallelize conflicting writes to the same external service or repository path.

## 6. Android relationship

ChatGPT plugins are capabilities of the ChatGPT product, not Android APKs. They do not automatically become local Android apps or offline tools. EKTA Mobile must use native/local adapters for hardware detection, local files and local inference. ChatGPT plugins may act as optional orchestration/research capabilities while online.

## 7. Evidence and maturity

A directory result proves discoverability at a point in time only. It does not prove installation, connection, account-free operation, free pricing, privacy guarantees, or successful capability execution. Record those as separate claims with evidence and test timestamps.

## 8. Change safety

This package is additive. Do not delete, rename, move or overwrite existing EKTA files. Do not replace existing Plugin Orchestration, UWIA, WBR, Runtime Modes, Android Forge or UCM contracts.


## 9. EKTA Plugin Orchestrator — private ChatGPT plugin

A private personal plugin was created and its release updated on 2026-12-23.

- Display name: **EKTA Plugin Orchestrator**
- Package name: `ekta-plugin-orchestration`
- Plugin ID: `plugins_6b2b7f7ba1a48191b538b20c954e5665`
- Version: `1.0.1`
- Discoverability: `PRIVATE`
- Scope: `USER`
- Current release: `splugrel_6b2b7fc7efe881918b73bb68d27426a1`
- Plugin URL: https://chatgpt.com/plugins/plugins_6b2b7f7ba1a48191b538b20c954e5665
- Components: orchestration skill and EKTA architecture reference.

The package is skill-only. It has no bundled MCP server, provider app, local Android bridge, or executable device-control code. Creation/update and file-list verification succeeded. This does not establish that the skill is automatically selected in every conversation or that hardware discovery/model installation is implemented.

The plugin is private to the creator account. It is not a public directory submission and has not been shared with a workspace.
