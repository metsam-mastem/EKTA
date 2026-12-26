# UKA Validation, Evidence and Coverage Plan
**Version:** 0.1.0  
**Status:** PROPOSED / TEST SPECIFICATION  
**Date:** 2026-12-23

## 1. Validation layers

| Layer | Required checks | Evidence artifact |
|---|---|---|
| Repository integrity | paths exist; no unintended overwrites; branch base and diff recorded | Git tree / commit / PR diff |
| Taxonomy integrity | unique IDs; allowed field IDs; no duplicate aliases; stable vocabulary | validator output |
| Crosswalk integrity | source scheme/version; target IDs resolve; mapping rationale present | crosswalk report |
| Schema integrity | records validate against current schemas; unknown properties handled per policy | JSON Schema test output |
| Reference integrity | local links resolve; external URLs are syntactically valid; citations have metadata | link/source audit |
| Provenance integrity | publisher, title, version/date, URL/DOI, access date, source type, license/status | source-register audit |
| Claim integrity | claim scope, evidence direction, limitations, confidence rationale, reviewer | claim/evidence audit |
| Graph integrity | endpoint IDs resolve; predicates are canonical; direction and relation rationale are valid | graph validator |
| Linguistic integrity | language/script, sense separation, aliases and translation uncertainty | lexical validator |
| Safety and compliance | domain-specific review, risk classification, legal/license and privacy checks | review record |
| Coverage integrity | empty/unresearched/inaccessible/out-of-scope distinguished | coverage matrix |
| Regression integrity | existing taxonomy/runtime behavior unchanged | full relevant test suite |

## 2. Required status vocabulary

Use only the repository-approved status vocabulary. For execution reporting, use:
- **PASS:** command/test executed and evidence supports success.
- **FAIL:** executed and evidence demonstrates a defect.
- **NOT RUN:** not executed.
- **BLOCKED:** cannot execute because a named dependency or permission is missing.

Do not infer PASS from documentation or successful file creation.

## 3. Coverage measures

Publish separate numerators and denominators:
- structural: approved fields registered / approved field inventory;
- content: fields with reviewed canonical records / registered fields;
- source: records with valid source metadata / records requiring sources;
- evidence: claims with adequate supporting or qualifying evidence / published claims;
- review: reviewed records / candidate records;
- relation: valid resolvable edges / declared edges;
- lexical: required senses with reviewed language labels / identified senses;
- application: fields with validated methods, skills or cases / populated fields;
- freshness: sources within their review interval / sources requiring periodic review.

Do not use a weighted aggregate unless weights, missing-data behavior and intended decision use are documented.

## 4. Test catalogue

The implementation should provide automated tests for:
1. uniqueness of stable IDs across canonical registries;
2. no duplicate normalized labels within the same language and sense scope;
3. all UKA field references resolve;
4. every specialist atlas has a valid entry path and declared field mapping;
5. no crosswalk points to a missing external scheme version;
6. every relation uses a canonical predicate and resolvable endpoints;
7. all published records meet their schema and required provenance fields;
8. all local Markdown links in the changed package resolve;
9. external URLs are recorded with source title, publisher and access date;
10. candidate/proposed records cannot be promoted by generation alone;
11. safety-critical content has the required review metadata;
12. existing taxonomy and runtime fixtures remain unchanged;
13. coverage reports preserve the distinction between empty, unknown, inaccessible and out-of-scope;
14. generated indexes identify source commit and generator version.

## 5. Current execution record

This specification is not itself a test result. The following must be filled only after actual execution:

| Check | Status | Evidence |
|---|---|---|
| Repository baseline and changed-path collision audit | NOT RUN | — |
| YAML/JSON syntax validation | NOT RUN | — |
| JSON Schema validation | NOT RUN | — |
| Stable ID and duplicate audit | NOT RUN | — |
| Crosswalk endpoint audit | NOT RUN | — |
| Local link audit | NOT RUN | — |
| External source reachability/review | NOT RUN | — |
| Graph predicate and endpoint audit | NOT RUN | — |
| Existing regression test suite | NOT RUN | — |
| CI workflow result for proposed commit | NOT RUN | — |

## 6. Release gate

A package can be described as DOCUMENTED when its scope and contracts are present. It can be described as IMPLEMENTED only when the corresponding code/data exists. It can be described as VALIDATED only when the relevant checks ran and evidence is attached. Partial validation must be reported by layer; no global VALIDATED label is permitted while a required layer remains NOT RUN or BLOCKED.
