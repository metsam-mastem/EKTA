# EKTA Identifier Namespace Audit — 2026-12-09

**Status:** OBSERVED / PROPOSED ALLOCATION  
**Scope:** GitHub indexed-text search on the default branch at audit time  
**Repository:** https://github.com/metsam-mastem/EKTA

## Purpose

Prevent new traceability records from colliding with existing canonical IDs, legacy registers, templates, examples, or implementation references. This audit records search observations; it is not a substitute for a future deterministic repository-wide scan over all tracked blobs.

## Search observations

GitHub repository-scoped indexed-text searches were run for these prefixes:

| Prefix | Observed matches | Decision |
|---|---:|---|
| `EKTA-CON-` | 57 result entries | Existing canonical concept namespace; preserve |
| `EKTA-EVD-` | 1 result entry | Legacy evidence register namespace; reserve and do not reuse |
| `EKTA-ARC-` | 1 result entry | Existing architecture namespace; preserve |
| `EKTA-TEC-` | 1 result entry | Existing technique namespace; preserve |
| `EKTA-CMP-` | 0 | No indexed match observed; not allocated here |
| `EKTA-SRC-` | 8 result entries | Existing source namespace; preserve |
| `EKTA-DEC-` | 0 | No indexed match observed; not allocated here |
| `EKTA-WFL-` | 2 result entries | Existing workflow namespace; preserve |
| `EKTA-TST-` | 0 | No indexed match observed; not allocated here |
| `EKTA-CLM-` | 0 | Proposed for claims; not yet allocated |
| `EKTA-EVT-` | 0 | Proposed for evidence events; not yet allocated |
| `EKTA-TRC-` | 0 | Proposed for traceability links; not yet allocated |

The legacy evidence register `docs/EVIDENCE_INDEX.md` contains `EKTA-EVD-0001` and `EKTA-EVD-0002`. The new event family therefore uses `EKTA-EVT-`, not `EKTA-EVD-`.

## Allocation rules

1. Existing IDs are immutable; never recycle or silently reformat them.
2. A proposed namespace is not an allocated ID. Mint no IDs until deterministic collision checks run over all tracked text records and generated registries.
3. Namespace matching must be exact and prefix-aware. Do not treat different digit widths as separate namespaces.
4. Keep source IDs, concept IDs, legacy evidence IDs, evidence-event IDs, and traceability-link IDs as distinct entity types.
5. If a collision is found, preserve both source records and resolve through an explicit crosswalk; never delete or rewrite the older record to make the new schema fit.
6. Search index results can omit unindexed content, binary files, or newly pushed branch content. Record the search method and scope with every audit.

## Current conclusion

The proposed `CLM`, `EVT`, and `TRC` prefixes had no indexed-text matches on the observed default branch at audit time. They remain **PROPOSED / UNALLOCATED** until a deterministic full-repository scan and owner-reviewed namespace registry are implemented.

## Next verification

- Scan all tracked text blobs from an exact Git tree SHA, not just GitHub's search index.
- Detect IDs in front matter, YAML/JSON registries, Markdown bodies, templates, fixtures and source comments.
- Report exact file paths, duplicate IDs, prefix collisions, and references without a resolvable record.
- Preserve raw findings and exact tree SHA as evidence.


## Deterministic scan update — 2026-12-09

The proposed namespace scan is no longer pending. The exact candidate head `4615be62c2d90c54f82056f1d03acc30186d5b59` ran `tools/audit_identifier_integrity.py --strict-references` in CI run `48377544646` (SUCCESS): 421 text files scanned, 370 canonical files analyzed, 72 unique declarations, 164 references, zero duplicate declarations, zero unresolved references and zero JSON/YAML parse errors. Staging paths are included; tests/templates/examples are excluded from canonical identity indexing.

The scan implementation is CI-gated. It detects EKTA namespace duplicates and unresolved EKTA references; EID, UPDS, orchestration and organization namespace integrity remains covered by their respective validators. PR #7's staged Operating System ID collision remains separately confirmed and blocked.


## Final current-main result — 2026-12-09

The deterministic scanner and strict CI gate are now merged in main (`bb75720e8d69a39c835eba6e2130926df4b2443d`). Exact post-merge CI run `48378007692`: SUCCESS. It scanned 422 text files (371 canonical files; 51 test/template/example fixtures excluded from canonical identity indexing), finding 72 unique declarations and 168 references, with zero duplicate declarations, zero unresolved references and zero JSON/YAML parse errors. Staging paths remain included for collision detection. PR #7's separate staged `EKTA-CON-000008` collision remains blocked.
