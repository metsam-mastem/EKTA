"""Unicode and bidirectional-text diagnostics for font test corpora."""
from __future__ import annotations

import unicodedata
from collections import Counter
from typing import Any


def _script_hint(codepoint: int, category: str) -> str:
    if category[0] in {"P", "S", "N", "Z", "C"}:
        return "Common"
    ranges = (
        (0x0041,0x024F,"Latin"),(0x0370,0x03FF,"Greek"),
        (0x0400,0x052F,"Cyrillic"),(0x0590,0x05FF,"Hebrew"),
        (0x0600,0x08FF,"Arabic"),(0x0900,0x097F,"Devanagari"),
        (0x3040,0x30FF,"Japanese"),(0x3400,0x9FFF,"Han"),
        (0xAC00,0xD7AF,"Hangul"),
    )
    for start,end,name in ranges:
        if start <= codepoint <= end:
            return name
    return "Other"


def audit_text(text: str) -> dict[str, Any]:
    if not text:
        raise ValueError("text must not be empty")
    records=[]
    scripts=Counter()
    bidi=Counter()
    controls=[]
    for index,char in enumerate(text):
        cp=ord(char)
        category=unicodedata.category(char)
        direction=unicodedata.bidirectional(char) or "UNKNOWN"
        script=_script_hint(cp,category)
        scripts[script]+=1
        bidi[direction]+=1
        if cp in {0x200C,0x200D,0x202A,0x202B,0x202C,0x202D,0x202E,0x2066,0x2067,0x2068,0x2069}:
            controls.append({"index":index,"codepoint":f"U+{cp:04X}","name":unicodedata.name(char,"UNKNOWN")})
        records.append({
            "index":index,"character":char,"codepoint":f"U+{cp:04X}",
            "name":unicodedata.name(char,"<unnamed>"),"category":category,
            "combining_class":unicodedata.combining(char),"bidi_class":direction,
            "script_hint":script,
        })
    strong_rtl=sum(bidi[k] for k in ("R","AL","AN"))
    strong_ltr=sum(bidi[k] for k in ("L","EN"))
    base_direction="rtl" if strong_rtl > strong_ltr else "ltr"
    return {
        "text":text,"length":len(text),"base_direction_hint":base_direction,
        "script_counts":dict(scripts),"bidi_class_counts":dict(bidi),
        "format_controls":controls,"codepoints":records,
        "limitations":"Script labels are Unicode-range heuristics; this is not a full UAX #9 bidi or script-run implementation. Use HarfBuzz/Pango/ICU/FriBidi for production layout.",
    }
