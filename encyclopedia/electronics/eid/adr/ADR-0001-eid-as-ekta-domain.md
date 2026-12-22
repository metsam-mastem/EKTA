# ADR-0001 — EID as a governed electronics initiative inside EKTA

**Status:** PROPOSED · **Date:** 2026-12-02

## Context
EKTA already defines engineering territories, operational domains, layers, knowledge types, stable IDs, source evaluation, evidence classes, governance and Git-native workflows. A new electronics atlas must not duplicate parent systems or disturb unrelated workspaces.

## Decision
Place EID documentation and future canonical electronics identification records under encyclopedia/electronics/eid/. Reuse EKTA taxonomy and governance. Keep EID procedures, templates, cases and schemas within this initiative boundary. Propose parent taxonomy/schema changes separately.

## Consequences
Positive: clear ownership/discoverability; no parallel taxonomy; reusable evidence conventions; isolated review and evolution; graph integration through stable IDs.
Trade-offs: EID records must conform to EKTA schemas/CI; parent changes need separate review; automation must not bypass governance.

## Rejected alternatives
- separate repository: fragments knowledge and duplicates governance;
- new root-level electronics taxonomy: conflicts with existing master taxonomy;
- all procedures in generic docs: weak domain cohesion;
- standalone OCR app as entire project: omits provenance, datasheet applicability, physical verification and safety.

## Review trigger
Revisit if EID becomes a separately deployed product or needs binary evidence storage beyond the current Git-native knowledge model.