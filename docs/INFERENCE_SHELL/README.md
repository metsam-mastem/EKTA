# inference shell — Platform Engineering Reference

**Document ID:** EKTA-REF-INF-SHELL-0001  
**Status:** RESEARCHED / INTEGRATION PROPOSALS  
**Primary source:** https://inference.sh/docs

## Purpose
Record an evidence-backed, vendor-specific reference for inference shell and its potential use as an optional runtime/orchestration provider in EKTA projects.

## Platform model
The official platform documentation describes Apps, Flows, Agents, Skills, Knowledge, MCP connectors, sandboxes/remotes, workers, API/SDK and execution observability.

- **App:** bounded callable capability.
- **Flow:** reusable multi-step workflow.
- **Agent:** reasoning and tool-selection runtime.
- **Skill:** reusable instructions and supporting files.
- **Knowledge:** contextual information exposed to workflows/agents.
- **MCP:** tool interoperability boundary.
- **Belt:** command-line interface.
- **SDK/REST:** programmatic interfaces.
- **Workers/Remotes/Sandboxes:** execution infrastructure.

## Design rules for EKTA integrations
1. Provider adapters are optional and replaceable.
2. Deterministic operations belong in Apps/Flows or ordinary code, not unconstrained agent reasoning.
3. Agents are used only for ambiguity, dynamic routing, delegation or interaction.
4. Skills carry reusable operating procedures.
5. Human approval is required for external publication, destructive actions and cost thresholds.
6. Credentials remain in secret stores or local protected configuration.
7. Provider-specific output must be normalized into EKTA contracts with provenance.

## Related EKTA systems
- [AI Systems Engineering Atlas](../APP_ATLAS/AI_SYSTEMS_REFERENCE/README.md)
- [Universal Workbench Integration Architecture](../UNIVERSAL_WORKBENCH/README.md)
- [Knowledge Intelligence](../KNOWLEDGE_INTELLIGENCE/README.md)
- [Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md)
- [SHEED-FORGE](../../projects/sheed-forge/README.md)

## H2H
H2H is treated here as a proposed human-to-harness workspace/orchestration pattern derived from the supplied Hth.pdf, not as an existing inference shell product feature or a deployed EKTA service. Its proposed components are a workspace, orchestrator, specialized agents, skills, flows, APIs/SDKs, CLI and MCP interfaces. Use the smallest viable composition for each workload.
