#!/usr/bin/env python3
"""Deterministic, dependency-free avatar prompt, profile and subtitle planner.

This module does not generate images, audio or video. It produces plans for
approved downstream engines and never reads or uploads source media.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PROFILE_CATALOG = ROOT / "data" / "avatar" / "platform-profiles.json"

STYLES = {
    "realistic_headshot", "professional_headshot", "3d_animated", "anime",
    "comic_book", "pixel_art", "watercolor", "clay", "low_poly",
    "fantasy_portrait", "cyberpunk", "flat_vector",
}
USES = {"profile_picture", "business_profile", "gaming", "streaming", "social_media", "video_avatar"}
MOODS = {"friendly", "confident", "calm", "playful", "serious", "mysterious"}
BACKGROUNDS = {"plain_color", "soft_gradient", "studio", "office", "outdoors", "city_night", "fantasy_scene", "transparent_look"}
VARIANT_AXES = (
    "slightly wider framing, balanced negative space",
    "soft directional key light, subtle rim light",
    "three-quarter camera angle, natural head position",
    "cleaner background separation, restrained visual detail",
    "editorial composition, refined tonal contrast",
    "centered composition, neutral lighting",
)
NEGATIVE_BASE = (
    "low resolution, blurry, distorted facial features, asymmetrical eyes, "
    "extra facial features, malformed anatomy, text, watermark, logo, "
    "overprocessed skin, harsh artifacts, unintended identity changes"
)
RATIO_BY_USE = {
    "profile_picture": "1:1",
    "business_profile": "1:1",
    "gaming": "1:1",
    "streaming": "16:9",
    "social_media": "4:5",
    "video_avatar": "9:16",
}
FRAMING_BY_USE = {
    "profile_picture": "head-and-shoulders, face centered in a square safe area",
    "business_profile": "professional head-and-shoulders portrait",
    "gaming": "recognizable centered character portrait",
    "streaming": "clean presenter composition with space for interface overlays",
    "social_media": "portrait composition with subject inside central safe area",
    "video_avatar": "vertical presenter framing with head and shoulders visible",
}
STYLE_LABELS = {
    "realistic_headshot": "photorealistic portrait photography",
    "professional_headshot": "professional corporate portrait photography",
    "3d_animated": "polished 3D animated character render",
    "anime": "anime illustration",
    "comic_book": "comic-book illustration with controlled linework",
    "pixel_art": "intentional pixel-art portrait",
    "watercolor": "watercolor portrait illustration",
    "clay": "clay-rendered character portrait",
    "low_poly": "low-poly geometric portrait",
    "fantasy_portrait": "fantasy character portrait",
    "cyberpunk": "cyberpunk portrait with controlled neon accents",
    "flat_vector": "clean flat-vector portrait illustration",
}
MOOD_LABELS = {
    "friendly": "approachable and friendly expression",
    "confident": "confident and composed expression",
    "calm": "calm and relaxed expression",
    "playful": "playful but controlled expression",
    "serious": "serious and professional expression",
    "mysterious": "subtle mysterious expression",
}
BACKGROUND_LABELS = {
    "plain_color": "plain uncluttered solid-color background",
    "soft_gradient": "soft restrained gradient background",
    "studio": "professional studio background",
    "office": "subtle modern office background",
    "outdoors": "natural outdoor background with soft depth",
    "city_night": "night city background with controlled lights",
    "fantasy_scene": "coherent fantasy environment",
    "transparent_look": "isolated subject on a clean transparent-style background",
}


class InputError(ValueError):
    """Raised when an avatar planning input violates its contract."""


def _text(value: Any, field: str, limit: int, required: bool = False) -> str:
    if value is None:
        value = ""
    if not isinstance(value, str):
        raise InputError(f"{field} must be a string")
    value = re.sub(r"\s+", " ", value).strip()
    if required and not value:
        raise InputError(f"{field} is required")
    if len(value) > limit:
        raise InputError(f"{field} exceeds {limit} characters")
    return value


def validate_brief(brief: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(brief, dict):
        raise InputError("brief must be an object")
    subject = _text(brief.get("subject"), "subject", 2000, True)
    colors = _text(brief.get("colors"), "colors", 500)
    enums = {
        "style": (brief.get("style", "professional_headshot"), STYLES),
        "use": (brief.get("use", "profile_picture"), USES),
        "mood": (brief.get("mood", "friendly"), MOODS),
        "background": (brief.get("background", "soft_gradient"), BACKGROUNDS),
    }
    normalized = {}
    for key, (value, allowed) in enums.items():
        if not isinstance(value, str) or value not in allowed:
            raise InputError(f"{key} must be one of: {', '.join(sorted(allowed))}")
        normalized[key] = value
    variations = brief.get("variations", 4)
    if isinstance(variations, bool) or not isinstance(variations, int) or not 1 <= variations <= 6:
        raise InputError("variations must be an integer from 1 to 6")
    return {"subject": subject, "colors": colors, **normalized, "variations": variations}


def compile_prompt(brief: dict[str, Any]) -> dict[str, Any]:
    b = validate_brief(brief)
    parts = [
        f"Create {STYLE_LABELS[b['style']]} of: {b['subject']}.",
        MOOD_LABELS[b["mood"]] + ".",
        BACKGROUND_LABELS[b["background"]] + ".",
        FRAMING_BY_USE[b["use"]] + ".",
        f"Target aspect ratio: {RATIO_BY_USE[b['use']]}."
    ]
    if b["colors"]:
        parts.append(f"Preferred color palette: {b['colors']}.")
    parts.extend([
        "Preserve the subject description and requested visual identity. "
        "Use coherent anatomy, clear facial structure, controlled detail and deliberate lighting.",
        "Do not add text, logos, watermarks or unsupported identity attributes."
    ])
    variants = []
    for index in range(b["variations"]):
        variants.append({
            "variant_id": f"v{index + 1:02d}",
            "label": f"Composition variation {index + 1}",
            "prompt": " ".join(parts + [VARIANT_AXES[index]])
        })
    return {
        "schema_version": "0.1.0",
        "planner_id": "ekta.avatar.prompt-compiler",
        "planner_version": "0.1.0",
        "normalized_brief": b,
        "aspect_ratio": RATIO_BY_USE[b["use"]],
        "framing": FRAMING_BY_USE[b["use"]],
        "main_prompt": " ".join(parts),
        "negative_prompt": NEGATIVE_BASE,
        "variants": variants,
        "execution": {
            "performed": False,
            "mode": "PLAN_ONLY",
            "next_step": "route_to_approved_image_engine_adapter"
        }
    }


def load_profiles(path: Path = PROFILE_CATALOG) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise InputError(f"cannot load profile catalog: {exc}") from exc
    if data.get("schema_version") != "0.1.0" or not isinstance(data.get("profiles"), list):
        raise InputError("invalid profile catalog structure")
    return data


def resolve_profile(profile_id: str, path: Path = PROFILE_CATALOG) -> dict[str, Any]:
    if not isinstance(profile_id, str) or not profile_id.strip():
        raise InputError("profile_id is required")
    for profile in load_profiles(path)["profiles"]:
        if profile.get("profile_id") == profile_id:
            return dict(profile)
    raise InputError(f"unknown profile_id: {profile_id}")


def _srt_time(milliseconds: int) -> str:
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    seconds, millis = divmod(remainder, 1000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{millis:03d}"


def _vtt_time(milliseconds: int) -> str:
    return _srt_time(milliseconds).replace(",", ".")


def plan_subtitles(script: str, words_per_minute: int = 150, max_chars: int = 42, gap_ms: int = 120) -> dict[str, Any]:
    text = _text(script, "script", 100_000, True)
    if isinstance(words_per_minute, bool) or not isinstance(words_per_minute, int) or not 60 <= words_per_minute <= 300:
        raise InputError("words_per_minute must be an integer from 60 to 300")
    if isinstance(max_chars, bool) or not isinstance(max_chars, int) or not 10 <= max_chars <= 100:
        raise InputError("max_chars must be an integer from 10 to 100")
    if isinstance(gap_ms, bool) or not isinstance(gap_ms, int) or not 0 <= gap_ms <= 2000:
        raise InputError("gap_ms must be an integer from 0 to 2000")

    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= max_chars or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)

    cues = []
    cursor = 0
    for index, line in enumerate(lines, start=1):
        word_count = len(line.split())
        duration = max(900, round(word_count * 60_000 / words_per_minute / 100) * 100)
        start = cursor
        end = start + duration
        cues.append({
            "index": index,
            "start_ms": start,
            "end_ms": end,
            "text": line
        })
        cursor = end + gap_ms
    srt = "\n\n".join(
        f"{c['index']}\n{_srt_time(c['start_ms'])} --> {_srt_time(c['end_ms'])}\n{c['text']}"
        for c in cues
    )
    vtt = "WEBVTT\n\n" + "\n\n".join(
        f"{_vtt_time(c['start_ms'])} --> {_vtt_time(c['end_ms'])}\n{c['text']}"
        for c in cues
    )
    return {
        "schema_version": "0.1.0",
        "planner_id": "ekta.avatar.subtitle-planner",
        "timing_basis": "ESTIMATED_FROM_WORD_COUNT",
        "words_per_minute": words_per_minute,
        "estimated_duration_ms": cues[-1]["end_ms"] if cues else 0,
        "cues": cues,
        "srt": srt,
        "vtt": vtt,
        "warning": "Replace estimated cue timing with measured audio alignment before final export."
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p_prompt = sub.add_parser("prompt", help="compile a structured avatar prompt")
    p_prompt.add_argument("--input", required=True, help="JSON file containing an avatar brief")
    p_profile = sub.add_parser("profile", help="resolve a generic output profile")
    p_profile.add_argument("--id", required=True)
    p_sub = sub.add_parser("subtitles", help="estimate subtitle cues from script text")
    p_sub.add_argument("--input", required=True, help="UTF-8 script file")
    p_sub.add_argument("--wpm", type=int, default=150)
    args = parser.parse_args(argv)
    try:
        if args.command == "prompt":
            result = compile_prompt(json.loads(Path(args.input).read_text(encoding="utf-8")))
        elif args.command == "profile":
            result = resolve_profile(args.id)
        else:
            result = plan_subtitles(Path(args.input).read_text(encoding="utf-8"), words_per_minute=args.wpm)
    except (InputError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
