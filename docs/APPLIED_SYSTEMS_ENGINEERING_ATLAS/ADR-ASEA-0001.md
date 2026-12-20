# ADR-ASEA-0001: Establish ASEA as a Federated Applied Systems Engineering Atlas

- **Status:** PROPOSED FOR REVIEW
- **Date:** 2026-12-19
- **Decision owner:** EKTA repository owner
- **Scope:** EKTA atlas registration and knowledge boundaries

## Context
The Applied Systems Engineering Atlas request spans general systems engineering, system architecture, lifecycle, cross-domain application patterns, evaluation and practical system composition. EKTA already contains canonical taxonomy, Atlas of Atlases, Unified Architecture, Engineering Fabric and multiple specialist atlases.

Creating a second general taxonomy or copying specialist technical content would cause competing ownership, duplicate records and inconsistent maintenance.

## Decision
Establish ASEA as an additive specialist atlas focused on applied system definition, composition, lifecycle and evidence-based evaluation. Register it through Atlas of Atlases and reuse EKTA's existing identifiers, taxonomies, predicates, source governance and specialist records.

ASEA owns system-case and composition-method records only. Specialist technical knowledge remains with its existing canonical atlas.

## Consequences
Positive: one practical entry point connects system engineering to real applications; existing specialist knowledge can be composed without duplication; lifecycle and evidence gates become explicit; a later workbench can consume structured records.

Costs and risks: crosswalk maintenance is required; application examples can become stale without source review; a composition engine requires separate implementation and validation; some standards and domain-specific requirements require licensed or qualified review.

## Alternatives considered
1. Expand EKTA Core only: rejected because the applied composition/lifecycle method benefits from a bounded specialist entry point.
2. Create a new independent repository: rejected because the scope is directly integrated with EKTA canonical governance and knowledge.
3. Duplicate HES/CESA/AI/system graph content: rejected because it creates parallel ownership.

## Review triggers
Revisit if ASEA begins owning a separate executable runtime, if canonical taxonomy changes, or if a more appropriate existing EKTA atlas assumes the same responsibility.
