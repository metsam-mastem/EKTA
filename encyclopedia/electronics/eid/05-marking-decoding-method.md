# Component Marking Decoding Method

**ID:** EKTA-EID-METHOD-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Data layers
1. raw visual observation;
2. literal transcription by line;
3. character alternatives;
4. OCR hypotheses with model/tool version;
5. normalized search forms;
6. semantic interpretation (MPN, top mark, date, lot, site, logo);
7. verified mapping supported by manufacturer documentation.

Never replace raw transcription with normalized search form.

## Common glyph ambiguities
0/O/Q; 1/I/l; 2/Z; 5/S; 6/G; 8/B; D/0; C/G; F/E; P/R; U/V; punctuation and logo strokes. Record alternatives, not silent corrections.

## Search expansion
Search exact string; case-normalized form; spaces/hyphens; plausible OCR alternatives; each line independently; concatenated/segmented lines; marking + logo hypothesis; marking + package/lead count; manufacturer top-mark lookup; archived/obsolete records. Variants are retrieval aids, not proof.

## Manufacturer-specific decoding
Top-mark rules may be manufacturer-, product-family-, package- and factory-specific. Retrieve the applicable official marking guide or datasheet marking table; record scope/revision. A generic web result or logo resemblance cannot establish manufacturer.

## Date/lot/site codes
Treat short alphanumeric lines as unknown until an official convention maps them. Do not infer date from a circular wheel, week/year pattern or code position without documentation.

## Candidate matrix
For each candidate record manufacturer, exact MPN, source, marking match, logo status, package match, terminal/pinout match, suffix match, date/lot plausibility, device class, contradictions, disposition and reviewer.

## Decision rules
An exact official top-mark table is stronger than distributor snippet. Package and pinout must agree. Any critical unexplained contradiction prevents VERIFIED. If multiple candidates remain, keep AMBIGUOUS. A correctly transcribed mark does not establish authenticity.

## Output
Raw line transcription, alternatives, search forms, logo status, candidate matrix, rejected hypotheses, exact mapping source and unresolved uncertainty.