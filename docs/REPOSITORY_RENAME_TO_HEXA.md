# Repository Identity Migration — EKTA to HEXA

**Proposed new repository name:** `HEXA`  
**Current repository:** `metsam-mastem/EKTA`  
**Owner:** `metsam-mastem`  
**Target availability check:** `metsam-mastem/HEXA` returned HTTP 404 at the 2026-12-24 audit.  
**Status:** PREPARED / RENAME NOT EXECUTED

## 1. Preconditions and evidence

- GitHub repository metadata reports administrative permission for the connected GitHub integration.
- The current connector exposes repository reads, content changes and PR operations, but does not expose a repository metadata PATCH/update action.
- GitHub REST supports `PATCH /repos/{owner}/{repo}` with the new `name`; fine-grained tokens require repository Administration: write.
- The TinyFish GitHub browser sign-in setup has been initiated; repository settings automation must wait until the user completes the visible GitHub sign-in card.
- Search for self-hosted GitHub Actions references matching `uses: metsam-mastem/EKTA@` returned zero matches.
- Existing clone instructions and internal links still refer to `metsam-mastem/EKTA`; they need a controlled text-reference migration after the metadata rename.

## 2. Rename behavior and constraints

GitHub redirects normal repository web URLs and Git clone/fetch/push requests after a rename. GitHub Pages project-site URLs are not automatically redirected. Calls to Actions hosted by a renamed repository do not follow the redirect and can fail. The repository's current workflow scan found no self-referencing `uses: owner/repo@ref` entries.

Do not create a new repository named `EKTA` after the rename: reusing the old name can disable the old-name redirect.

Official references:
- [GitHub REST — Update a repository](https://docs.github.com/en/rest/repos/repos#update-a-repository)
- [GitHub Docs — Renaming a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository)

## 3. Execution sequence

1. Complete exact-head CI for HEXA PR #478.
2. Preserve the current branch and all existing PR/issue history.
3. Rename the repository metadata from `EKTA` to `HEXA` using GitHub Settings or the REST API.
4. Verify `https://github.com/metsam-mastem/HEXA`, default branch, branch list, open PR #478, Actions and release assets.
5. Update the local clone's `origin` remote using the existing guarded remote manager.
6. Run a dry-run text-reference inventory, then update canonical repository URLs in README, installation guides, scripts, manifests and documentation.
7. Re-run the full CI suite after identity migration.
8. Preserve the old-name redirect; do not create a replacement repository under `EKTA`.

## 4. Repository metadata operation

The documented REST operation is:

```bash
gh api -X PATCH repos/metsam-mastem/EKTA -f name=HEXA
```

This requires an authenticated GitHub identity with repository Administration: write. It must not be run with an unreviewed token or a public workflow token whose permission scope is unknown.

## 5. Local clone remote update

After the remote rename, update the local checkout:

```bash
python tools/git-remote/remote_manager.py configure \
  --repo . \
  --name origin \
  --url git@github.com:metsam-mastem/HEXA.git
```

Review the dry-run output first, then append `--apply`. The existing manager validates canonical GitHub URLs and never embeds credentials.

## 6. Canonical reference migration

After the metadata rename, use the new tracked-text migrator to find and update exact repository identity references without changing ordinary product names such as EKTA:

```bash
python tools/git-remote/identity_migrator.py --root . --exclude docs/REPOSITORY_RENAME_TO_HEXA.md
python tools/git-remote/identity_migrator.py --root . --exclude docs/REPOSITORY_RENAME_TO_HEXA.md --apply
```

The first command is dry-run. The apply mode requires a clean working tree by default, skips binary files and symlinks, and rewrites only the exact `metsam-mastem/EKTA` reference. Review the report before applying. The existing remote manager separately updates `origin`.

## 7. Deletion and repository pruning

The rename operation does not require deleting source paths. The current repository contains extensive existing modules, generated inventories, active projects and open PRs. HEXA now reuses many of these capabilities. Pruning must be a separate, evidence-based change after the dependency graph and canonical subsystem ownership are complete. No existing source paths are deleted by this migration plan.

## 7. Acceptance

| Check | Expected |
|---|---|
| New repository name | `metsam-mastem/HEXA` |
| Old-name redirect | Preserved |
| Default branch | `main` |
| Existing PR/issue history | Preserved |
| Self-referencing Actions calls | 0 or all updated |
| Local origin URL | New HEXA URL |
| README/install/script references | Updated and searched |
| Pages site URLs | Verified separately |
| Post-rename CI | PASS |
