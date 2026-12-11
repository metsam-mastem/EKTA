# ADR-VIA-0001 — Vision Intelligence Integration Boundaries

- **Status:** PROPOSED
- **Date:** 2026-12-11
- **Scope:** VIA subsystem inside EKTA

## Context

EKTA already contains a typed knowledge model, Agent Ecosystem contracts, Plugin Orchestration, VES visual workbench, ICI media intake and an open UEIL architecture proposal. A standalone vision platform or duplicate intake/agent/compute plane would fragment ownership and duplicate contracts.

## Decision proposal

1. Establish VIA under `projects/vision-intelligence-agent/` as an EKTA subsystem, not a separate repository.
2. Reuse EKTA taxonomy, stable IDs, provenance, typed graph, schemas and quality gates.
3. Reuse ICI for supported authorized social-media intake and media handoff; VIA owns visual analysis and dataset lifecycle.
4. Reuse VES for visual workbench presentation; VIA owns inference, evidence and dataset workflows.
5. Reuse Agent Ecosystem and Plugin Orchestration contracts; do not claim autonomous runtime execution while that subsystem is NOT ENABLED.
6. Treat UEIL PR #96 and EEF PR #93 as unmerged proposals. VIA remains operable without either proposal.
7. Keep original media and private dataset contents outside public Git.
8. Require explicit approval for cloud transfer, external retention, training use and publication.
9. Require human review before labels, findings or learned weights become accepted/released assets.

## Consequences

- VIA can evolve independently at the subsystem implementation level while retaining EKTA as canonical knowledge authority.
- Initial work can proceed with local intake and a replaceable model adapter without waiting for proposed cross-subsystem architecture.
- More integration work is required when the Agent Ecosystem runtime and UEIL/EEF decisions mature.
- This ADR does not authorize public media collection, cloud spending, deployment or autonomous execution.

## Alternatives considered

- Separate repository: rejected because the requested scope is explicitly part of EKTA and existing integration authorities are sufficient.
- Expand ICI into a universal vision platform: rejected because ICI is a source-specific intake subsystem and would become overloaded.
- Extend VES into the inference engine: rejected because VES is a presentation/modeling workbench, not a model execution pipeline.
