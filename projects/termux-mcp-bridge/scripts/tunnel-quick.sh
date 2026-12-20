#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
BIN="$PREFIX/bin/cloudflared"
PORT="${JARYAN_MCP_PORT:-8765}"
if ! command -v curl >/dev/null 2>&1; then
  pkg install -y curl
fi
if [ ! -x "$BIN" ]; then
  mkdir -p "$PREFIX/bin"
  ARCH="$(uname -m)"
  case "$ARCH" in
    aarch64|arm64) ASSET="cloudflared-linux-arm64" ;;
    *) echo "Unsupported Termux architecture: $ARCH" >&2; exit 1 ;;
  esac
  URL="https://github.com/cloudflare/cloudflared/releases/latest/download/$ASSET"
  echo "Downloading cloudflared for $ARCH"
  curl -fL "$URL" -o "$BIN"
  chmod 700 "$BIN"
fi
echo "Starting temporary HTTPS tunnel to local bridge."
echo "Keep this process running. The generated hostname may change on restart."
exec "$BIN" tunnel --url "http://127.0.0.1:$PORT"
