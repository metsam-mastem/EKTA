# APP ATLAS Coverage and QA Snapshot

**Snapshot date:** 2026-12-20  
**Branch:** `feat/app-atlas-inventory-2026-12-20`  
**Pull request:** https://github.com/metsam-mastem/EKTA/pull/349

## Inventory counts

| Artifact | Count | Interpretation |
|---|---:|---|
| Original screenshot assets | 4 | Full-resolution JPEGs extracted from the user ZIP |
| Candidate observations | 832 | Visible-label candidates; not unique verified applications |
| Candidate labels CSV | 832 rows | Human-readable export sorted by inferred alphabetical sequence |
| Candidate icon slots | 924 | Coordinate-projection candidates; require visual confirmation |
| Reconciliation difference | 92 | Candidate slots minus label observations; not a certified missing-app count |
| Screenshot 1 observations | 172 | Supplied file order 1; inferred alphabetical position 4 |
| Screenshot 2 observations | 211 | Supplied file order 2; inferred alphabetical position 3 |
| Screenshot 3 observations | 202 | Supplied file order 3; inferred alphabetical position 2 |
| Screenshot 4 observations | 247 | Supplied file order 4; inferred alphabetical position 1 |
| Researched application identities | 7 | Termux, UserLAnd, Acode, OpenCode, F-Droid, Spck Editor, Pydroid 3 |
| Claim-level evidence records | 21 | Official source claims for the seven seed apps |
| Repository resource records | 13 | Official source repos, asset repos, docs/legacy source roles |
| Hugging Face resources linked to seed apps | 0 | No direct app-to-HF relationship verified in this pass |
| Binary source files verified in GitHub | 0 | Hash manifest exists; binary upload remains pending |

## Integrity

- The ZIP and four extracted JPEG SHA-256 values match the source evidence manifest.
- Candidate observation JSONL parses successfully.
- Application, evidence and repository resource JSONL parse successfully.
- Observation IDs, application IDs, evidence IDs and repository resource IDs are unique.
- Application → observation/evidence and repository resource → application/evidence references were checked; no broken references were found in the current snapshot.
- All three initial JSON Schema documents parse as JSON.
- A fourth schema was added for repository resources.
- A GitHub Actions workflow was added to run schema and cross-reference validation on pull requests and relevant pushes.

## Automated validation

- GitHub Actions workflow `APP ATLAS validation`: **PASS**.
- Run ID: `50628185251`.
- The clean-checkout Python validator successfully validated JSONL records against all five JSON Schemas and checked unique IDs, category references and cross-entity references.

## What this report does not claim

- 832 does not mean 832 distinct apps. The ledger intentionally retains repeated labels and ambiguous observations.
- No exact total icon count has been certified yet. The 924-slot projection is an estimate pending visual audit.
- Not every observation has pixel coordinates or a crop file.
- Only four application identities have initial technical research.
- The full set of official docs, APIs, source repositories, SDKs and model resources has not yet been researched.
- The original ZIP/JPEG bytes are not yet stored and fetch-verified in the EKTA repository.

## Completion gates

The atlas can be marked complete only after coordinate/crop coverage, exact identity resolution, app-by-app research, repository/license review, binary asset verification, schema/CI success and a final unresolved-items report.
