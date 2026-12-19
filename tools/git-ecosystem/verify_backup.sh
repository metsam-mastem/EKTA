#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="${1:?Usage: verify_backup.sh BACKUP_ROOT}"
ROOT="$(cd "$ROOT" && pwd)"
FAIL=0

while IFS= read -r -d '' SUMFILE; do
  DIR="$(dirname "$SUMFILE")"
  echo "==> Verifying $DIR"
  if ! (cd "$DIR" && sha256sum -c SHA256SUMS); then
    echo "FAIL: checksum mismatch in $DIR"
    FAIL=1
  fi
  if [[ -d "$DIR/repo.git" ]]; then
    git --git-dir="$DIR/repo.git" fsck --full || FAIL=1
    if [[ -f "$DIR/repository.bundle" ]]; then
      git bundle verify "$DIR/repository.bundle" || FAIL=1
      TMP="$(mktemp -d)"
      if ! git clone "$DIR/repository.bundle" "$TMP/restore-test"; then
        echo "FAIL: bundle restore test failed"
        FAIL=1
      else
        git -C "$TMP/restore-test" fsck --full || FAIL=1
      fi
      rm -rf "$TMP"
    else
      echo "FAIL: repository.bundle missing"
      FAIL=1
    fi
  fi
done < <(find "$ROOT" -name SHA256SUMS -type f -print0)

if [[ -f "$ROOT/BACKUP-INDEX.tsv" ]]; then
  echo "Repositories indexed: $(wc -l < "$ROOT/BACKUP-INDEX.tsv")"
fi
if [[ -f "$ROOT/repositories.json" ]]; then
  echo "Repositories discovered: $(jq 'length' "$ROOT/repositories.json")"
fi

if [[ "$FAIL" -ne 0 ]]; then
  echo "BACKUP VERIFICATION: FAIL"
  exit 1
fi

echo "BACKUP VERIFICATION: PASS (for files and Git objects present in this backup)"
echo "Note: API exports, LFS completeness and external media copies still require separate review."
