#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="${1:?Usage: verify_backup.sh BACKUP_ROOT}"
[[ -d "$ROOT" ]] || { echo "FAIL: backup root does not exist: $ROOT" >&2; exit 2; }
ROOT="$(cd "$ROOT" && pwd)"

command -v git >/dev/null
command -v jq >/dev/null
command -v sha256sum >/dev/null
git lfs version >/dev/null 2>&1 || { echo "FAIL: git-lfs is required" >&2; exit 2; }

FAIL=0
PARTIAL=0
EXPECTED_COUNT=0
INDEX_COUNT=0

[[ -f "$ROOT/repositories.json" ]] || { echo "FAIL: repositories.json missing"; exit 2; }
[[ -f "$ROOT/BACKUP-INDEX.tsv" ]] || { echo "FAIL: BACKUP-INDEX.tsv missing"; exit 2; }

EXPECTED_COUNT="$(jq 'length' "$ROOT/repositories.json")"
INDEX_COUNT="$(awk 'END { print NR+0 }' "$ROOT/BACKUP-INDEX.tsv")"
if [[ "$EXPECTED_COUNT" -ne "$INDEX_COUNT" ]]; then
  echo "FAIL: repository inventory mismatch (discovered=$EXPECTED_COUNT indexed=$INDEX_COUNT)"
  FAIL=1
fi

# Counts alone are insufficient: reject an index containing the wrong repositories
# even when its number of rows happens to match the inventory.
EXPECTED_NAMES="$(jq -r '.[].full_name' "$ROOT/repositories.json" | LC_ALL=C sort)"
INDEX_NAMES="$(cut -f1 "$ROOT/BACKUP-INDEX.tsv" | LC_ALL=C sort)"
if [[ "$EXPECTED_NAMES" != "$INDEX_NAMES" ]]; then
  echo "FAIL: repository names in backup index do not match the discovered inventory"
  FAIL=1
fi

if find "$ROOT" -name BACKUP-ERROR.txt -type f -print -quit | grep -q .; then
  echo "FAIL: one or more repository mirror operations failed"
  FAIL=1
fi
if find "$ROOT" -name EXPORT-WARNINGS.txt -type f -print -quit | grep -q .; then
  echo "FAIL: one or more metadata export operations reported warnings"
  FAIL=1
fi

while IFS=$'\t' read -r FULL_NAME VISIBILITY DEFAULT_BRANCH ARCHIVED; do
  [[ -n "$FULL_NAME" ]] || continue
  SAFE="${FULL_NAME//\//__}"
  DIR="$ROOT/$SAFE"
  echo "==> Verifying $FULL_NAME"

  if [[ ! -d "$DIR/repo.git" || ! -f "$DIR/repository.bundle" || ! -f "$DIR/SHA256SUMS" ]]; then
    echo "FAIL: required mirror, bundle, or checksum manifest missing for $FULL_NAME"
    FAIL=1
    continue
  fi

  if ! (cd "$DIR" && sha256sum -c SHA256SUMS); then
    echo "FAIL: checksum mismatch in $FULL_NAME"
    FAIL=1
  fi

  if ! git --git-dir="$DIR/repo.git" fsck --full; then
    echo "FAIL: Git object integrity check failed for $FULL_NAME"
    FAIL=1
  fi

  if ! git bundle verify "$DIR/repository.bundle"; then
    echo "FAIL: bundle verification failed for $FULL_NAME"
    FAIL=1
  else
    TMP="$(mktemp -d)"
    if ! git clone --mirror "$DIR/repository.bundle" "$TMP/restore.git"; then
      echo "FAIL: isolated bundle restore failed for $FULL_NAME"
      FAIL=1
    elif ! git --git-dir="$TMP/restore.git" fsck --full; then
      echo "FAIL: restored Git object integrity check failed for $FULL_NAME"
      FAIL=1
    fi
    rm -rf "$TMP"
  fi

  # Verify every LFS pointer reachable from every ref has its corresponding
  # object in the mirror's local LFS object store.
  if ! LFS_LIST="$(git --git-dir="$DIR/repo.git" lfs ls-files --all --long)"; then
    echo "FAIL: unable to enumerate LFS pointers for $FULL_NAME"
    FAIL=1
  else
    while IFS= read -r LFS_LINE; do
      [[ -n "$LFS_LINE" ]] || continue
      OID="${LFS_LINE%% *}"
      if [[ ! "$OID" =~ ^[0-9a-f]{64}$ ]]; then
        echo "FAIL: malformed LFS object identifier for $FULL_NAME: $OID"
        FAIL=1
        continue
      fi
      OBJECT="$DIR/repo.git/lfs/objects/${OID:0:2}/${OID:2:2}/$OID"
      if [[ ! -f "$OBJECT" ]]; then
        echo "FAIL: missing LFS object $OID for $FULL_NAME"
        FAIL=1
      fi
    done <<< "$LFS_LIST"
  fi

  # Validate the metadata files currently exported by backup_repositories.sh.
  for REQUIRED in repository.json branches-pages.json tags-pages.json issues-pages.json pulls-pages.json releases-pages.json actions_workflows-pages.json labels-pages.json milestones-pages.json deployments-pages.json rulesets-pages.json; do
    if [[ ! -f "$DIR/$REQUIRED" ]]; then
      echo "FAIL: metadata export missing: $FULL_NAME/$REQUIRED"
      FAIL=1
    elif ! jq -e . "$DIR/$REQUIRED" >/dev/null 2>&1; then
      echo "FAIL: metadata export is not valid JSON: $FULL_NAME/$REQUIRED"
      FAIL=1
    fi
  done
done < "$ROOT/BACKUP-INDEX.tsv"

echo "Repositories discovered: $EXPECTED_COUNT"
echo "Repositories indexed: $INDEX_COUNT"

# The current exporter does not cover every GitHub data surface (for example
# Discussions, Wiki contents, Packages, Actions artifacts, environments,
# webhooks, and complete permission/configuration state). It therefore cannot
# assert metadata_export_complete=true or authorize repository deletion.
PARTIAL=1

if [[ "$FAIL" -ne 0 ]]; then
  echo "BACKUP VERIFICATION: FAIL"
  exit 1
fi

if [[ "$PARTIAL" -ne 0 ]]; then
  echo "BACKUP VERIFICATION: PARTIAL"
  echo "Git objects, bundles, checksums, available LFS objects and current metadata exports were checked."
  echo "Deletion attestation is NOT eligible: full GitHub metadata coverage and owner approval remain unverified."
  exit 3
fi

echo "BACKUP VERIFICATION: PASS"
