# EKTA Exact-Duplicate Triage — 2026-12-20

**Source evidence:** Byte census artifact from GitHub Actions run [50615029984](https://github.com/metsam-mastem/EKTA/actions/runs/50615029984). Tested checkout: `549ed5fa23923a55d23c5f82c0856f77c205821a`.

The census found two SHA-256 duplicate groups (four paths). Exact equality is a discovery signal, not proof that one path is redundant. No file was deleted or renamed.

## D-001 — Empty UFO plist fixture pair

- SHA-256: `55a9c3dbd2e3925788619684eace456de8fcbdd4e0afb681237cdcff36d6bda9`
- Size: 179 bytes each.
- Paths:
  - `projects/fontlab/tests/fixtures/minimal.ufo/groups.plist`
  - `projects/fontlab/tests/fixtures/minimal.ufo/kerning.plist`
- Observed content: both are valid empty plist dictionaries.
- Context: distinct UFO data files with different semantic roles; empty initial values can legitimately be byte-identical.
- Disposition: **PRESERVE BOTH**. Do not deduplicate. Follow-up: verify the UFO fixture parser/test suite accepts both files and that the fixture README documents the minimal structure.

## D-002 — PMCS template and live project record

- SHA-256: `d200a87d50db9c06f97348288838eceba16e628ab6877f55be2154694874d6db`
- Size: 2,526 bytes each.
- Paths:
  - `templates/project-control/project-record.yml`
  - `upds/pmcs/projects/EKTA-PRJ-PMCS-0001.yml`
- Observed content: byte-identical YAML. The supposed template contains a concrete project ID, title, owner, work packages, milestone and project-specific risk. The second path is the corresponding PMCS project record.
- Consumer inspection: `tests/test_pmcs_validation.py::test_schema_template` loads this file and checks that it validates against the PMCS schema. `tools/validate_pmcs.py` loads production records only from `upds/pmcs/projects/`; it does not load the template. The PMCS protocol explicitly identifies the `upds/pmcs/projects/` record as canonical.
- Risk: this is not evidence of two simultaneously loaded production records. It is a non-generic template/example copied byte-for-byte from a live canonical project record. Future project creation from this file could accidentally clone the PMCS project's identity, title, owner and work packages.
- Disposition: **KEEP BOTH; FLAG TEMPLATE QUALITY DEFECT (P1), NOT A RUNTIME DUPLICATE**. Preserve the canonical live record. Convert the template into a clearly marked reusable starter (valid example ID, neutral values and explicit placeholder instructions) only after updating the test and verifying every reference. Validate schema, loader, tests and docs before changing it.

## Follow-up acceptance

1. Inspect PMCS schema, loader, tests and all references to `templates/project-control/project-record.yml`.
2. Determine whether the template is consumed by code, documentation or automation.
3. Propose a parameterized template without changing canonical project IDs or the live record.
4. Run YAML parsing, schema validation and PMCS tests.
5. Record reviewer decision and evidence before closing D-002.

## Scope boundary

This triage covers only the two exact duplicate groups emitted by the tracked-blob census. It does not identify semantic duplicates with different bytes, duplicated historical objects, external LFS payloads or gitlink contents.
