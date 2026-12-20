"""Optional HarfBuzz shaping adapter with explicit script/direction inputs."""
from __future__ import annotations

from pathlib import Path
from typing import Any


def shape_text(
    font_path: Path,
    text: str,
    *,
    direction: str | None = None,
    script: str | None = None,
    language: str | None = None,
) -> dict[str, Any]:
    if not text:
        raise ValueError("text must not be empty")
    if direction not in {None, "ltr", "rtl", "ttb", "btt"}:
        raise ValueError("direction must be ltr, rtl, ttb or btt")
    path = font_path.expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    try:
        import uharfbuzz as hb
    except ImportError as exc:
        raise RuntimeError("HarfBuzz adapter unavailable; install the optional shaping extra") from exc
    data = path.read_bytes()
    face = hb.Face(data)
    font = hb.Font(face)
    hb.ot_font_set_funcs(font)
    font.scale = (face.upem, face.upem)
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    if direction:
        buffer.direction = direction
    if script:
        buffer.script = script
    if language:
        buffer.language = language
    hb.shape(font, buffer)
    infos = buffer.glyph_infos
    positions = buffer.glyph_positions
    return {
        "engine": "harfbuzz",
        "font": str(path),
        "upem": face.upem,
        "direction": buffer.direction,
        "script": buffer.script,
        "language": str(buffer.language),
        "text": text,
        "glyphs": [
            {
                "glyph_id": info.codepoint,
                "cluster": info.cluster,
                "x_advance": pos.x_advance,
                "y_advance": pos.y_advance,
                "x_offset": pos.x_offset,
                "y_offset": pos.y_offset,
            }
            for info, pos in zip(infos, positions)
        ],
    }
