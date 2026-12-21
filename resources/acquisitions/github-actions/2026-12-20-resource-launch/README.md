# GitHub Actions Resource Acquisition — 2026-12-20

## Scope

This record indexes the resource payload produced by the existing `resource-launch.yml` workflow. It does not duplicate the design or office manifests.

- Workflow run: [#50685076443](https://github.com/metsam-mastem/EKTA/actions/runs/50685076443)
- Artifact: `ekta-resource-launch` (ID `17389927388`)
- Artifact size: 95,216,616 bytes
- Artifact SHA-256: `c6952e70b38fa4b25eb6c813ee415bf1013792dcf1fbb70e7af35c4b434a420f`
- Expiration: 2027-01-03 23:22:18 UTC
- Result: PASS — 6 design archives downloaded, 0 failures; office layer downloaded 0 binaries and retained 30 catalog-only entries.

## Downloaded archives

| Resource | Source repository | Archive bytes | Entries | License |
|---|---|---:|---:|---|
| shadcn-admin | satnaing/shadcn-admin | 1,326,868 | 266 | MIT |
| shadcnstore-dashboard | shadcnstore/shadcn-dashboard-landing-template | 563,663 | 335 | MIT |
| gentelella | ColorlibHQ/gentelella | 18,648,527 | 240 | MIT |
| shadcn-ui | shadcn-ui/ui | 25,879,525 | 6,580 | MIT |
| tremor | tremorlabs/tremor | 1,204,589 | 198 | MIT |
| radix-primitives | radix-ui/primitives | 1,620,860 | 808 | MIT |

Total downloaded payload: **49,244,032 bytes**. The design bundle itself is 47,584,208 bytes. The combined resource-launch ZIP is 95,185,335 bytes before outer ZIP metadata.

## Integrity and handling

The workflow report records SHA-256 for each downloaded archive and confirms a license/notice file is present in each ZIP. The outer artifact was downloaded and inspected, including its nested archive listing. Downloaded source archives were not extracted or executed.

Full machine-readable provenance, sizes, SHA-256 values and archive metadata are in [inventory.json](./inventory.json).

## Storage decision

The existing `resources/design/manifest.json` explicitly sets `download_profile.store_binary_in_git` to `false`. This acquisition index therefore keeps the binary payload in the GitHub Actions artifact and records its exact identity here, rather than silently overriding the repository's binary-storage policy or bloating Git history. The Actions artifact is temporary and expires on the date above; long-term binary retention requires an approved non-Git asset store or an explicit policy change.

## Existing canonical manifests

- `resources/design/manifest.json` — design resource selection, license and download policy.
- `resources/office/manifest.json` — office software and template catalog; entries in this run were catalog-only, not downloaded files.
