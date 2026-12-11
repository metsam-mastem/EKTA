"""Shared Unicode-aware label normalization for search and graph identity matching."""
from __future__ import annotations

import re
import unicodedata


def normalize_label(value: object) -> str:
    """Normalize presentation variants without changing canonical identity.

    Applies NFKC, case folding, Persian/Arabic kaf-yeh normalization, Arabic
    combining-diacritic removal, and whitespace collapse. Non-Arabic combining
    marks are preserved.
    """
    normalized = unicodedata.normalize("NFKC", str(value)).casefold()
    normalized = normalized.replace("ي", "ی").replace("ى", "ی").replace("ك", "ک")
    normalized = "".join(
        char for char in normalized
        if not (
            unicodedata.category(char).startswith("M")
            and unicodedata.name(char, "").startswith("ARABIC ")
        )
    )
    return re.sub(r"\s+", " ", normalized).strip()
