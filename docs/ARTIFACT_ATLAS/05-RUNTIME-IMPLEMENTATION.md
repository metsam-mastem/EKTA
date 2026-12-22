# AEDS Runtime Implementation — Source Delivery v0.2 Candidate

**System:** `EKTA-AEDS`  
**Implementation slice:** `AEDS-SOURCE-DELIVERY-001`  
**Status:** `IMPLEMENTED_UNVALIDATED`  
**Scope:** local source-directory packaging and evidence-backed delivery verification.

## 1. Purpose

This slice connects the existing HyperCompress archive engine to the existing EKTA Delivery Control Plane. It creates one source archive, inventories the archive in the canonical delivery manifest, verifies the archive's embedded file manifest, and verifies the outer delivery inventory.

It is deliberately a vertical slice, not a claim that all AEDS formats or adapters are implemented.

## 2. Authority and reuse

| Concern | Existing authority |
|---|---|
| Source history and immutable revision | Git |
| Archive format, compression and extraction integrity | HyperCompress |
| Delivery ID, manifest, lifecycle and SHA-256 inventory | Delivery Control Plane |
| AEDS request-to-package coordination | `tools/ekta_aeds.py` |

No second delivery schema, package manager, compression engine, or global artifact registry is introduced.

## 3. CLI

Build a source delivery:

```bash
python tools/ekta_aeds.py source-bundle \
  --source ./path/to/source \
  --output ./dist/my-delivery \
  --delivery-id EKTA-AEDS-EXAMPLE-001 \
  --name "Example Source Bundle" \
  --version 0.1.0 \
  --source-revision <7-to-64-character-git-commit> \
  --engine gzip
```

Verify an existing delivery:

```bash
python tools/ekta_aeds.py verify \
  --root ./dist/my-delivery \
  --manifest ./dist/my-delivery/delivery.json
```

Supported archive engines are `gzip`, `bzip2` and `xz`, delegated to HyperCompress.

## 4. Output contract

The delivery directory contains:

- `<safe-name>-<safe-version>.ekpak` — HyperCompress source archive.
- `delivery.json` — canonical Delivery Control Plane manifest.

The manifest inventories the archive itself. Its validation records are set to `PASS` only after the outer inventory verifier and inner archive verifier have executed successfully against the staged package. The final manifest is then verified again before the staged directory is moved into the requested output path.

## 5. Safety and failure behavior

- Source files are packaged as data; AEDS does not execute them.
- Symbolic links in the source tree and symbolic-link source/output roots are rejected.
- Source and output paths must not overlap.
- A non-empty output directory is rejected without modifying its contents.
- Package construction occurs in a temporary sibling directory; incomplete staging is removed on failure.
- The delivery manifest must reside inside the delivery root during verification.
- Archive integrity and outer delivery inventory are verified independently.
- License and redistribution defaults remain `UNKNOWN`; this slice does not publish or redistribute the package.

## 6. Explicit exclusions

The following remain outside this slice and must not be inferred from its presence:

- singleton HTML, static web or PWA export;
- portable launchers or application installers;
- APK/AAB, EXE/MSI, DEB/RPM or macOS package generation;
- signing, SBOM, vulnerability attestation or durable publication;
- installation, update, uninstall, rollback or offline cold-install;
- CAD, PCB, media, model or dataset-specific builders.

Each requires its own adapter, dependencies, tests and target evidence.

## 7. Validation

Focused test command:

```bash
python -m unittest discover -s tests -p 'test_aeds.py' -v
```

Full repository unit suite:

```bash
python -m unittest discover -s tests -v
```

Acceptance cases cover successful source delivery, non-empty output preservation, source/output symlink rejection, manifest containment and archive tampering.

**Current evidence state:** implementation files and tests are committed to the feature branch. Exact-head GitHub Actions validation is pending; no PASS claim is made until the run completes successfully.
