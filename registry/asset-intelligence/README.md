# EKTA Asset Intelligence Registry (EAIR)

**Registry ID:** `EKTA-REG-EAIR-0001`  
**Version:** 1.0.0  
**Status:** `PROPOSED_BASELINE`  
**Scope:** Repository-wide, cross-domain, append-compatible asset identity, discovery, classification, provenance, lifecycle, and change traceability.

## Purpose

EAIR is the canonical index for discoverable assets in EKTA. It provides stable identifiers and normalized metadata so that people, automation, and AI agents can find, classify, relate, evaluate, reuse, and commercialize repository assets without treating folder names or prose labels as identity.

EAIR is an index and control plane, not a replacement for source files, domain registries, Git history, issue/PR records, or test evidence. The asset record points to authoritative artifacts; it must not silently duplicate them.

## Registry components

- `registry.json`: canonical registry definition, namespaces, asset classes, lifecycle and classification axes.
- `schemas/asset-record.schema.json`: machine validation contract for asset records.
- `schemas/change-event.schema.json`: normalized repository event contract.
- `schemas/change-manifest.schema.json`: model/agent-authored change declaration contract.
- `AGENT_REGISTRATION_PROTOCOL.md`: mandatory instructions for AI and automation contributors.
- `CHANGE_LEDGER_PROTOCOL.md`: event capture, attribution, evidence, and audit limits.
- `CHANGE_MANIFEST_TEMPLATE.yml`: contributor-supplied change manifest template.
- `.ekta/change-ledger/events/YYYY/MM/DD/*.json`: append-only automation-generated event snapshots, when GitHub Actions permissions permit.

## Asset classes

| Code | Class | Examples |
|---|---|---|
| `KNW` | Knowledge and content | concept, book, chapter, article, course, dataset documentation |
| `SRC` | External source | repository, library, framework, model, dataset, standard, paper |
| `SWE` | Software implementation | application, package, service, module, API, CLI, runtime |
| `TLS` | Tool and workflow | tool, worker, pipeline, automation, orchestration workflow |
| `ENG` | Engineering artifact | schematic, PCB, CAD, BOM, simulation, prototype, test fixture |
| `PRD` | Product and commercial asset | product, service offer, reusable package, business opportunity |
| `GOV` | Governance and quality | policy, schema, taxonomy, test suite, evidence record, ADR |
| `MED` | Media and creative asset | image, audio, video, animation, 3D scene, font, design system |

## Identity and record rules

1. Every registered asset receives one immutable `asset_id`; preferred format: `EKTA-{CLASS}-{DOMAIN}-{NNNNNN}`.
2. IDs are never recycled. A rename or move does not change identity. A materially different asset receives a new ID and may link to its predecessor.
3. `path` is a locator, not an identifier. Use repository-relative paths and include `git_ref` or commit SHA for reproducibility.
4. Every record has a lifecycle `status`, an evidence-based `verification_status`, a provenance section, and a `last_verified_commit`.
5. Unknown values remain `UNKNOWN`; never infer implementation, execution, license, download, or test success from a directory name or README alone.
6. Existing taxonomies remain authoritative for their own dimensions. EAIR adds a cross-domain identity layer; it must not create competing domain taxonomies.
7. Records are additive. Corrections preserve history through a new revision or change event; do not erase provenance.

## Discovery parameters

EAIR is intended to expose queryable parameters: asset class, domain, capability, input/output, interfaces, runtime, platform, deployment mode, dependencies, license, offline readiness, maturity, evidence, owner/maintainer, security boundary, reuse potential, content potential, commercialization potential, cost profile, and related assets.

A parameter may be `UNKNOWN`, `NOT_APPLICABLE`, or evidence-backed. Missing metadata is not a negative claim.

## Change traceability model

Git provides the authoritative history of committed file changes. GitHub Actions can record supported push, pull-request, issue, release, and workflow events in the repository. AI agents must additionally submit a change manifest that identifies the model/tool, task, files, decisions, tests, evidence, and limitations.

The system cannot observe repository page visits, clones, fetches, reads, local edits before commit, or the identity of an anonymous local model unless the actor or agent explicitly reports them. These limitations are mandatory and must not be hidden.

## Current baseline

The first repository audit identified 1,779 blobs and 313 tree entries in the retrieved recursive tree snapshot. These are snapshot counts, not a live counter. The existing `SOURCE/registry/catalog.json` declares `count=56` while containing 139 resource records; treat the declared count as a data-quality deviation until reconciled.

## Validation

- Validate all JSON records against the schemas.
- Verify each repository path and pinned Git ref.
- Confirm claims with tests, CI runs, source metadata, or reproducible inspection.
- Keep `DISCOVERED`, `DOCUMENTED`, `IMPLEMENTED`, `TESTED`, and `RELEASED` distinct.
- A `PASS` requires recorded evidence; otherwise use `NOT_RUN`, `BLOCKED`, or `UNKNOWN`.

## Change control

This initial implementation is introduced on a feature branch. It does not merge itself into `main`, change branch protection, enable repository settings, or deploy external services. Review and merge remain explicit maintainer decisions.
