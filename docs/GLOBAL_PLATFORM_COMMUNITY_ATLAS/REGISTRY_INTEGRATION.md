# GPCA Registry Integration Record

## Current state

The GPCA package is committed to its isolated feature branch. The central Atlas Registry has not been modified.

## Conflict control

At package creation time, open PR #345 (Software Intelligence Atlas v0.1) also changes registry/atlases.json. Open PR #347 introduces the Asset Intelligence Registry in a separate path. To avoid competing edits to shared registry files, GPCA does not modify registry/atlases.json or registry/relations.json in this change set.

## Required follow-up

After PR #345 is resolved and the default branch is re-read:
1. Reconcile the current Atlas Registry and schema.
2. Allocate the next unique EKTA-ATL-xxxxxx identifier; do not assume an identifier from a stale snapshot.
3. Add GPCA with lifecycle DOCUMENTED and truthful maturity fields.
4. Add only resolvable, typed relations supported by repository evidence.
5. Update Atlas of Atlases navigation and run its validators.
6. Rebase this branch and inspect the complete diff.

## Merge policy

No PR is created by this package while shared-registry reconciliation is pending. No existing PR is approved, closed or merged by this operation. Merge requires explicit owner authorization under AGENTS.md.
