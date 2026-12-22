# Git Remote Connectivity — EKTA

- Module: `EKTA-CORE-GIT-REMOTE`
- Version: 0.1.0
- Runtime: Git CLI + Python 3.11+ standard library
- Target: Termux, Linux, macOS, Windows environments with Git installed
- Default policy: inspect-only; configuration is dry-run; fetch and push require explicit `--apply`
- Credentials: delegated to OpenSSH or Git credential helpers; never pass tokens in URLs or command arguments.

## 1. Purpose and boundary

This module manages a local repository's named Git remotes and provides guarded fetch/push operations. It does not provision GitHub credentials, create GitHub repositories, change branch protection, merge pull requests, or synchronize working trees automatically. Git transport remains the responsibility of Git itself.

Supported canonical GitHub URL forms:

- SSH: `git@github.com:OWNER/REPOSITORY.git`
- HTTPS: `https://github.com/OWNER/REPOSITORY` (optional `.git` suffix)

The URL validator intentionally rejects embedded credentials, arbitrary hosts, query strings, and fragments.

## 2. Install

### Termux

```bash
pkg update
pkg install git openssh python
```

If GitHub CLI is also needed for adjacent repository operations:

```bash
pkg install gh
gh auth login
gh auth status
```

The remote manager itself does not require `gh`. GitHub CLI authentication and SSH authentication are separate mechanisms.

### Linux / macOS

Install Git, OpenSSH, and Python 3.11 or later using the operating system's package manager. On Windows, install Git for Windows and Python 3.11+.

## 3. SSH authentication (recommended)

Create a dedicated Ed25519 key only if an appropriate key does not already exist:

```bash
ssh-keygen -t ed25519 -C "github-device-key"
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
cat ~/.ssh/id_ed25519.pub
```

Add only the public key at GitHub → Settings → SSH and GPG keys. Keep the private key outside the repository and never upload it to issues, logs, or chat.

Verify:

```bash
ssh -T git@github.com
```

If outbound TCP/22 is blocked, configure GitHub's documented SSH-over-443 endpoint in `~/.ssh/config`:

```sshconfig
Host github.com
  HostName ssh.github.com
  Port 443
  User git
  IdentityFile ~/.ssh/id_ed25519
  IdentitiesOnly yes
```

Then repeat the SSH test. Do not disable host-key verification.

## 4. HTTPS authentication

Use Git Credential Manager or an OS credential helper where supported. If a token is required, use GitHub's supported credential prompt/manager flow and grant the minimum repository permissions. Never place a PAT in a remote URL, shell command, script, or committed configuration.

## 5. Inspect current state

From any existing clone:

```bash
python tools/git-remote/remote_manager.py --repo . inspect
git remote -v
git branch -vv
git status --short --branch
```

The manager reports the canonical working-tree root, current branch, fetch/push URLs, and short status. It does not print credentials.

## 6. Configure origin

SSH (recommended):

```bash
python tools/git-remote/remote_manager.py configure \
  --repo . --name origin \
  --url git@github.com:metsam-mastem/EKTA.git
```

The first run is a dry-run. Review the target, then add `--apply`:

```bash
python tools/git-remote/remote_manager.py configure \
  --repo . --name origin \
  --url git@github.com:metsam-mastem/EKTA.git --apply
```

For HTTPS, replace the URL with `https://github.com/metsam-mastem/EKTA.git`. Existing remotes are updated only when `--apply` is present. A matching URL is reported as unchanged.

## 7. Fetch and publish

Fetch is dry-run unless explicitly applied:

```bash
python tools/git-remote/remote_manager.py fetch --repo . --remote origin
python tools/git-remote/remote_manager.py fetch --repo . --remote origin --prune --apply
```

Prune removes stale remote-tracking references; use it only when that cleanup is intended.

Push is always blocked unless `--apply` is supplied:

```bash
git status --short --branch
git log --oneline --decorate -5
python tools/git-remote/remote_manager.py push --repo . --remote origin --set-upstream
python tools/git-remote/remote_manager.py push --repo . --remote origin --set-upstream --apply
```

The manager pushes the current branch unless `--branch` is specified. Detached HEAD requires an explicit branch. It does not force-push and does not perform an implicit pull/rebase/merge.

## 8. Multiple remotes

Use descriptive names and inspect before each operation:

```bash
python tools/git-remote/remote_manager.py configure --repo . --name backup \
  --url https://github.com/OWNER/REPOSITORY.git --apply
git remote -v
```

Typical conventions: `origin` for the canonical repository, `upstream` for the source of a fork, and `backup` for a separately governed backup. A remote named `backup` is not a backup until refs, LFS objects, metadata, and restoration are independently verified.

## 9. Operational safety

- Run `inspect` before configuration, fetch, or push.
- Review the branch and working-tree status before publishing.
- Never use force-push as routine conflict handling.
- Never store private keys, PATs, or credential-helper databases in EKTA.
- Do not infer local-device connectivity from GitHub API access in ChatGPT.
- This module does not alter GitHub settings or Termux configuration automatically.
- Keep independent backups and test restore before any repository migration or archival.

## 10. Verification and acceptance

Run the focused suite from the repository root:

```bash
python -m unittest discover -s tests/git_remote -v
```

The existing Git Ecosystem workflow `.github/workflows/ekta-git-ecosystem.yml` runs this suite on changes to this module.

| Check | Current evidence |
|---|---|
| Source and tests committed to feature branch | IMPLEMENTED |
| Automated test workflow defined | IMPLEMENTED |
| Unit/integration tests executed in this chat | NOT RUN — no local clone/runtime execution available |
| SSH authentication from user's Termux device | NOT RUN — device not accessible from this session |
| HTTPS credential-helper authentication | NOT RUN |
| Real EKTA fetch/push | NOT RUN |
| GitHub Actions result | PASS — run #102 / validation workflow completed successfully; 8 remote tests and 18 existing ecosystem tests passed |

A GitHub API connection is not evidence that the user's Termux SSH key or local Git remote is configured. Device-level checks must be performed on the device.
