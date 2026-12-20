# Atomic-Z-Customi-Z Integration Record

**Canonical repository:** https://github.com/metsam-mastem/Atomic-Z-Customi-Z  
**Default branch:** `main`  
**Integration state:** source-reference-only  
**License review:** root `LICENSE` file was not found in the inspected path; full license and dependency audit NOT RUN.

## Verified repository profile

The repository README describes an Android-first vehicle customization workbench. The current product runtime is Godot 4 / GDScript. The stated scope includes a 3D motorcycle garage, stock/exploded assembly views, part/material editing, neon/graphic design, persistence and export. The README identifies the canonical BuildDocument and explicitly labels the current geometry as procedural placeholder geometry rather than verified factory CAD or an engineering-validated model.

## EKTA integration boundary

- EKTA owns general engineering knowledge, materials/process references, evidence methods and cross-domain architecture.
- Atomic-Z-Customi-Z retains its own application runtime, BuildDocument contract, assets, release process and product decisions.
- EKTA may reference verified engineering concepts, source records, material properties and test procedures through typed links.
- No vehicle geometry, product assets, application code or BuildDocument data is copied into EKTA by this record.
- No submodule is created until license, asset rights, dependency and update-policy reviews are complete.

## Candidate integration interfaces

1. BuildDocument schema reference and version compatibility record.
2. Material/finish knowledge references linked to EKTA's materials and surface domains.
3. Reproducible Android build evidence and device acceptance records.
4. Optional read-only project status/build adapter.
5. Asset provenance and export manifest crosswalk.

## Verification limits

This record is based on the upstream README and repository visibility. Godot tests, Android exports, APK signing, target-device acceptance and engineering validation were not run as part of this integration record.
