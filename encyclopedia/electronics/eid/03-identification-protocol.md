# EID Standard Operating Procedure — Component Identification

**ID:** EKTA-EID-SOP-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED — field review required

## Mandatory rules
1. Preserve original evidence; never overwrite source photos.
2. Record exactly what is visible before interpreting it.
3. Separate literal transcription, OCR suggestions and human interpretation.
4. Generate multiple candidates when ambiguity exists.
5. Package resemblance, board location and search snippets are not identity proof.
6. Verify exact MPN, suffix, package and datasheet revision.
7. Verify pinout and tab/case connection from the exact package drawing.
8. Record contradictions and rejected candidates.
9. Never apply a related part's ratings to the target without manufacturer-supported equivalence.
10. Stop testing when pinout, ratings, isolation or hazard controls are unknown.

## Procedure
### 0 — Case creation
Assign immutable case ID; record intake date, operator, origin, equipment/board, installed/removed state and question.

### 1 — Evidence preservation
Store originals; record filename, timestamp if known, capture device if known, orientation and transformations. Future tooling should calculate cryptographic hashes. Crops/rotations/OCR outputs are derivatives linked to originals.

### 2 — Visual observation
Record body shape/material, terminal count/arrangement, mounting features, hole, exposed/insulated metal, polarity and pin-1 marks, logo, every text line, damage, corrosion, sanding, resurfacing and discoloration. Do not mark an exact package as verified until geometry matches a recognized outline and manufacturer drawing.

### 3 — Marking transcription
Record each line independently; preserve order, orientation, case, punctuation and spaces. For uncertain glyphs record alternatives such as 8/B, 0/O, 1/I/l. Confidence should be recorded per character.

### 4 — Manufacturer/logo analysis
Compare logo geometry against manufacturer-owned marking guides, product documents and dated corporate identity references. Logo resemblance alone is not proof of manufacturer or authenticity.

### 5 — Package identification
Measure body length/width/thickness, lead pitch/width/thickness, hole diameter/location, tab dimensions and terminal-to-body relationships. Record measurement method and uncertainty.

### 6 — Candidate generation
Search exact marking, normalized variants, line combinations, logo, package, lead count and device family. Prefer manufacturer sources, then authorized distributors, established databases, then community sources. Keep rejected candidates.

### 7 — Candidate discrimination
Compare exact MPN/suffix, top-mark mapping, logo, package geometry, terminal count/pinout, device class, ratings, date/lot plausibility, board role and document revision. A decisive unexplained contradiction rejects a candidate.

### 8 — Datasheet verification
Retrieve exact manufacturer document. Record issuer, document number, revision/date, exact MPN, package, lifecycle, errata/PCN and page/table/figure for every extracted claim. A related suffix remains contextual only.

### 9 — Non-powered inspection
Use continuity, resistance, diode mode, capacitance and other low-energy methods only when device class and conditions are understood. In-circuit results are marked circuit-influenced.

### 10 — Controlled electrical validation
Derive conditions from exact datasheet and equipment capabilities. Record instrument, calibration status if relevant, fixture, wiring, ambient/case temperature, stimulus, duration, measured values, uncertainty and stop limits. High-voltage/mains work requires qualified personnel, rated equipment, guarding, risk assessment, discharge and verified safe state.

### 11 — Independent review
Second reviewer checks transcription, manufacturer, package, exact part number, source quality, pinout and extracted ratings. Multiple AI outputs are not independent physical corroboration.

### 12 — Disposition
Choose UNIDENTIFIED, AMBIGUOUS, PROBABLE, HIGH_CONFIDENCE, VERIFIED, CONFLICT or BLOCKED. Publish only supported claims and record next discriminating action.

## Stop conditions
Mark BLOCKED if source image/provenance is inadequate, candidate set is too broad, package affects safety/pinout but is unknown, exact datasheet is unavailable for required limits, relabelling risk is material, or hazards cannot be controlled.

## Required outputs
Case file, evidence manifest, transcription, candidate matrix, source register, package record, pinout record, test plan/results, decision log and review record.