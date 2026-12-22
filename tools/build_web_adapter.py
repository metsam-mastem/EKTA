#!/usr/bin/env python3
"""Build a dependency-free, accessible web shell from an EKTA style profile."""
from __future__ import annotations
import argparse, html, json, pathlib, re

TOKEN_MAP = {
    "color.canvas": "--ekta-canvas",
    "color.surface": "--ekta-surface",
    "color.text.primary": "--ekta-text",
    "color.text.muted": "--ekta-muted",
    "color.brand.core": "--ekta-brand",
    "color.status.success": "--ekta-success",
    "color.status.warning": "--ekta-warning",
    "color.status.danger": "--ekta-danger",
    "type.body": "--ekta-font-body",
    "type.display": "--ekta-font-display",
    "radius": "--ekta-radius",
}
SAFE_VALUE = re.compile(r"""^[#(),.%\w\s\-/'"]+$""")

def css_value(value):
    value = str(value)
    if len(value) > 120 or not SAFE_VALUE.fullmatch(value) or "url(" in value.lower() or "expression" in value.lower():
        raise ValueError(f"Unsafe CSS token value: {value!r}")
    return value

def build(profile):
    tokens = profile["tokens"]
    required = ("color.canvas","color.surface","color.text.primary","color.text.muted","color.brand.core")
    missing = [k for k in required if not tokens.get(k)]
    if missing:
        raise ValueError("Missing required tokens: " + ", ".join(missing))
    vars_css = [f"  {var}: {css_value(tokens[key])};" for key,var in TOKEN_MAP.items() if tokens.get(key)]
    direction = profile.get("adapter",{}).get("direction","ltr")
    if direction not in ("ltr","rtl"): raise ValueError("direction must be ltr or rtl")
    density = tokens.get("density","comfortable")
    spacing = {"compact":"12px","comfortable":"18px","spacious":"26px"}.get(density,"18px")
    signature = html.escape(str(profile.get("identity_signature","EKTA Workspace")))
    persona = html.escape(str(profile.get("persona_id","persona")))
    style = html.escape(str(profile.get("selected_style",{}).get("label","Adaptive")))
    channel = html.escape(str(profile.get("adapter",{}).get("channel","web")))
    locale = html.escape(str(profile.get("adapter",{}).get("locale","en")))
    css = """:root {
%s
  --ekta-gap: %s;
  color-scheme: light dark;
}
* { box-sizing: border-box; }
body { margin:0; background:var(--ekta-canvas); color:var(--ekta-text); font-family:var(--ekta-font-body,system-ui,sans-serif); }
a { color:var(--ekta-brand); }
:focus-visible { outline:3px solid var(--ekta-brand); outline-offset:3px; }
.shell { min-height:100vh; display:grid; grid-template-columns: minmax(210px,250px) 1fr; }
nav { background:var(--ekta-surface); border-inline-end:1px solid color-mix(in srgb,var(--ekta-muted) 24%%,transparent); padding:var(--ekta-gap); }
main { padding:clamp(20px,4vw,48px); min-width:0; }
.brand { font-family:var(--ekta-font-display,inherit); font-weight:750; font-size:1.15rem; overflow-wrap:anywhere; }
.meta { color:var(--ekta-muted); font-size:.84rem; }
.panel { background:var(--ekta-surface); border:1px solid color-mix(in srgb,var(--ekta-muted) 22%%,transparent); border-radius:var(--ekta-radius,10px); padding:var(--ekta-gap); margin-block:18px; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%%,220px),1fr)); gap:var(--ekta-gap); }
.metric { font-size:clamp(1.7rem,4vw,2.7rem); font-weight:750; letter-spacing:-.04em; }
button { border:0; border-radius:var(--ekta-radius,8px); background:var(--ekta-brand); color:white; padding:11px 15px; font:inherit; }
@media(max-width:720px) { .shell { grid-template-columns:1fr; } nav { border-inline-end:0; border-bottom:1px solid color-mix(in srgb,var(--ekta-muted) 24%%,transparent); } }
@media(prefers-reduced-motion:reduce) { *,*::before,*::after { scroll-behavior:auto !important; animation:none !important; transition:none !important; } }
""" % ("\n".join(vars_css), spacing)
    doc = f"""<!doctype html>
<html lang="{locale}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark"><title>EKTA Workspace · {style}</title><link rel="stylesheet" href="theme.css"></head>
<body><div class="shell"><nav aria-label="Primary navigation"><p class="brand">{signature}</p><p class="meta">PERSONA · {persona}</p><hr><p><a href="#overview">Overview</a></p><p><a href="#modules">Modules</a></p><p><a href="#provenance">Style provenance</a></p></nav>
<main id="overview"><p class="meta">EKTA / {channel.upper()} ADAPTER</p><h1>Workspace overview</h1><p class="meta">Context-selected appearance: {style} · locale: {locale} · direction: {direction}</p>
<section class="grid" aria-label="Workspace summary"><article class="panel"><p class="meta">ACTIVE MODULES</p><div class="metric">08</div><p class="meta">Illustrative placeholder — connect live registry data.</p></article><article class="panel"><p class="meta">IDENTITY</p><div class="metric">Stable</div><p class="meta">Core persona signature retained across contexts.</p></article><article class="panel"><p class="meta">ADAPTER</p><div class="metric">Web</div><p class="meta">Static shell generated from a resolved profile.</p></article></section>
<section class="panel" id="modules"><h2>Workspace modules</h2><p>Connect dashboard, resource registry, agent runtime and artifact storage adapters here.</p><button type="button">Adapter placeholder</button></section>
<section class="panel" id="provenance"><h2>Style provenance</h2><p>Preset: {style}</p><p>Context channel: {channel}</p><p>Persona: {persona}</p><p class="meta">This generated shell contains no backend, telemetry or external runtime dependency.</p></section>
</main></div></body></html>"""
    return css, doc

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--profile",default="build/style-profile.json")
    ap.add_argument("--output-dir",default="build/web-adapter")
    args=ap.parse_args()
    profile=json.loads(pathlib.Path(args.profile).read_text(encoding="utf-8"))
    css,doc=build(profile)
    out=pathlib.Path(args.output_dir);out.mkdir(parents=True,exist_ok=True)
    (out/"theme.css").write_text(css,encoding="utf-8")
    (out/"index.html").write_text(doc,encoding="utf-8")
    print(json.dumps({"status":"PASS","files":["index.html","theme.css"],"output_dir":str(out),"bytes":len(css.encode())+len(doc.encode())}))
if __name__=="__main__": main()
