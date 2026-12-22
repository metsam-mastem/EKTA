#!/usr/bin/env python3
"""Deterministic, identity-preserving style resolver for EKTA."""
from __future__ import annotations
import argparse, json, pathlib, re, sys

STYLE_IDS={"executive-minimal","swiss-editorial","modern-product","data-command","technical-industrial","creative-portfolio","ai-native","adaptive-persona"}
ALLOWED_CONTEXT_OVERRIDES={"density":{"compact","comfortable","spacious"},"motion":{"low","medium","high"}}

def rgb(hex_color):
    if not isinstance(hex_color,str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}",hex_color):
        raise ValueError(f"Invalid hex color: {hex_color}")
    return tuple(int(hex_color[i:i+2],16)/255 for i in (1,3,5))

def luminance(color):
    def channel(v):
        return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
    r,g,b=rgb(color)
    return 0.2126*channel(r)+0.7152*channel(g)+0.0722*channel(b)

def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)),reverse=True)
    return (x+0.05)/(y+0.05)

def choose_style(context):
    explicit=context.get("style_preference")
    if explicit in STYLE_IDS: return explicit
    purpose=(context.get("purpose") or "").lower()
    channel=(context.get("channel") or "").lower()
    env=(context.get("environment") or {}).get("kind","").lower()
    if "ai" in channel or "agent" in purpose: return "ai-native"
    if "dashboard" in channel or "monitor" in purpose or "analytics" in purpose: return "data-command"
    if "engineering" in purpose or "workshop" in env: return "technical-industrial"
    if "creative" in purpose or "portfolio" in channel: return "creative-portfolio"
    if "editorial" in purpose or "research" in purpose: return "swiss-editorial"
    if "executive" in purpose or "decision" in purpose: return "executive-minimal"
    if "web" in channel or "product" in purpose: return "modern-product"
    return "adaptive-persona"

def resolve(persona,context,preset_data):
    if not persona.get("identity_signature") or not persona.get("brand_core",{}).get("accent"):
        raise ValueError("persona identity_signature and brand_core.accent are required")
    if not context.get("purpose") or not context.get("channel"):
        raise ValueError("context purpose and channel are required")
    style_id=choose_style(context)
    presets={p["id"]:p for p in preset_data["presets"]}
    if style_id not in presets: raise ValueError(f"Missing style preset: {style_id}")
    selected=presets[style_id]
    tokens=dict(selected["tokens"])
    # The persona's core accent is an invariant and always wins over a style preset.
    tokens["color.brand.core"]=persona["brand_core"]["accent"]
    tokens["brand.mark"]=persona["brand_core"].get("mark","")
    tokens["brand.signature"]=persona["identity_signature"]
    # Context can change only bounded presentation variables.
    overrides=context.get("presentation_overrides",{})
    for key,allowed in ALLOWED_CONTEXT_OVERRIDES.items():
        value=overrides.get(key)
        if value in allowed: tokens[key]=value
    locale=(context.get("locale") or "").lower()
    rtl=locale.startswith(("fa","ar","he","ur"))
    tokens["direction"]="rtl" if rtl else "ltr"
    min_contrast=float(persona.get("accessibility",{}).get("minimum_contrast",4.5))
    ratio=contrast(tokens["color.text.primary"],tokens["color.canvas"])
    warnings=[]
    if ratio<min_contrast: warnings.append(f"text/canvas contrast {ratio:.2f} below {min_contrast:.2f}")
    if not persona.get("accessibility",{}).get("keyboard_focus_required",True): warnings.append("keyboard focus requirement disabled")
    return {
      "schema_version":"1.0.0","persona_id":persona.get("persona_id"),
      "identity_signature":persona["identity_signature"],"context_id":context.get("context_id"),
      "selected_style":{"id":style_id,"label":selected["label"],"reason":f"Selected for purpose={context['purpose']} and channel={context['channel']}"},
      "tokens":tokens,"copy_tone":selected["copy_tone"],
      "adapter":{"channel":context["channel"],"locale":context.get("locale","en"),"direction":"rtl" if rtl else "ltr","environment":context.get("environment",{})},
      "qa":{"contrast_text_canvas":round(ratio,2),"minimum_contrast":min_contrast,"pass":ratio>=min_contrast,"warnings":warnings},
      "invariants_preserved":{"identity_signature":persona["identity_signature"],"brand_core_accent":persona["brand_core"]["accent"],"brand_mark":persona["brand_core"].get("mark","")}
    }

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--persona",default="resources/design/examples/persona-core.example.json")
    ap.add_argument("--context",default="resources/design/examples/context-executive.example.json")
    ap.add_argument("--presets",default="resources/design/style-presets.json")
    ap.add_argument("--output",default="build/style-profile.json")
    a=ap.parse_args()
    persona=json.loads(pathlib.Path(a.persona).read_text(encoding="utf-8"))
    context=json.loads(pathlib.Path(a.context).read_text(encoding="utf-8"))
    presets=json.loads(pathlib.Path(a.presets).read_text(encoding="utf-8"))
    result=resolve(persona,context,presets)
    out=pathlib.Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(out),"style":result["selected_style"],"qa":result["qa"]},indent=2,ensure_ascii=False))
    return 0 if result["qa"]["pass"] else 2
if __name__=="__main__": sys.exit(main())
