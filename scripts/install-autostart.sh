#!/usr/bin/env sh
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
UNIT="$UNIT_DIR/ekta.service"
if ! command -v systemctl >/dev/null 2>&1; then echo "systemd user services unavailable; use ./scripts/start.sh"; exit 1; fi
printf 'Install EKTA as a user-level service and start it at login? [y/N] '
read answer
case "$answer" in y|Y|yes|YES) ;; *) echo "Cancelled; no changes made."; exit 0;; esac
mkdir -p "$UNIT_DIR"
if [ ! -x "$ROOT/.venv/bin/uvicorn" ]; then
  python3 -m venv "$ROOT/.venv"
  "$ROOT/.venv/bin/python" -m pip install -e "$ROOT"
fi
cat > "$UNIT" <<EOF
[Unit]
Description=EKTA Local Knowledge Runtime
After=network.target

[Service]
Type=simple
WorkingDirectory=$ROOT
ExecStart=$ROOT/.venv/bin/uvicorn ekta_runtime.api:app --app-dir $ROOT/runtime --host 127.0.0.1 --port 8000
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
EOF
systemctl --user daemon-reload
systemctl --user enable --now ekta.service
echo "EKTA service installed. Open http://127.0.0.1:8000/assets/ekta-companion.html"
