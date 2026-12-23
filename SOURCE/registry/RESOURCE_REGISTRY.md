# EKTA Unified Resource Registry

**Registry ID:** `ekta.source.resource-registry`  
**Implementation:** `SOURCE/scripts/resource_registry.py`  
**Projection:** `SOURCE/registry/resource-registry.snapshot.json`  
**Status:** `IMPLEMENTED — CI VALIDATION PASSED`

## Authority and integration model

This is a read-only, derived index. It does not create a competing source registry and does not rewrite domain manifests.

| Authority | Responsibility | Canonical input |
|---|---|---|
| SOURCE catalog | External repositories, frameworks, models, datasets and tool sources | `SOURCE/registry/catalog.json` |
| Design resource atlas | UI kits, component systems, design assets and source references | `resources/design/manifest.json` |
| Office resource atlas | Office applications, template catalogs and template candidates | `resources/office/manifest.json` |
| Acquisition evidence | Downloaded archive identity, SHA-256, size, artifact locator and retention | Acquisition inventory under `resources/acquisitions/` |
| RAKE | Approved HTTP(S) acquisition, resume, content-addressed cache and safe extraction | `SOURCE/scripts/resource_engine.py` |
| EAIR | Cross-domain immutable asset identity and repository-wide asset relations | `registry/asset-intelligence/registry.json` |

The projection is a query surface over these authorities. The original manifest remains authoritative for its own fields. The projection must be regenerated after an input changes.

## Indexed dimensions

Each record exposes:
- Stable projection key and source authority.
- Resource name, category, source URL and repository identity.
- Declared license text, declaration status, and a separate evidence-backed `license_reviewed` flag. A license string alone never counts as legal review.
- Version or branch/revision where supplied.
- Acquisition mode/state, offline state and review state where the source authority provides them.
- Archive size, SHA-256, Actions artifact ID/run ID and expiry when an acquisition inventory proves those values.
- Source manifest path for traceability.

Exact normalized HTTP(S) URL collisions are reported in `duplicate_groups`. Records are not deleted or merged automatically. A duplicate group is a review signal, not proof that two assets are interchangeable.

## Acquisition state semantics

- `ACQUIRED_AND_INSPECTED_TEMPORARY`: the archive was downloaded and inspected in a temporary GitHub Actions artifact; it is not yet a durable Release/object-store copy.
- `DURABLE_RELEASE_PUBLISHED`: a versioned GitHub Release contains the measured resource bundle, a provenance manifest and a SHA-256 checksum file. The release asset digest is recorded from GitHub's Release Assets API.
- `SOURCE_AVAILABLE`: use only after a durable archive location has been verified.
- `METADATA_ONLY`: metadata exists; no durable source payload is established.
- `NOT_PERFORMED` / `NOT_EXECUTED`: archive extraction or execution has not occurred.

The six design archives were reacquired in workflow run `50707616536`, with six successful downloads and zero failures. Their measured bundle is durably published at [EKTA Resource Bundle — Run 50707616536](https://github.com/metsam-mastem/EKTA/releases/tag/resources-run-50707616536). The Release contains the ZIP package, `resource-release-manifest.json`, and `SHA256SUMS.txt`. The source Actions artifact remains temporary and expires on `2027-01-04T01:27:53Z`; the Release is the durable copy.

## CLI

From the repository root:

```bash
python SOURCE/scripts/resource_registry.py build
python SOURCE/scripts/resource_registry.py validate SOURCE/registry/resource-registry.snapshot.json
python SOURCE/scripts/resource_registry.py search "shadcn"
python SOURCE/scripts/resource_registry.py search "MIT"
```

Build output defaults to `build/source-resource-registry.json`. The committed snapshot is generated explicitly with:

```bash
python SOURCE/scripts/resource_registry.py build --output SOURCE/registry/resource-registry.snapshot.json
```

The projection is dependency-free and uses Python's standard library. Search is substring-based and deterministic for a fixed snapshot.

## Current reconciliation

- SOURCE catalog: 170 records; the declared `count` field has been corrected to 139.
- Design manifest: 24 assets.
- Office manifest: 3 software entries, 6 template catalogs and 27 template candidates.
- Acquisition inventory: 3 workflow runs retained as history; latest run 50707616536, 6 inspected design archives and a published GitHub Release.
- Expected projection record count: 230, before URL duplicate grouping.
- Acquired design archive payload: 49,244,032 bytes. This is not the outer Actions artifact size. The complete measured bundle is stored in the GitHub Release; its ZIP asset is 95,189,118 bytes.

## Validation and limitations

The validator checks projection schema version, unique record IDs, required identity fields, absolute HTTP(S) URLs and SHA-256 formatting. Unit tests cover acquisition joins, duplicate reporting, search and validation.

A passing registry validation proves structural consistency of the projection only. It does not establish legal license clearance, upstream security, successful execution, runtime compatibility, commercial suitability, or offline readiness. Those require separate evidence and review.

Do not store secrets in source URLs or manifests. Do not execute downloaded source archives. Do not add large binaries to ordinary Git history. Release publication and external object storage are separate lifecycle steps.


## Visual intelligence catalog extension — 2026-12-23

Added 31 visual source, service and dataset records to the canonical SOURCE catalog. The derived snapshot is regenerated in the same change. All new entries remain DISCOVERED / METADATA_ONLY; no source clone, model checkpoint or dataset payload was downloaded. See [VIA resource acquisition plan](../../projects/vision-intelligence-agent/RESOURCE_ACQUISITION_PLAN.md) for task mapping, license caveats and acquisition order.
