# Atlas of Atlases — Architecture

## 1. Position in EKTA

AoA sits above the Universal Knowledge Atlas (UKA) as the catalogue and federation index. UKA classifies knowledge fields and record types; AoA classifies the knowledge systems that curate those records.

Do not confuse:
- **Atlas:** a governed knowledge product / domain collection.
- **Field:** an area of knowledge or practice.
- **Record:** a concept, method, claim, source, skill, artifact, etc.
- **Workspace:** a user-facing environment for exploring or producing work.
- **Engine:** executable software that performs a defined operation.

An atlas may contain multiple fields, record families, workspaces and engines.

## 2. Logical layers

1. Identity: immutable atlas ID, canonical name, aliases and version.
2. Scope: mission, inclusions, exclusions, domain boundaries and intended users.
3. Taxonomy: UKA field mappings plus specialist taxonomy references.
4. Content: canonical records remain in the owning atlas.
5. Evidence: sources, claim provenance, review and confidence rationale.
6. Relations: typed atlas-to-atlas and atlas-to-record links.
7. Runtime: browse, search, compare, graph, import and export interfaces.
8. Governance: lifecycle, review, versioning, licensing, safety and deprecation.

## 3. Registry record

Each registry entry should contain:
- identity: atlas_id, name, aliases, version;
- lifecycle: status, created, updated, maturity dimensions;
- location: repository, canonical path, entry document;
- scope: summary, includes, excludes, audience;
- classification: UKA fields, specialist taxonomy references;
- interfaces: web routes, CLI commands, APIs, export formats;
- contracts: schema paths, ID namespace, relation vocabulary;
- provenance: evidence references and last review;
- operations: maintainer, dependencies, blockers and next action.

The JSON Schema is the validation authority for registry shape. Registry values are not automatically proof of implementation; evidence links must be inspected.

## 4. Federation relations

Allowed initial relation types:
- `DEPENDS_ON`: a required upstream contract or service.
- `USES_TAXONOMY`: consumes a taxonomy without owning it.
- `MAPS_TO_FIELD`: maps an atlas scope to a UKA field.
- `OVERLAPS_WITH`: shares a documented scope.
- `COMPLEMENTS`: adjacent capabilities with a useful connection.
- `CONTRIBUTES_TO`: supplies records or evidence to another atlas.
- `INTEGRATES_WITH`: an implemented or explicitly proposed interface.
- `SUPERSEDES`: successor relationship; old identity remains.
- `REFERENCES`: non-operational discovery link.

A relation has source, target, type, status, rationale and evidence. Proposed relations must not be presented as working integrations.

## 5. Runtime target

The future Atlas Explorer should provide:
- global atlas search by name, alias, field, tag and capability;
- filters for status, maturity, language, modality and offline support;
- atlas profile pages with scope, canonical path, artifacts and evidence;
- graph view of dependencies, overlap and cross-domain links;
- coverage dashboard separating structure, content, evidence, runtime and validation;
- change history and version comparison;
- offline export/import of registry bundles.

The runtime must be rebuildable from Git-tracked registry files. A database or graph index is derived, never the only source of truth.

## 6. Security and quality

- Treat imported descriptions and external metadata as untrusted data.
- Never execute code or workflows merely because an atlas registry references them.
- Respect licenses and attribution for linked material.
- Keep secrets, private keys and personal data out of public registry records.
- Validate paths, URLs, IDs, relation endpoints and schema versions.
- Preserve unknowns; do not infer a live endpoint or passing test from documentation alone.
