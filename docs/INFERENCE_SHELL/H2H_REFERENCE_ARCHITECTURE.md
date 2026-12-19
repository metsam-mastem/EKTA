# H2H Reference Architecture

**Document ID:** EKTA-REF-H2H-0001  
**Status:** PROPOSED / reference pattern derived from user-supplied Hth.pdf

## Objective
Provide a reusable human-to-harness interaction model that converts natural-language intent into governed, testable and reusable execution workflows.

## Logical components
- Workspace UI: project context, job status, artifacts and approvals.
- Orchestrator: intent classification, task decomposition and routing.
- Agents: specialized reasoning only where necessary.
- Flows: deterministic multi-step operations.
- Skills: reusable domain procedures and review criteria.
- Apps/tools: bounded operations with structured input/output.
- Knowledge: source-grounded project context.
- MCP/API/SDK/CLI: integration and operator interfaces.
- Workers/sandboxes: isolated execution.
- Evaluation: behavior, workflow and output regression checks.

## Work allocation
Use an Agent for reasoning and tool selection; a Flow for predictable orchestration; a Skill for reusable instructions; an App/tool for one bounded operation; a Worker for execution infrastructure. Do not introduce multiple agents where a deterministic flow is sufficient.

## Human approval
Require explicit approval before external publication, paid operations above a configured threshold, destructive changes, secret access or release promotion.

## Evaluation gate
Draft → Critique → Revision → Evaluation → Human Approval. Record test cases, failure paths, retries, cost, latency and provenance.

## Applicability
This is an architectural pattern, not a claim that H2H or its proposed components have been deployed. The canonical EKTA implementation remains in the owning project/subsystem directories.
