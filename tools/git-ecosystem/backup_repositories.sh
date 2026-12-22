#!/usr/bin/env bash
set -Eeuo pipefail

# EKTA Git Ecosystem backup runner.
# Requirements: git, git-lfs, gh, jq, sha256sum, tar (optional).
# Run: ./tools/git-ecosystem/backup_repositories.sh [owner] [output-dir]
# This creates a local backup. It does not archive or delete any GitHub repository.

OWNER="${1:-metsam-mastem}"
OUT="${2:-$PWD/ekta-github-backup-$(date -u +%Y%m%dT%H%M%SZ)}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"

command -v git >/dev/null
command -v gh >/dev/null
command -v jq >/dev/null
command -v sha256sum >/dev/null
git lfs version >/dev/null 2>&1 || { echo "git-lfs is required" >&2; exit 2; }
gh auth status >/dev/null
gh auth setup-git

echo "Backup root: $OUT"
gh api --paginate "/users/$OWNER/repos?per_page=100&type=all" > "$OUT/repositories-pages.json"
jq -s 'add' "$OUT/repositories-pages.json" > "$OUT/repositories.json"

jq -r '.[] | [.full_name, .visibility, .default_branch, (.archived|tostring)] | @tsv' "$OUT/repositories.json" |
while IFS=$'\t' read -r FULL_NAME VISIBILITY DEFAULT_BRANCH ARCHIVED; do
  SAFE="${FULL_NAME//\//__}"
  DEST="$OUT/$SAFE"
  mkdir -p "$DEST"

  echo "==> $FULL_NAME"
  if git clone --mirror "https://github.com/$FULL_NAME.git" "$DEST/repo.git"; then
    git -C "$DEST/repo.git" lfs fetch --all || echo "WARN: LFS fetch failed for $FULL_NAME" | tee "$DEST/LFS-WARNING.txt"
    git -C "$DEST/repo.git" bundle create "$DEST/repository.bundle" --all
    git -C "$DEST/repo.git" fsck --full > "$DEST/git-fsck.txt" 2>&1
  else
    echo "ERROR: mirror clone failed for $FULL_NAME" | tee "$DEST/BACKUP-ERROR.txt"
    continue
  fi

  # Export non-Git metadata. These endpoints are read-only and do not export secret values.
  for SPEC in \
    "repository:" \
    "branches?per_page=100" \
    "tags?per_page=100" \
    "issues?state=all&per_page=100" \
    "pulls?state=all&per_page=100" \
    "releases?per_page=100" \
    "actions/workflows?per_page=100" \
    "labels?per_page=100" \
    "milestones?state=all&per_page=100" \
    "deployments?per_page=100" \
    "rulesets?per_page=100"; do
    KEY="${SPEC%%\?*}"
    KEY="${KEY//\//_}"
    if [[ "$SPEC" == "repository:" ]]; then
      gh api "repos/$FULL_NAME" > "$DEST/repository.json" || echo "WARN repository metadata export failed" >> "$DEST/EXPORT-WARNINGS.txt"
    else
      gh api --paginate "repos/$FULL_NAME/$SPEC" > "$DEST/$KEY-pages.json" || echo "WARN $SPEC export failed" >> "$DEST/EXPORT-WARNINGS.txt"
    fi
  done

  # Review and PR comments are exported separately from the PR list.
  mkdir -p "$DEST/pull-request-details"
  jq -r '.[].number // empty' "$DEST/pulls-pages.json" 2>/dev/null | while read -r N; do
    mkdir -p "$DEST/pull-request-details/$N"
    gh api --paginate "repos/$FULL_NAME/pulls/$N/reviews?per_page=100" > "$DEST/pull-request-details/$N/reviews.json" || true
    gh api --paginate "repos/$FULL_NAME/pulls/$N/comments?per_page=100" > "$DEST/pull-request-details/$N/review-comments.json" || true
    gh api --paginate "repos/$FULL_NAME/issues/$N/comments?per_page=100" > "$DEST/pull-request-details/$N/issue-comments.json" || true
  done

  (
    cd "$DEST"
    find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 -r sha256sum > SHA256SUMS
  )
  printf '%s\t%s\t%s\t%s\n' "$FULL_NAME" "$VISIBILITY" "$DEFAULT_BRANCH" "$ARCHIVED" >> "$OUT/BACKUP-INDEX.tsv"
done

echo "Backup run finished. Review BACKUP-ERROR.txt / EXPORT-WARNINGS.txt and run verify_backup.sh."
echo "No GitHub repository was archived or deleted."
