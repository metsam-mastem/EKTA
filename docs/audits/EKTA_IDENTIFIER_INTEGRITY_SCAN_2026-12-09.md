# EKTA Identifier and Reference Integrity Scan — 2026-12-09

**Status:** PASS — exact candidate-head CI scan  
**Repository:** `metsam-mastem/EKTA`  
**Candidate SHA:** `4615be62c2d90c54f82056f1d03acc30186d5b59`  
**CI run:** `48377544646` (SUCCESS)  
**Command:** `python tools/audit_identifier_integrity.py --strict-references`

## 1. Scan coverage

| Metric | Result |
|---|---:|
| Tracked paths considered | 425 |
| Text files scanned | 421 |
| Canonical files analyzed | 370 |
| Test/template/example fixture files excluded from canonical identity indexing | 51 |
| Unique declared EKTA IDs | 72 |
| EKTA ID references | 164 |
| Duplicate declarations | 0 |
| Unresolved references | 0 |
| JSON/YAML parse errors | 0 |

Staging paths are included in identity indexing. Test, template and example directories are excluded from canonical identity uniqueness because illustrative identifiers are not production records. Binary/non-text files are not parsed. The scanner reads tracked text files and builds a deterministic inventory from the exact checkout.

## 2. Validation rules

1. Extract canonical declarations from Markdown front matter, explicit metadata labels and structured YAML/JSON `id`, `manifest_id`, `map_id` and `model_id` fields.
2. Extract explicit registry/index entries separately from canonical declarations so an index does not create false duplicate declarations.
3. Resolve EKTA-prefixed references across tracked text files against canonical declarations and registered IDs.
4. Detect duplicate declarations across different files.
5. Report malformed JSON/YAML files.
6. Fail CI on duplicate declarations or parse errors; the workflow also runs `--strict-references` and fails on unresolved references.
7. Include staging paths so a proposed record cannot silently reuse a canonical stable ID.

## 3. Result interpretation

The mainline candidate tree contains 72 unique EKTA ID declarations and 164 references. All detected references resolve to a canonical declaration or an explicit registry/index entry. No duplicate declarations or JSON/YAML parse errors were found in the scanned scope.

The known collision in open PR #7 is a separate cross-branch finding: its staged Operating System record uses `EKTA-CON-000008`, already assigned to canonical **Hardware Knowledge Atlas**. The candidate record is not part of mainline and therefore is not counted in the mainline scan. The scanner's unit tests include a staged-record duplicate case, proving that the same collision will fail the gate when that staged content is evaluated against mainline.

## 4. Source and evidence notes

- `EKTA-SRC-000009` is a canonical RESEARCHED source record and resolves from the research register and workflow references.
- Legacy `EKTA-EVD-0001` and `EKTA-EVD-0002` remain registered IDs; they were not reassigned or deleted.
- Claim `evidence_ids` now uses the evidence-event namespace `EKTA-EVT-`, matching `schemas/evidence.schema.json` and the traceability model. The correction is protected by positive EVT and negative legacy EVD tests.
- Zero unresolved references is scoped to EKTA-prefixed IDs detected in the 370 canonical files; it is not proof that every source claim is factually supported or that every external source has redistribution rights.

## 5. Separate namespace validators

This scanner intentionally focuses on EKTA-prefixed identifiers. The repository's CI separately validates EID case/source/evidence structures, UPDS document IDs, orchestration/workstream IDs and engineering-organization crosswalk IDs. It does not claim to validate arbitrary non-EKTA identifiers or binary content.

## 6. Related integrity correction

The scan found that `docs/REPOSITORY_INTEGRATION_MAP.yml` was not valid YAML because a duplicate JAF area block had been appended after the root mapping. The block is retained as commented historical text; the active `jaryan-android-forge` area remains singular and its authority statement now reflects the partial CLI implementation. A regression test parses the YAML and asserts exactly one active JAF area.

## 7. Remaining independent gates

- PR #7: BLOCKED by the confirmed `EKTA-CON-000008` collision; no canonical ID is changed.
- PR #25: BLOCKED by 3DCAP ownership/license and supply-chain review.
- Full line-level semantic review of all 331/332 added paths: NOT RUN.
- Clean-clone recovery and independent backup/restore: NOT RUN.
- Production threat model, authorization review and repository license decision: OPEN.


## Post-merge mainline confirmation — 2026-12-09

The scan was repeated by the exact merge-commit CI run `48378007692` on main SHA `bb75720e8d69a39c835eba6e2130926df4b2443d` and remained successful:

| Metric | Post-merge result |
|---|---:|
| Tracked paths considered | 426 |
| Text files scanned | 422 |
| Canonical files analyzed | 371 |
| Test/template/example fixtures excluded from canonical identity index | 51 |
| Unique declarations | 72 |
| References | 168 |
| Duplicate declarations | 0 |
| Unresolved references | 0 |
| JSON/YAML parse errors | 0 |

This is the current-main evidence. The earlier candidate-head scan remains preserved as a separate exact-revision result.
