# ADR-VIA-0001 — Vision Intelligence Integration Boundaries

- **Status:** PROPOSED
- **Date:** 2026-12-11
- **Scope:** VIA subsystem inside EKTA

## Context

EKTA already contains a typed knowledge model, Agent Ecosystem contracts, Plugin Orchestration, VES visual workbench, ICI media intake and integrated UEIL compute/deployment catalogs. A standalone vision platform or duplicate intake/agent/compute plane would fragment ownership and duplicate contracts.

## Decision proposal

1. Establish VIA under `projects/vision-intelligence-agent/` as an EKTA subsystem, not a separate repository.
2. Reuse EKTA taxonomy, stable IDs, provenance, typed graph, schemas and quality gates.
3. Reuse ICI for supported authorized social-media intake and media handoff; VIA owns visual analysis and dataset lifecycle.
4. Reuse VES for visual workbench presentation; VIA owns inference, evidence and dataset workflows.
5. Reuse UEIL capability and deployment catalogs for compute discovery; do not create a second compute/device registry or execution plane.
6. Reuse Agent Ecosystem and Plugin Orchestration contracts; do not claim autonomous runtime execution while that subsystem is NOT ENABLED.
7. Treat EEF PR #93 as an unmerged proposal. VIA remains operable without it.
8. Keep original media and private dataset contents outside public Git.
9. Require explicit approval for cloud transfer, external retention, training use and publication.
10. Require human review before labels, findings or learned weights become accepted/released assets.

## Consequences

- VIA can evolve independently at the subsystem implementation level while retaining EKTA as canonical knowledge authority.
- Initial work can proceed with local intake and a replaceable model adapter using UEIL's descriptive compute contracts.
- More integration work is required when the Agent Ecosystem runtime and EEF decision mature.
- This ADR does not authorize public media collection, cloud spending, deployment or autonomous execution.

## Alternatives considered

- Separate repository: rejected because the requested scope is explicitly part of EKTA and existing integration authorities are sufficient.
- Expand ICI into a universal vision platform: rejected because ICI is a source-specific intake subsystem and would become overloaded.
- Extend VES into the inference engine: rejected because VES is a presentation/modeling workbench, not a model execution pipeline.
