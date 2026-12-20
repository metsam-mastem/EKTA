# YEKSOO Engineering Impact Analysis

**Document ID:** YEE-IMPACT-0001  
**Version:** 0.1.0  
**Status:** PARTIAL IMPLEMENTATION

## Purpose

Estimate the affected EKTA paths and declared capabilities before a change is merged. The report is revision-bound and read-only. It is an engineering review aid, not an automatic merge decision or proof of runtime breakage.

## Inputs and authorities

- Git commit history supplies the exact base/head diff.
- Capability Genome supplies explicit dependencies and canonical artifact links from the owning registries.
- Python AST supplies static imports for tracked modules under `runtime/` and `tools/`.
- Existing subsystem registries remain authoritative. The impact analyzer creates no new identity registry.

## Analysis procedure

1. Resolve base and head to full Git commit SHAs.
2. Resolve both revisions independently; compare their Git trees directly. The analyzer does not claim branch ancestry.
3. Read the name-status diff, preserving rename source and destination.
4. Build Capability Genome projections at both revisions.
5. Build static Python import graphs at both revisions and union their edges, retaining removed dependencies.
6. Seed direct impact from changed canonical registry files and referenced artifact paths.
7. Propagate impact backwards through resolved `depends_on`, `uses_contract`, `implemented_by` and `documented_by` edges.
8. Propagate Python import impact from changed modules to their importers, transitively.
9. Preserve every changed path that could not be mapped to a declared dependency as an unmapped review item.
10. Validate the output against `schemas/engineering-impact-report.schema.json`.

## Usage

```bash
python tools/engineering_impact.py --base <BASE_SHA> --head HEAD --format markdown
python tools/engineering_impact.py --base <BASE_SHA> --head HEAD --format json --output build/engineering-impact.json
```

Output is stdout by default. File output is restricted to the repository-local ignored `build/` directory. The tool does not write canonical records, install dependencies, execute repository code or access remote services.

## Output semantics

- `DIRECT`: a changed path or canonical source directly seeded the impact.
- `TRANSITIVE`: reached through an explicit dependency or static import relation.
- `unmapped_changed_paths`: changed paths not covered by the selected static dependency models; these require human review.
- `completeness=PARTIAL`: always retained because dynamic imports, runtime registration, non-Python dependencies and semantic dependencies are not fully modeled.

A clean report is not evidence that no impact exists. A zero unmapped count does not establish semantic completeness.

## Limitations

- Python imports are analyzed only for tracked modules under `runtime/` and `tools/`.
- Dynamic imports, reflection, entry points, YAML wiring, JavaScript/TypeScript imports, native linking, external services and runtime configuration are not resolved.
- Capability edges are only those explicitly emitted by the current Capability Genome. This is not a universal repository dependency graph.
- Parse errors and unresolved capability references are surfaced and reduce confidence.
- The report does not infer security approval, license compatibility, deployment safety or test sufficiency.

## Acceptance criteria

- Base/head revisions resolve to exact 40-character commits; the report records both immutable revisions.
- Added, modified, deleted and renamed paths are preserved.
- Direct and transitive Python import impact is deterministic.
- Canonical capability and documentation dependencies propagate without creating duplicate registries.
- Unmapped changed paths remain visible.
- JSON output conforms to the versioned schema.
- Focused tests and the repository CI run pass on the exact branch head.

## Review and governance

Every proposed change must still pass the owning subsystem's tests and review. A maintainer reviews the impact report and decides which tests, ADRs, security checks and compatibility checks are required. No merge or deployment is triggered by this analyzer.
