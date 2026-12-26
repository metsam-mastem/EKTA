# EKTA Orchestrator — private plugin handoff

**Version:** 0.1.0  
**Plugin ID:** `plugins_6b2b80545ad481918f55433eeb505e7a`  
**Release ID:** `splugrel_6b2b8055aadc81919c44b34d1d1f1325`  
**Scope:** USER / PRIVATE  
**Creation result:** SUCCESS  
**Runtime skill exposure:** NOT YET VERIFIED

## What was created
A private, skills-only ChatGPT plugin named **EKTA Orchestrator**. It provides workflow instructions for discovery, approvals, parallel execution, evidence capture, repository safety, and Android adaptive runtime planning.

It has no remote MCP server, provider API key, or third-party account dependency. It is not a local Android application and cannot independently scan hardware or run repository actions.

## Install and use
1. Open the private plugin URL: https://chatgpt.com/plugins/plugins_6b2b80545ad481918f55433eeb505e7a
2. Review and add/enable the plugin in ChatGPT.
3. Refresh the plugin list if needed.
4. Prompt: “Orchestrate this EKTA task with capability discovery, approvals, and evidence.”
5. Ask for a capability audit and verify that the skill is actually exposed in the current runtime.

## Source and reproducibility
Canonical source lives in `plugins/ekta-orchestrator/`. Rebuild from that directory with `./package.sh`. The generated ZIP and checksum are written under `dist/`.

The initial package archive created during authoring had SHA-256:
`ee202771ef5c8a8dfb668065a8e1a54103d4c90d110ec7a7c8c3df729ddd67e8`

## Governance
- Private by default; no public publishing.
- Never add credentials or personal/device identifiers to the repository.
- Use the existing plugin ID for future updates; do not create duplicates.
- Record new release IDs after updates.
- Treat plugin creation, activation, skill visibility, and successful invocation as separate verification states.
- ChatGPT plugin connection does not imply Android installation or offline availability.

## Related architecture
This plugin is subordinate to the existing `docs/PLUGIN_ORCHESTRATION/` and `docs/UNIVERSAL_WORKBENCH/` architecture. It does not replace the canonical registry, policy gate, workflow planner, or evidence model.
