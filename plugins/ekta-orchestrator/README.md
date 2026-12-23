# EKTA Orchestrator — private ChatGPT plugin

**Version:** 0.1.0  
**Status:** PRIVATE PLUGIN CREATED; RUNTIME SKILL EXPOSURE PENDING VERIFICATION  
**Canonical source:** this directory  
**ChatGPT plugin:** https://chatgpt.com/plugins/plugins_6b2b80545ad481918f55433eeb505e7a

## Purpose
A skills-only ChatGPT plugin for governed EKTA orchestration: capability discovery, workflow planning, approvals, parallel workstreams, repository discipline, Android-local adaptation, and evidence-based reporting.

## Package contents
- `plugin.json`: Agent Plugins 1.0 manifest.
- `skills/ekta-orchestration/SKILL.md`: operating rules and workflow.
- `package.sh`: creates a portable ZIP package.
- `SHA256SUMS`: checksum of the initial 0.1.0 package created during authoring.

## Important boundaries
- This is a private, account-scoped ChatGPT plugin; it is not a public directory listing.
- It contains instructions only. No MCP endpoint, external account, API key, or hosted backend is included.
- It does not install an Android APK, inspect a physical device, download models, or grant access to GitHub. Those actions require separately available tools, user approval where applicable, and verification.
- Plugin creation succeeded. Skill visibility and invocation in the active ChatGPT runtime must be checked after opening/adding the plugin.

## Install and activate
1. Open the private plugin link above while signed into the ChatGPT account that created it.
2. Review the plugin details and add/enable it in the available ChatGPT surface.
3. Refresh the plugin/skill list if it does not appear immediately.
4. Start a conversation with: **“Orchestrate this EKTA task with capability discovery, approvals, and evidence.”**
5. Ask it to audit the currently available tools. Confirm that the EKTA Orchestrator skill is exposed before relying on automatic invocation.

## Example prompts
- “Audit available tools for EKTA and classify them READY, CONNECTED_UNVERIFIED, AUTH_REQUIRED, or UNAVAILABLE.”
- “Plan three parallel workstreams, identify file conflicts, and wait for approval before external side effects.”
- “Prepare an additive GitHub PR with source provenance, tests, and a concise progress dashboard.”
- “Design an Android device profile that selects local models without collecting device identifiers.”

## Rebuild locally
From this directory, run:
```bash
./package.sh
```
The script writes `dist/ekta-orchestrator-0.1.0.zip`. Verify with:
```bash
sha256sum -c SHA256SUMS
```
The checksum file is for the initial package; regenerate it when the source/version changes.

## Updating
- Bump `version` in `plugin.json` using strict SemVer.
- Update the skill and this guide.
- Rebuild and inspect the ZIP.
- Use Plugin Creator's update workflow for the existing plugin ID; do not create duplicate plugins.
- Preserve the plugin ID and record the new release ID in the ecosystem register.
