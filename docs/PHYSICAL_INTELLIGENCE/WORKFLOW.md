# Physical Intelligence Investigation Workflow

## Stage 0 — Intake and preservation

Create a case ID; retain unmodified originals; calculate SHA-256; record capture date, camera/source, side/view, scale reference, known dimensions, context and permission to process. Never overwrite originals.

## Stage 1 — Image quality and normalization

Assess focus, motion blur, glare, occlusion, perspective, color cast and resolution. Generate rectified/cropped derivatives while retaining transform metadata. Request multiple independent views only when the evidence is insufficient; do not silently discard low-quality frames.

## Stage 2 — Observation extraction

Record literal text exactly as seen, including uncertain characters. Keep OCR alternatives such as `0/O`, `1/I`, `5/S`, `8/B`; never replace the literal observation with a guessed correction. Capture logos, dimensions, package outline, connectors, fasteners, board layers, silkscreen, trace patterns and distinctive geometry.

## Stage 3 — Parallel discovery lanes

| Lane | Query material | Desired result |
|---|---|---|
| Exact marking | quoted code, spacing variants, revision | exact model/document hits |
| OCR alternatives | character substitutions, split/join forms | recover misread codes |
| Manufacturer | logo, legal name, product family | primary catalog |
| Visual | whole object, distinctive crop, reverse-image provider | visually similar candidates |
| Geometry | dimensions, hole/connector/pin layout | family and variant narrowing |
| Context | surrounding components, interfaces, use | functional classification |
| Domain repositories | GitHub, open hardware, academic repositories | design files, firmware, CAD |
| Documents | datasheet, manual, service guide, patent, standards | exact authoritative claims |

Run lanes concurrently where possible. Do not treat several engines indexing the same source feed as independent evidence.

## Stage 4 — Candidate matrix

For every candidate record:
- exact title, manufacturer and part/model number as published;
- exact variant/suffix/revision;
- candidate source and access date;
- matching observations;
- conflicting observations;
- primary document availability;
- package/geometry/pinout applicability;
- source independence and rights status;
- review state and unresolved questions.

## Stage 5 — Decision and abstention

Allowed states: `UNIDENTIFIED`, `AMBIGUOUS`, `PROBABLE`, `HIGH_CONFIDENCE`, `VERIFIED`, `CONFLICT`, `BLOCKED`. Use existing EID rules for electronics. Do not use a numeric model score as a probability. A candidate with a critical contradiction cannot be VERIFIED regardless of aggregate score.

## Stage 6 — Engineering handoff

For electronics: EID owns component identity and datasheet applicability; HES owns board/circuit lifecycle; PCB image reconstruction tools can produce editable drafts, not automatically verified schematics. For mechanical objects, hand off to the relevant CAD/materials/manufacturing knowledge owner. For consumer products, use manufacturer documentation and model/region variants.

## Stage 7 — Publish and learn

Publish a human-readable report, structured case record, source register updates, annotated evidence, rejected hypotheses, test manifest and typed graph links. Preserve old decisions and supersede rather than erase. A new source or physical measurement reopens the case.
