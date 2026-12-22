# EKTA Studio — Knowledge & Asset Identity Model

**Status:** PROPOSED  
**Purpose:** Make every file, concept, source, code module, design, test and build artifact discoverable and traceable without forcing all assets into one storage format.

## 1. The four identities

Every managed asset should expose four related but distinct identities:

1. **Storage identity** — repository, path, blob/content digest, media type and revision.
2. **Knowledge identity** — canonical concept, method, standard, decision, source or topic represented.
3. **Engineering identity** — project, subsystem, component, module, API, interface, test or deployment role.
4. **Evidence identity** — origin, author/tool, timestamp, source revision, validation record and confidence.

Do not assume one file equals one concept. A document may cover many concepts; a concept may be explained by multiple files, implementations and sources.

## 2. Asset envelope

Proposed interoperable YAML representation:

```yaml
asset_id: "urn:ekta:asset:repo-path:docs/example.md"
asset_type: "document"
title: "Example engineering document"
storage:
  repository: "metsam-mastem/EKTA"
  path: "docs/example.md"
  revision: "<git-commit-or-blob-sha>"
  media_type: "text/markdown"
knowledge:
  concept_ids: []
  territory_ids: []
  domain_ids: []
  layer_ids: []
engineering:
  project_ids: []
  component_ids: []
  interface_ids: []
  test_ids: []
provenance:
  origin: "authored|external|generated|imported"
  sources: []
  created_by: "human|agent|tool"
  created_at: "<ISO-8601>"
lifecycle:
  status: "PROPOSED"
  review_state: "UNREVIEWED"
relationships: []
evidence_refs: []
```

This is an illustrative envelope, not yet a normative schema. Existing EKTA schemas and IDs remain authoritative until a reviewed schema ADR ratifies an extension.

## 3. Asset types

- Knowledge: concept, method, technique, pattern, standard, glossary entry, taxonomy record.
- Source: official documentation, paper, repository, dataset, specification, media reference.
- Engineering: project, subsystem, component, module, package, API, interface, schema, configuration.
- Design: 2D drawing, vector asset, CAD part, assembly, mesh, scene, material, render.
- Execution: notebook, script, command recipe, workflow, experiment, simulation, job.
- Quality: test, test suite, benchmark, inspection, review, validation report.
- Delivery: build, package, release, deployment manifest, SBOM, artifact.
- Governance: decision, policy, approval, risk, exception, audit event.

## 4. Typed relationships

Initial relationship vocabulary (candidate; reconcile with current EKTA graph schema before adoption):
- `REPRESENTS`: file represents concept.
- `IMPLEMENTS`: code implements specification or concept.
- `SPECIFIED_BY`: artifact is constrained by a specification.
- `DEPENDS_ON`: runtime or build dependency.
- `IMPORTS`: source-level import/reference.
- `TESTED_BY`: code/component is covered by test.
- `GENERATED_FROM`: artifact derives from source inputs.
- `VALIDATED_BY`: claim or artifact has validation evidence.
- `CITES`: document cites a source.
- `SUPERSEDES`: successor replaces prior artifact without deleting it.
- `AFFECTS`: change has impact on a component or artifact.
- `VISUALIZES`: view or diagram depicts an entity.
- `BUILT_FROM`: package derives from source revision and build recipe.

Relationships must include direction, source and target IDs, provenance, confidence, and (where relevant) revision or line range.

## 5. File-by-file explorer requirements

The explorer must support:
- hierarchical tree and flat search results;
- filters by file type, domain, territory, project, status, source and date;
- preview for Markdown, YAML, JSON, code, images, diagrams and PDFs where safe;
- source line anchors and symbol navigation;
- linked concepts, projects, dependencies, tests, decisions and evidence;
- Git blame/history/diff and current branch/revision;
- inbound/outbound graph navigation;
- "unclassified", "orphaned", "stale" and "unverified" queues;
- bulk classification proposals with preview and reversible promotion;
- exportable inventories and machine-readable snapshots.

## 6. Knowledge lifecycle

`CAPTURED → CLASSIFIED → LINKED → REVIEWED → CANONICAL`

Alternative outcomes: `REJECTED`, `DUPLICATE_CANDIDATE`, `STALE`, `SUPERSEDED`. Do not delete rejected or superseded evidence; preserve the decision and mapping.

## 7. Preservation and recovery

- Canonical assets remain in Git and keep their original paths unless a migration is separately approved.
- Search databases and graph indexes are projections, not sole copies.
- Every import first enters staging with source manifest, checksum, preview and collision report.
- Promotion is atomic where possible and records exact before/after revisions.
- Backups must include repository commit, runtime metadata export and artifact references.
- Recovery drills must verify reconstruction, not just backup creation.

## 8. Required integrity checks

- Every canonical ID is unique.
- Every relationship endpoint resolves or is explicitly marked external/unresolved.
- Every external claim has provenance.
- No asset path escapes the repository root.
- No duplicate content is silently discarded.
- No derived index is treated as authoritative.
- Every verified status points to evidence.
