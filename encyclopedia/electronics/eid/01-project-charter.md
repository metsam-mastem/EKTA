# EID Project Charter

**ID:** EKTA-EID-DOC-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED · **Date:** 2026-12-02

## Vision
Create an evidence-led engineering atlas and repeatable work system for identifying, understanding, verifying, testing, repairing and reusing electronic components, modules, assemblies and equipment.

## Mission
Convert incomplete inputs—photographs, package markings, board context, measurements, manufacturer documents, circuit topology and controlled test results—into structured engineering knowledge with explicit provenance and uncertainty.

## Problem
Identification errors arise from abbreviated or shared top marks, manufacturer-specific coding, OCR ambiguity, reused package shapes, electrically significant suffixes, package/pinout variants, obsolete documentation, counterfeit or remarked samples, distributor data errors and misleading in-circuit measurements.

## Objectives
1. Establish repeatable intake and imaging.
2. Normalize observed markings without premature interpretation.
3. Generate and compare multiple candidate identities.
4. Verify exact MPN, suffix, package and datasheet revision.
5. Extract electrical, thermal, mechanical and timing data with source anchors.
6. Separate documentary, physical and electrical verification.
7. Preserve uncertainty, contradictions and rejected hypotheses.
8. Build reusable case files, family records and test procedures.
9. Support later automation without treating AI output as authoritative.
10. Integrate with EKTA taxonomy, graph, governance and evidence model.

## Non-goals for 0.1.0
- Guaranteed identification from one poor photograph.
- Automatic authenticity/counterfeit certification.
- Universal OCR accuracy claims.
- Unsafe live testing or direct mains connection of unknown parts.
- Equivalence claims based only on similar names.
- Redistribution of copyrighted datasheets or standards without permission.
- Building a full application before the workflow and data contract are reviewed.

## Users
Repair technicians, electronics engineers, hardware designers, reverse-engineering practitioners, educators, researchers and refurbishers.

## Success criteria
A case is successful when original evidence is preserved; observations are separated from interpretations; candidates are compared; exact MPN and package are supported by primary evidence or explicitly unresolved; datasheet claims have revision and page/table/figure references; pinout and tab connections are verified for the exact package; test conditions and limits are recorded; identity/authenticity/condition/suitability are independent statuses; and another reviewer can reproduce the reasoning.

## Governance
EID is a child initiative of EKTA. Parent governance remains authoritative. Changes to parent taxonomy, stable IDs, evidence policy, licensing or repository structure require normal EKTA review.

## Release meaning
0.1.0 is an initial documented baseline, not a claim that all procedures are field-validated or software-implemented.