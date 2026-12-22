# H2AI Request Orchestrator Plugin

Private, skills-only ChatGPT Plugin package for routing requests to verified outcomes.

## Included skills

- h2ai-request-orchestrator: intent routing, context recovery, scope control, planning, tool selection, authority, execution, verification and delivery.
- host-workspace-operator: safe use of host-native workspace tools.
- sandbox-python-executor: evidence-producing deterministic validation and file processing.

## Runtime model

This package does not include an MCP server, remote execution endpoint, custom app UI or independent filesystem API. It uses capabilities exposed by the current ChatGPT/Codex host. This is intentional: H2AI composes existing tools and EKTA subsystems rather than duplicating their execution control planes.

## Source of truth

The canonical H2AI Skill is stored at:
.agents/skills/h2ai-request-orchestrator/SKILL.md

The copy under this package must remain byte-identical to the canonical Skill. Helper skills are included as packaged workflow guidance.

## Installation and use

Save the package as a private plugin in the user's account. After creation, verify that the plugin is available and that the Skill is discoverable in a fresh conversation. The package is not publicly listed and does not grant additional host permissions.

## Safety

Read-only discovery is the default. File writes, external actions, merge, publish, deploy, payment, deletion and device operations require the appropriate authorization. A plugin manifest does not grant permissions.
