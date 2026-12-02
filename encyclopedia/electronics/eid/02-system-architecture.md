# EID System Architecture

**ID:** EKTA-EID-DOC-0002 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Architecture objective
EID is a source-aware identification workflow, not a single image classifier. It separates evidence acquisition, interpretation, candidate generation, source verification, physical testing and publication.

## Logical subsystems
| ID | Subsystem | Responsibility | Output |
|---|---|---|---|
| EID-00 | Governance & QA | policies, reviews, revisions, quality gates | controlled decisions |
| EID-01 | Evidence Intake | photos, board context, measurements, provenance | evidence package |
| EID-02 | Visual Forensics | geometry, orientation, visible features, image quality | observation record |
| EID-03 | Marking Intelligence | transcription, segmentation, OCR alternatives, logo hypotheses | marking record |
| EID-04 | Package & Taxonomy | outline, dimensions, terminal arrangement, device taxonomy | package record |
| EID-05 | Datasheet Intelligence | source discovery, document extraction, revision/suffix analysis | datasheet record |
| EID-06 | Identity Resolution | candidate generation, contradiction checks, ranking and review | identity decision |
| EID-07 | Electrical Validation | controlled measurements and test evidence | test report |
| EID-08 | Repair & Application | circuit role, failure analysis, replacement suitability | application record |
| EID-09 | Knowledge Publishing | canonical records, graph edges, indexes | EKTA knowledge items |

## Layers
1. Acquisition: original photos, scans, measurements, board images, labels.
2. Normalization: orientation, crops, literal transcription, units and terminology.
3. Knowledge: manufacturers, MPNs, marking codes, packages, families, datasheets, standards and test methods.
4. Resolution: candidate generation, evidence matching, contradictions and decisions.
5. Validation: documentary checks, physical inspection, electrical tests and circuit-context analysis.
6. Publishing: case records, component records, source records and typed graph relations.
7. Interface/automation: later OCR, search adapters, PDF extraction, APIs and local-first UI.

## Canonical entities
Physical Sample; Component Identity; Orderable Part Number; Observed Marking; Marking Code; Manufacturer; Package; Terminal; Datasheet Document; Claim; Evidence Item; Candidate; Board Context; Test Procedure; Test Result; Decision.

## Data flow
Intake → preserve originals → observe → transcribe → generate candidates → resolve manufacturer/package → retrieve exact documents → compare claims → inspect/test if needed → independent review → publish.

A failed stage returns to the earliest unresolved stage. Search snippets cannot bypass exact-part and package checks.

## Independent decision dimensions
- Identity: what product is it?
- Authenticity: is this physical sample genuine and correctly marked?
- Condition: is it electrically/mechanically functional?
- Suitability: can it safely and correctly serve in a proposed circuit?
- Provenance: where did the sample and evidence originate?

Verified identity does not imply the other dimensions.

## Integration boundary
Reuse EKTA taxonomy, evidence classes, source evaluation, stable IDs, Markdown records, graph conventions and CI. New predicates/schema fields require compatibility review.

## Failure containment
If OCR is uncertain, preserve alternatives. If manufacturer is unknown, do not invent one. If exact suffix is unresolved, do not copy ratings from a related part. If pinout is unresolved, prohibit powered testing. If hazards cannot be controlled, stop and mark BLOCKED.