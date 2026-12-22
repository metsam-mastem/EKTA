# EKTA Backup Tooling

Two local scripts are provided:

- `tools/git-ecosystem/backup_repositories.sh`
- `tools/git-ecosystem/verify_backup.sh`

## Environment

Install Git, Git LFS, GitHub CLI (`gh`), jq and sha256sum. Authenticate with an account that can read every repository and metadata endpoint. For private repositories, the token must have appropriate read access. Never put tokens in the command line, repository, or backup log.

## Run

```bash
gh auth login
bash tools/git-ecosystem/backup_repositories.sh metsam-mastem /path/to/encrypted/backup
bash tools/git-ecosystem/verify_backup.sh /path/to/encrypted/backup
```

Run a second copy to a physically separate encrypted drive. Keep the backup private; the inventory includes the private Dev-Factory- repository.

## What the scripts do

- Discover repositories visible to the owner account.
- Create Git mirrors.
- Fetch all Git LFS objects.
- Create Git bundles from all refs.
- Run Git fsck.
- Export selected GitHub metadata and collaboration endpoints.
- Export PR reviews and comments.
- Write SHA-256 manifests.
- Verify checksums, Git objects and bundle restore.

## Limitations requiring manual review

- GitHub Actions artifacts may expire; download important artifacts separately.
- Discussions, project boards, wiki, webhooks, branch protection, environments, rulesets and package registries may require additional exports or endpoint-specific permissions.
- Secret values are intentionally not exported; recreate them securely from an independent secret manager.
- Submodule repositories must each be backed up and verified.
- Git LFS fetch warnings must be resolved; a successful Git mirror alone does not prove LFS completeness.
- A successful script run does not automatically authorize archive or deletion.

## Restore gate

For every repository, record backup path, timestamp, repository ID, branch/tag counts, LFS result, metadata export status, checksum result and a successful isolated restore test. Do not archive until all required evidence is complete.
