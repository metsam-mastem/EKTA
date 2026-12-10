# UAPGE — Pack Specification

**Document ID:** EKTA-SPEC-UAPGE-PACK-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Pack definition

A UAPGE Pack is a versioned, inspectable unit with a manifest and a declared payload. Pack types include application templates, modules, assets, runtimes, build adapters and installer definitions. A pack is not automatically executable and is not necessarily a native installer.

## 2. Required package layout

```text
pack-root/
├── pack.json
├── README.md
├── LICENSE
├── provenance/
│   ├── SOURCES.yml
│   └── CHECKSUMS.sha256
├── payload/
│   ├── templates/
│   ├── modules/
│   ├── assets/
│   └── config/
├── tests/
└── docs/
```

Only directories relevant to the declared pack type need to be present. Executable hooks are not permitted in the initial pack profile.

## 3. Manifest contract

The canonical machine contract is `schemas/uapge-pack.schema.json`. A manifest declares:
- `pack_id`: stable reverse-DNS-style identifier.
- `version`: semantic version.
- `pack_type`: controlled pack category.
- `platforms`, `architectures`, `input_kinds` and `output_kinds`.
- `capabilities` and `requirements`.
- `dependencies` with version constraints.
- `payload_root` and entry points.
- `license`, `sources`, checksums and provenance.
- `security` declaration; executable hooks and network access default to false.

## 4. Dependency and composition rules

- Resolve dependencies by exact identity and declared version constraints.
- Reject dependency cycles unless a future contract explicitly supports a safe cycle model.
- Detect conflicting files, identifiers, permissions, native capabilities and incompatible licenses before composition.
- Generate a composition plan before writing files.
- Never silently replace an existing file; require a conflict policy and approval.
- Pin resolved pack versions and content hashes in the build record.

## 5. Pack lifecycle

`DRAFT → VALIDATED → REVIEWED → AVAILABLE`

Revocation or deprecation preserves historical identity and provenance. Public availability does not imply redistribution rights. EKTA's repository license remains undecided; every external component requires its own license review.
