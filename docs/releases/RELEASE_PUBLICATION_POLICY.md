# Release and Artifact Publication Policy

## Release classes

| Class | Purpose | Publication mechanism |
|---|---|---|
| Product release | Installable or distributable JARYAN OS / EKTA product version | Explicit versioned release, using Semantic Versioning |
| Resource snapshot | Immutable Office + Design acquisition output | Manually selected successful Resource Launch run |
| Execution record | Workflow logs, run metadata, validation reports | GitHub Actions run and retained workflow artifact |

## Resource acquisition

The `EKTA Office + Design Resource Launch` workflow only acquires, validates, packages, and uploads an Actions artifact. It must not create GitHub Releases.

Artifacts are retained for 90 days to allow deliberate selection for publication. Missing expected output files fail the workflow.

## Resource snapshot publication

The `EKTA Resource Release Publisher` workflow is manual-only. An operator must provide the numeric run ID of a successful `EKTA Office + Design Resource Launch` execution.

Before publication, the workflow verifies:
- The run belongs to this repository.
- The source workflow name and path match the Resource Launch workflow.
- The source run completed successfully.
- The expected artifact files exist and are non-empty.
- The packaged ZIP passes integrity testing.
- A SHA-256 checksum and machine-readable manifest are generated.

Resource snapshots use the `resources-run-<run-id>` tag namespace and are created with `--latest=false`. They are not product releases and must not displace the latest product release.

Existing tags and assets are immutable: a publication attempt never overwrites an existing release.

## Product versioning

Product releases must use a separate Semantic Versioning namespace, for example `v0.1.0`, `v0.2.0`, and `v1.0.0`. A product release requires a reviewed, tested, distributable product artifact and release notes describing compatibility, installation, and changes.

## Legacy resource snapshots

Existing `resources-run-*` releases are retained during migration. Do not delete or rewrite them until their embedded manifests, checksums, and archive contents have been compared and a retention decision has been recorded.
