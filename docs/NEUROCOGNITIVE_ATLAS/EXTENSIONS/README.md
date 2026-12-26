# Neurocognitive Atlas Extensions

Package: NCBSA-EXT-001  
Status: Documentation implementation on an isolated feature branch.  
Parent: ../README.md  
Canonical taxonomy: ../../UNIVERSAL_KNOWLEDGE_ATLAS/README.md

## Scope

This additive extension connects four workstreams without creating a parallel medical taxonomy:

1. Bibliography and legal access routes for three-brain and intuition books.
2. Evidence summaries for probiotics, omega-3, CoQ10 and products named Omega Vision.
3. Intuition engineering: capture, test and calibrate intuitive judgments.
4. Evidence governance: provenance, study design, population, outcome, uncertainty, safety and licensing.

## Files

- BOOKS_AND_SOURCE_CATALOG.md — books, handbooks and source classification.
- SUPPLEMENT_EVIDENCE_ATLAS.md — mechanisms, outcome evidence, product disambiguation and safety.
- INTUITION_ENGINEERING_METHODS.md — intuition models, measurement and applied methods.
- RESEARCH_PROTOCOL.md — repeatable source appraisal and validation.

## Integration constraints

- Reuse the existing NCBSA and UKA maps; do not mint canonical taxonomy IDs here.
- Separate empirical findings from coaching frameworks, NLP/mBIT, philosophical interpretations and commercial product claims.
- No diagnosis, prescription, dosage recommendation or treatment substitution.
- Product labels are versioned snapshots, not evidence of clinical efficacy.
- Link copyrighted books to publisher, catalog, preview or library-loan pages; do not mirror unauthorized copies.
- Preserve existing artifacts; this extension adds new files only.

## Acceptance state

| Check | Status | Evidence |
|---|---|---|
| Existing NCBSA package inspected | PASS | PR #201 merged; merge commit eaa206a64eb6d5cb99dcfb03fe4038dba067f007 |
| Extension branch created from main | PASS | feat/neurocognitive-intuition-nutrition-atlas-v1 |
| Catalog drafted | PASS | This branch |
| Supplement evidence atlas drafted | PASS | This branch |
| Intuition engineering methods drafted | PASS | This branch |
| Automated CI and link validation | NOT RUN | Awaiting PR checks |
| Specialist scientific review | NOT RUN | Not claimed complete |
| Merge to main | BLOCKED | Requires explicit approval |
