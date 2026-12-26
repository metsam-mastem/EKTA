# Research and Evidence Processing Protocol

Protocol ID: NCBSA-RES-PROT-001  
Status: Proposed.

## 1. Search and acquisition

Search bibliographic catalogs, publisher pages, PubMed/MEDLINE, Cochrane Library, NIH/NCCIH/ODS, Crossref/DOI, institutional repositories and open-access repositories. Record query, date, database, filters and retrieval count.

Prefer:
1. Clinical guidelines and high-quality systematic reviews for clinical outcome questions.
2. Systematic reviews/meta-analyses of randomized trials for intervention effects.
3. Primary randomized trials for direct intervention evidence.
4. Prospective/observational studies for associations.
5. Mechanistic studies for biological plausibility.
6. Textbooks and expert reviews for foundational structure.
7. Commercial and coaching pages only for product identity or framework descriptions, not efficacy validation.

## 2. Source record

Required metadata:
- stable source ID;
- full title and author/editor list;
- year, publisher/journal, volume, issue and pages;
- DOI, PMID, PMCID, ISBN or catalog identifier;
- source type and peer-review status;
- canonical URL and access date;
- access model (open, author manuscript, preview, library loan, purchase, restricted);
- license and redistribution constraints;
- correction/retraction state;
- extraction status and reviewer.

## 3. Claim-level extraction

Each claim must be atomic and include:
- claim ID;
- bounded paraphrase;
- population and context;
- intervention/exposure and comparator;
- outcome and measurement;
- study design and sample size;
- effect estimate and confidence interval when reported;
- follow-up/duration;
- limitations, risk of bias and conflicts;
- supporting and contradicting sources;
- certainty/evidence grade;
- scope and applicability;
- reviewer and review date.

Do not turn a mechanistic hypothesis into a clinical benefit claim. Do not convert an association into causation.

## 4. Evidence appraisal

For intervention evidence, use suitable tools such as RoB 2 for randomized trials, ROBINS-I for non-randomized intervention studies, AMSTAR 2 for systematic reviews and GRADE for certainty where appropriate. Record why a tool is or is not applicable.

For intuition and cognition research, assess construct validity, task validity, preregistration, sample size, reliability, external validity, ecological validity, outcome leakage, hindsight bias and publication bias.

## 5. File and source handling

- Prefer lawful open-access full text, accepted manuscripts and library lending.
- Record a catalog entry even when full text is inaccessible; set extraction status to METADATA_ONLY.
- Do not scrape access-controlled sources or bypass DRM/paywalls.
- Do not store copyrighted full books or substantial copyrighted passages without authorization.
- Preserve original filenames, source URLs, checksums and licenses for lawfully acquired files.
- Keep source text, extracted claims, translations and EKTA synthesis as separate artifacts.

## 6. Validation gates

| Gate | Requirement | Status vocabulary |
|---|---|---|
| Bibliographic | Metadata and identifier resolve | PASS / FAIL / NOT RUN / BLOCKED |
| Access | File/access route and rights recorded | PASS / FAIL / NOT RUN / BLOCKED |
| Methodological | Design, population, measures and bias appraised | PASS / FAIL / NOT RUN / BLOCKED |
| Claim | Claim is bounded and linked to supporting evidence | PASS / FAIL / NOT RUN / BLOCKED |
| Safety | Clinical boundary, interactions and privacy considered | PASS / FAIL / NOT RUN / BLOCKED |
| Integration | Links and taxonomy placement validated | PASS / FAIL / NOT RUN / BLOCKED |
| Reproducibility | Extraction version, date, reviewer and source hash recorded | PASS / FAIL / NOT RUN / BLOCKED |

A source being found is not equivalent to a source being reviewed. A document being committed is not equivalent to scientific validation.
