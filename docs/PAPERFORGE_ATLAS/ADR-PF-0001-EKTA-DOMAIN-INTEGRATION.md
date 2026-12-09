# ADR-PF-0001: Integrate PAPERFORGE as an EKTA Specialist Domain

**Status:** ACCEPTED — owner authorization recorded 2026-12-10  
**Date:** 2026-12-10  
**Decision scope:** PAPERFORGE domain placement and data ownership

## Context
Paper, pulp, print processes, color, inks, coatings, packaging, surface engineering and printed functional materials span existing EKTA engineering territories and domains. A separate repository or duplicate taxonomy would fragment identity, provenance, source records and knowledge graph integration.

## Decision
1. Establish PAPERFORGE as an additive specialist domain under `docs/PAPERFORGE_ATLAS/`.
2. Keep EKTA as the canonical repository and authority for records, schemas, source metadata, evidence and implementation.
3. Reuse the current Modular Monolith, four workspaces, classification axes, identifier governance, provenance and CI.
4. Register the operational domain `paper-print-color-engineering`; map it to existing territories only.
5. Keep tools and external vendor systems as referenced independent projects; integrate via adapters only after license, security and interface review.
6. Start with Git-native documentation and structured records. Introduce runtime services only after measurable scale or workflow requirements.
7. Do not claim industrial, safety, regulatory or commercial validation without explicit evidence.

## Alternatives
- Separate PAPERFORGE repository: rejected because it duplicates canonical knowledge and creates cross-repository identity/provenance overhead.
- Add a new top-level EKTA territory: rejected because the existing applied/interdisciplinary and materials/manufacturing territories are sufficient for navigation.
- Create a dedicated microservice immediately: rejected because no independent deployment, scaling or isolation requirement has been demonstrated.
- Place all content under generic media/graphics: rejected because materials, chemical processes, manufacturing, electronics and metrology exceed graphic design.

## Consequences
Positive: shared identity, taxonomy, source traceability, graph relationships, CI and cross-domain discovery.  
Trade-offs: domain boundaries and crosswalks require governance; content must avoid duplicating generic material science, color science or manufacturing concepts.

## Review and acceptance
The architecture decision is ACCEPTED under the owner's explicit authorization dated 2026-12-10. Implementation acceptance requires no existing canonical IDs or paths to be be changed, taxonomy validation to pass, documentation links to resolve, and exact-head CI to pass.
