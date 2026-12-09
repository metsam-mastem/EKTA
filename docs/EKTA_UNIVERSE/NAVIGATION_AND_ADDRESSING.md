# EKTA Universe — Knowledge Addressing, Search and Navigation

**Document ID:** EKTA-UNIVERSE-NAV-0001  
**Status:** PROPOSED — navigation and identity integration contract  
**Date:** 2026-12-10

## 1. Purpose

Make every knowledge object, project, source, decision, workflow, artifact, and relation findable and addressable without duplicating canonical identities or depending on a chat session.

## 2. Addressing layers

Use the narrowest stable address available:

1. **Repository address:** repository + immutable revision + path.
2. **Canonical record address:** existing EKTA stable ID + record family.
3. **Relation address:** subject ID + predicate + target ID + relation record/source.
4. **Source address:** source ID + canonical URL or archived artifact digest + accessed/version date.
5. **Decision address:** ADR/RFC ID + status + decision revision.
6. **Work address:** workstream/task/run ID + state + source revision.
7. **Artifact address:** artifact ID + SHA-256 + media/type + producing run.
8. **Runtime address:** API route + schema version + authorization scope.

Suggested URI-like representation (illustrative; not a new reserved ID namespace):
`ekta://repo/metsam-mastem/EKTA@<commit>/encyclopedia/<path>`  
`ekta://concept/<existing-canonical-id>`  
`ekta://source/<existing-source-id>`  
`ekta://decision/<existing-adr-id>`  
`ekta://work/<existing-work-id>`

Do not mint an ID merely because an object is visible in a UI. New ID prefixes require an accepted namespace decision and registry update.

## 3. Addressing rules

- IDs are immutable, globally unique within their declared namespace, and never recycled.
- Filenames are human-readable locators, not identity authority by themselves.
- Aliases resolve to canonical IDs through explicit alias records.
- Same name does not imply same entity; same entity in two systems does not justify two canonical EKTA IDs.
- External identifiers retain issuer/scheme context (vendor, standard, repository, model, SKU).
- Revision is mandatory for reproducible citations and execution evidence.
- A moved file requires a compatibility redirect/crosswalk and migration record; do not silently break old links.
- Unresolved references remain visible with reason and owner.

## 4. Knowledge forest and graph

The **forest** is the navigational hierarchy; the **graph** is the cross-cutting semantic network.

Forest axes:
- engineering territory;
- operational domain;
- system layer;
- knowledge type;
- product/platform;
- project/workstream;
- lifecycle and maturity;
- source/evidence family.

These axes are orthogonal. Do not force a concept into one exclusive folder when it belongs to multiple domains. The canonical record remains singular; multiple tree views are projections.

Graph edges should be typed and contextual. Examples: IS-A, PART-OF, USES, DEPENDS-ON, IMPLEMENTS, EXTENDS, CONSTRAINS, VERIFIED-BY, SUPPORTED-BY, DERIVED-FROM, SUPERSEDES, CONFLICTS-WITH, ALTERNATIVE-TO, and APPLIES-TO. Reuse the existing relation registry; add predicates only through governance.

Each edge should carry provenance, status, applicable version/context, and evidence. A label-only link is not a verified semantic relation.

## 5. Navigation experience

The user should be able to move through:
- **Tree:** drill down by one selected classification axis.
- **Forest:** compare parallel views by territory, domain, layer, project, or lifecycle.
- **Graph:** traverse typed relations and inspect why each edge exists.
- **Map:** inspect architecture boundaries, dependencies, data flow, lifecycle, ownership, and deployment.
- **Timeline:** see source revisions, decisions, tests, releases, supersessions, and changes.
- **Route:** follow a guided path from question to evidence, decision, implementation, and verification.

Every view must support breadcrumbs, backtracking, stable links, keyboard access, Persian/English labels, and exportable references.

## 6. Search contract

Search should accept:
- exact phrase and canonical ID;
- aliases, Persian/English names, abbreviations, and identifiers;
- filters for territory/domain/layer/type/status/maturity/version/source;
- relation queries such as “depends on”, “verified by”, “conflicts with”;
- project/workstream and artifact filters.

Results must show:
- why the result matched;
- canonical/staged/derived/historical status;
- owning record and immutable revision;
- source/evidence quality and confidence where defined;
- indexed coverage and known exclusions;
- next useful navigation links.

The current product documentation describes lexical search over selected indexed content. Semantic search, repository-wide full-text coverage, external web-scale search, and complete graph coverage must remain clearly labeled as future or partial until tested.

## 7. Guided routes

Default learning route:
`Question → Discovery → Sources → Candidate Claim → Canonical Concept → Typed Relations → Review → Decision → Playbook → Task → Test → Evidence → Learning`

Hardware route:
`Requirement → Component/Device → Datasheet/Source → Design → Simulation → Build → Bench Procedure → Measurement → Verification → Revision`

Software route:
`Requirement → Architecture → ADR → Issue/Task → Code Revision → CI → Review → Release → Runtime Observation`

Research route:
`Question → Literature Search → Source Register → Method → Data/Model → Reproduction → Independent Review → Claim Status`

Routes are templates. They do not imply that every subsystem currently implements each step.

## 8. Comparison contract

Comparisons must align:
- entity identity and version;
- scope and assumptions;
- criteria and units;
- evidence source and date;
- uncertainty and confidence;
- cost/performance/energy/reliability/security;
- dependencies and operational constraints;
- maturity and implementation status.

Do not rank unlike objects without a normalization method. Missing values remain “unknown”, not zero. A comparison result should preserve raw measurements and the normalization formula.

## 9. Integrity and navigation quality metrics

Track:
- duplicate canonical IDs;
- unresolved references;
- orphan concepts and orphan source/evidence records;
- untyped edges;
- stale external links;
- records without provenance;
- broken local links;
- records unreachable from a navigation entry point;
- ambiguous aliases;
- search zero-result and false-positive rates;
- graph coverage by record family and relation type.

The existing deterministic identifier/reference audit is a baseline; expand it without weakening its strict mode.
