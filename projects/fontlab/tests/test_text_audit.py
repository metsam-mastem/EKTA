from __future__ import annotations

import pytest

from ekta_fontlab.text_audit import audit_text


def test_audit_text_detects_persian_rtl_and_join_controls():
    result=audit_text("می‌روم")
    assert result["base_direction_hint"] == "rtl"
    assert result["script_counts"]["Arabic"] >= 1
    assert result["format_controls"][0]["codepoint"] == "U+200C"
    assert any(item["bidi_class"] == "AL" for item in result["codepoints"])


def test_audit_text_reports_mixed_direction_and_combining_marks():
    result=audit_text("Á سلام")
    assert result["script_counts"]["Latin"] >= 1
    assert result["script_counts"]["Arabic"] >= 1
    assert any(item["combining_class"] > 0 for item in result["codepoints"])


def test_audit_text_rejects_empty_input():
    with pytest.raises(ValueError):
        audit_text("")
