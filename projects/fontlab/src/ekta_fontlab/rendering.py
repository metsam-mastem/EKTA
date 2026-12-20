"""Optional FreeType rasterization adapter."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any


def rasterize_text(
    font_path: Path,
    text: str,
    *,
    pixel_size: int = 32,
) -> dict[str, Any]:
    if not text:
        raise ValueError("text must not be empty")
    if pixel_size < 1 or pixel_size > 512:
        raise ValueError("pixel_size must be between 1 and 512")
    path = font_path.expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    try:
        import freetype
    except ImportError as exc:
        raise RuntimeError("FreeType adapter unavailable; install the optional rendering extra") from exc
    face = freetype.Face(str(path))
    face.set_pixel_sizes(0, pixel_size)
    glyphs = []
    for character in text:
        face.load_char(character, freetype.FT_LOAD_RENDER)
        bitmap = face.glyph.bitmap
        pixels = bytes(bitmap.buffer)
        glyphs.append({
            "character": character,
            "glyph_index": face.get_char_index(ord(character)),
            "width": bitmap.width,
            "rows": bitmap.rows,
            "pitch": bitmap.pitch,
            "advance_x": face.glyph.advance.x,
            "advance_y": face.glyph.advance.y,
            "bitmap_sha256": hashlib.sha256(pixels).hexdigest(),
        })
    return {
        "engine": "freetype",
        "font": str(path),
        "pixel_size": pixel_size,
        "text": text,
        "glyphs": glyphs,
    }
