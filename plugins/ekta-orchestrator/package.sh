#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NAME="ekta-orchestrator"
VERSION="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$ROOT/plugin.json")"
OUT="$ROOT/dist"
mkdir -p "$OUT"
rm -f "$OUT/$NAME-$VERSION.zip" "$OUT/$NAME-$VERSION.zip.sha256"
cd "$ROOT"
zip -qr "$OUT/$NAME-$VERSION.zip" plugin.json skills README.md
(
  cd "$OUT"
  sha256sum "$NAME-$VERSION.zip" > "$NAME-$VERSION.zip.sha256"
  sha256sum -c "$NAME-$VERSION.zip.sha256"
)
echo "Created: $OUT/$NAME-$VERSION.zip"
echo "Checksum: $OUT/$NAME-$VERSION.zip.sha256"
