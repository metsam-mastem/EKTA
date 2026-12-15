# Sport and Human Performance Atlas — Acceptance and Safety Matrix

| ID | Area | Acceptance criterion | Required evidence | Initial status |
|---|---|---|---|---|
| HPS-01 | Physiology | Separate acute response, chronic adaptation and population-specific effects | Primary/review sources | NOT_RUN |
| HPS-02 | Exercise | Distinguish health guidelines from individualized training prescription | Guideline source and scope | NOT_RUN |
| HPS-03 | Nutrition | Separate dietary patterns, energy restriction and fasting protocols | Protocol-specific evidence | NOT_RUN |
| HPS-04 | Fasting | Avoid universal metabolic timelines and unsupported autophagy claims | Human evidence appraisal | NOT_RUN |
| HPS-05 | Measurement | Record instrument, protocol, units and uncertainty | Measurement protocol | NOT_RUN |
| HPS-06 | Safety | Include contraindications, red flags and referral boundaries | Qualified expert review | NOT_RUN |
| HPS-07 | Social context | Preserve cultural, economic and accessibility context | Editorial review | NOT_RUN |
| HPS-08 | Integration | Link to UKA-15 without creating a parallel taxonomy | Manual crosswalk and taxonomy review | PASS |
| HPS-09 | Documentation | Validate internal links and source metadata on exact content commit | CI run 49580190962 / run 3909 | PASS |
| HPS-10 | Canonical records | Validate all 17 concept front-matter records against the existing schema and controlled taxonomy | `tools/validate_docs.py`, CI run 3909 | PASS |
| HPS-11 | Identity integrity | Ensure new concept IDs are unique and do not collide with existing records | Strict identifier audit, CI run 3909 | PASS |
| HPS-12 | Provenance | Ensure each concept cites registered source IDs and bounded source relevance | Manual source-ID cross-check against register | PASS |
| HPS-13 | Universal field mapping | Keep UKA crosswalk explicit and avoid misusing engineering domains/layers | Manual catalog and taxonomy review; document-level only | PASS |

This is an educational atlas, not an individualized exercise, nutrition, fasting or medical prescription. Medical conditions, medication interactions, pregnancy, minors, frailty and eating-disorder risk require appropriate professional guidance. Status values are PASS, FAIL, NOT_RUN and BLOCKED.


## Verification snapshot

- Content revision tested: `0704f242f1d7ec8cef66c7ce279421cc5625db7a`.
- GitHub Actions run: [49580190962](https://github.com/metsam-mastem/EKTA/actions/runs/49580190962), run 3909 — SUCCESS.
- The successful workflow included documentation/schema/link validation, strict identifier integrity, semantic identity/relation validation, claim/evidence/traceability validation, unit/runtime tests, integration tests, frontend validation and typed graph export.
- HPS-01 through HPS-07 remain NOT_RUN because specialist scientific/clinical review and deeper evidence appraisal have not been performed.
- A later documentation-only change to this matrix is being revalidated separately; do not treat run 3909 as validation of a subsequent commit.
