#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TOKEN_FILE="$HOME/.config/jaryan-termux-bridge/token"
if [ ! -s "$TOKEN_FILE" ]; then
  echo "Missing token. Run scripts/install-termux.sh first." >&2
  exit 1
fi
export JARYAN_TOKEN_FILE="$TOKEN_FILE"
export JARYAN_MCP_PORT="${JARYAN_MCP_PORT:-8765}"
echo "JARYAN Termux Bridge starting on 127.0.0.1:$JARYAN_MCP_PORT"
echo "Dashboard: http://127.0.0.1:$JARYAN_MCP_PORT/"
echo "MCP:       http://127.0.0.1:$JARYAN_MCP_PORT/mcp"
echo "Bearer token file: $TOKEN_FILE"
cd "$ROOT"
exec python server.py
