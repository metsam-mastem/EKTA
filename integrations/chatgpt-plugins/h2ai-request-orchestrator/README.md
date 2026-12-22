# H2AI Request Orchestrator Plugin

Private, skills-only ChatGPT Plugin package for routing requests to verified outcomes.

Included skills:
- h2ai-request-orchestrator: intent routing, context recovery, scope control, planning, tool selection, authority, execution, verification and delivery.
- host-workspace-operator: safe use of host-native workspace tools.
- sandbox-python-executor: evidence-producing deterministic validation and file processing.

This package intentionally has no MCP server, remote execution endpoint, custom app UI or independent filesystem API. It uses capabilities exposed by the current host and reuses EKTA's existing orchestration systems.

The canonical full Skill is stored at .agents/skills/h2ai-request-orchestrator/SKILL.md. The packaged Skill is a host-oriented compact profile; keep behavior and policy synchronized when either changes.

The private ChatGPT Plugin was created in the user's account as version 0.1.0. It is not publicly listed and does not grant additional host permissions.
