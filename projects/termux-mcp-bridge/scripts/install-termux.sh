#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CFG="$HOME/.config/jaryan-termux-bridge"
mkdir -p "$CFG"
chmod 700 "$CFG"
mkdir -p "$HOME/JARYAN-Bridge-Workspace"
chmod 700 "$HOME/JARYAN-Bridge-Workspace"

pkg update -y
pkg install -y python
python -m pip install --upgrade pip
python -m pip install -r "$ROOT/requirements.txt"

if [ ! -s "$CFG/token" ]; then
  python - <<'PY' > "$CFG/token"
import secrets
print(secrets.token_urlsafe(48))
PY
  chmod 600 "$CFG/token"
fi

mkdir -p "$HOME/storage/shared" 2>/dev/null || true
chmod 600 "$CFG/token"
echo
echo "JARYAN Termux Bridge installed."
echo "Token file: $CFG/token"
echo "Workspace: $HOME/JARYAN-Bridge-Workspace"
echo "Optional shared storage: set JARYAN_SHARED_ROOT to one explicit directory before start."
echo "Remote browser origin: set JARYAN_ALLOWED_ORIGINS to the exact HTTPS origin before start."
echo "Start with: bash "$ROOT/scripts/start.sh""
echo "Do not share the token or commit it to Git."
