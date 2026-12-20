#!/usr/bin/env python3
"""Embed canonical Duality Observatory JSON into the file://-compatible app."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/duality/duality.json"
APP = ROOT / "apps/duality-observatory/index.html"
START = '<script id="duality-data" type="application/json">'
END = "</script>"

def build():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    html = APP.read_text(encoding="utf-8")
    start = html.index(START) + len(START)
    end = html.index(END, start)
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    APP.write_text(html[:start] + "\n" + payload + "\n" + html[end:], encoding="utf-8")
    print("OK: embedded canonical duality data")

if __name__ == "__main__":
    build()
