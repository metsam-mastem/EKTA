#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if ! python -c "import fastapi, uvicorn" >/dev/null 2>&1; then
  printf '%s\n' "EKTA runtime dependencies are missing." "Install once with: python -m pip install -e ." >&2
  exit 2
fi

if command -v termux-wake-lock >/dev/null 2>&1; then
  termux-wake-lock
fi

export PYTHONPATH="$ROOT/runtime${PYTHONPATH:+:$PYTHONPATH}"
exec python -m uvicorn ekta_runtime.api:app --host 127.0.0.1 --port 8000
