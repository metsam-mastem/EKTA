# Hth.pdf — Source Analysis and Integration Decisions

**Source file:** Hth.pdf  
**Dropbox path:** /Hth.pdf  
**Server modified:** 2026-12-19T03:51:41Z  
**Extraction:** Dropbox text extraction; approximately 35.8k characters  
**Role:** User-provided secondary synthesis about inference shell and H2H.

## Extracted subject
The document describes inference shell as an AI workspace/runtime combining Apps, Agents, Flows, Skills, Knowledge, MCP connectors, sandboxes, workers, CLI, APIs and SDKs. It proposes H2H as a reusable human-to-harness workspace/orchestration pattern with an orchestrator, specialized agents, reusable skills, deterministic flows, API/SDK, CLI and MCP interfaces.

## Key architecture recommendations retained
- Use Apps/tools for bounded operations with structured input and output.
- Use Flows for predictable multi-step pipelines.
- Use Agents where reasoning, dynamic tool selection, adaptation or delegation is required.
- Use Skills for reusable procedures and domain knowledge.
- Use Workers/Sandboxes where execution isolation or infrastructure matters.
- Use human approval for sensitive, costly or externally visible actions.
- Keep provider documentation as source of truth because APIs, pricing and product behavior change.
- Prefer composable capabilities over a monolithic prompt or unnecessarily large multi-agent topology.
- Evaluate designs through Draft → Critique → Revision → Evaluation → Human Approval.

## SHEED-FORGE application
The deterministic CAD build and QA sequence belongs in code/Flow. An Agent may interpret a natural-language request, identify missing dimensions, suggest an engine and explain QA findings. Skills should hold CAD/mesh procedures. External image-to-3D Apps remain optional provider adapters. Local Runner remains the offline fallback.

## Verification against primary sources
The platform model, SDK/API access, Agent REST interface, Belt CLI and skill interoperability were cross-checked against the official references listed in docs/INFERENCE_SHELL/SOURCE_REGISTER.md. This document is not a vendor specification; mutable claims must be revalidated before implementation.

## Exclusions
The source does not establish that the user's account has an inference shell subscription, API entitlement, specific worker capacity, or that Belt supports the user's Android/Termux environment. Those require independent tests.
