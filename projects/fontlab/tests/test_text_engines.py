from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from ekta_fontlab.shaping import shape_text
from ekta_fontlab.rendering import rasterize_text


def test_shape_text_uses_harfbuzz_properties_and_returns_clusters(tmp_path, monkeypatch):
    font = tmp_path / "font.ttf"
    font.write_bytes(b"fixture")
    class Buffer:
        def __init__(self):
            self.glyph_infos = [SimpleNamespace(codepoint=42, cluster=0)]
            self.glyph_positions = [SimpleNamespace(x_advance=500,y_advance=0,x_offset=0,y_offset=0)]
        def add_str(self, text): self.text = text
        def guess_segment_properties(self): self.direction="ltr"; self.script="Latn"; self.language="en"
    class Font:
        def __init__(self, face): self.face=face
    fake=SimpleNamespace(
        Face=lambda data: SimpleNamespace(upem=1000),
        Font=Font,
        ot_font_set_funcs=lambda font: None,
        Buffer=Buffer,
        shape=lambda font, buffer: None,
    )
    monkeypatch.setitem(sys.modules,"uharfbuzz",fake)
    result=shape_text(font,"A",direction="ltr",script="Latn",language="en")
    assert result["glyphs"][0]["glyph_id"] == 42
    assert result["glyphs"][0]["cluster"] == 0


def test_shape_text_rejects_empty_text_and_bad_direction(tmp_path):
    font=tmp_path/"font.ttf"; font.write_bytes(b"x")
    with pytest.raises(ValueError): shape_text(font,"")
    with pytest.raises(ValueError): shape_text(font,"A",direction="sideways")


def test_rasterize_text_returns_bitmap_digest(tmp_path, monkeypatch):
    font=tmp_path/"font.ttf"; font.write_bytes(b"fixture")
    bitmap=SimpleNamespace(buffer=[0,1,2],width=2,rows=2,pitch=2)
    glyph=SimpleNamespace(bitmap=bitmap,advance=SimpleNamespace(x=640,y=0))
    class Face:
        def __init__(self,path): self.glyph=glyph
        def set_pixel_sizes(self,w,h): self.size=h
        def load_char(self,ch,flags): self.current=ch
        def get_char_index(self,cp): return cp
    fake=SimpleNamespace(Face=Face,FT_LOAD_RENDER=4)
    monkeypatch.setitem(sys.modules,"freetype",fake)
    result=rasterize_text(font,"A",pixel_size=16)
    assert result["glyphs"][0]["glyph_index"] == 65
    assert len(result["glyphs"][0]["bitmap_sha256"]) == 64


def test_rasterize_text_rejects_oversized_pixel_size(tmp_path):
    font=tmp_path/"font.ttf"; font.write_bytes(b"x")
    with pytest.raises(ValueError): rasterize_text(font,"A",pixel_size=513)
