# EKTA Dirty PR Conflict and Shared-Path Map — 2026-12-20

## Scope and evidence

This report covers the six open PRs for which the GitHub REST API reported `mergeable=false` and `mergeable_state=dirty`:

- #321 EMEW Android engineering workstation — 61 changed paths.
- #326 FontLab build and QA adapters — 23 changed paths.
- #331 Applied Systems Engineering Atlas — 33 changed paths.
- #337 Poetic Engineering — 26 changed paths.
- #338 GitIngest/GitDiagram repository intelligence — 16 changed paths.
- #344 Universal Workbench / UCM integration — 5 changed paths.

Changed filenames were retrieved through the paginated PR-file listing; full PR patches were also fetched. This report identifies shared changed paths among the six PRs. It does not pretend the GitHub API exposes the exact conflict markers or which side should win.

## Shared-path collisions

| Path | PRs | Risk |
|---|---|---|
| `README.md` | #321, #331, #337, #338 | Four independent edits to the repository's root navigation; a naive resolution may drop product/atlas links. |
| `registry/atlases.json` | #331, #337 | Both introduce/update atlas records; canonical registry entries and identifiers must be merged additively. |
| `registry/relations.json` | #331, #337 | Both update relationship edges; preserve existing nodes/edges and validate all endpoints after reconciliation. |

## Important non-overlap observations

- #326 changes the FontLab fixture directory, including `groups.plist` and `kerning.plist`, which were byte-identical in the census. Their semantic roles are distinct; preserve both.
- #338 owns its repository-intelligence document family and workflow, with no changed-path overlap against the other five dirty PRs in this six-PR set.
- #344 has a narrow five-file UWIA integration change; no changed path overlaps the other five dirty PRs in this set.

## Recommended conflict-resolution order

1. **#321 EMEW:** isolate Android project files, then resolve shared root README separately. Preserve Android-native app scope and existing JAF/runtime ownership.
2. **#326 FontLab:** inspect source/build/test changes independently; retain both empty UFO plist files. Re-run FontLab-specific tests after rebasing.
3. **#338 Repository Intelligence:** inspect new repository analysis tooling and docs separately; preserve existing local tool ownership and avoid duplicating the current audit tool.
4. **#331 and #337:** reconcile their shared registries together. Merge atlas entries by stable ID, preserve relation endpoints, check duplicate IDs and references, and run registry/graph validation. Do not select one whole file over the other.
5. **#344 UWIA:** rebase independently after checking canonical owner docs; it has no path collision with the other five in this snapshot.
6. Reconcile all root README changes last, using a link-preserving additive merge.

## Required gates per PR

- Rebase/port against the current `main` SHA and inspect the resulting diff.
- Validate YAML/JSON/Markdown links and all canonical identifiers touched.
- Run the subsystem's own tests plus the repository's exact-head CI.
- Confirm the conflict is resolved in GitHub metadata and compare base/head again.
- Obtain required owner review before merge.

## Non-actions

No conflict was resolved in this pass. No branch was force-pushed, rebased, merged, closed or deleted. The six dirty PRs remain open. A shared path is not by itself proof of a Git conflict; it is a collision risk that must be resolved with the exact branch diff and repository semantics.
