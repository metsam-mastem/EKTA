"""Shared Instagram URL validation and canonicalization."""
from __future__ import annotations

import re
from urllib.parse import urlsplit, urlunsplit

ALLOWED_HOSTS = {"instagram.com", "www.instagram.com", "m.instagram.com", "instagr.am", "www.instagr.am"}
IDENTIFIER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,128}$")


class IntakeError(ValueError):
    """Raised when an input URL is invalid or outside the supported scope."""


def normalize_instagram_url(raw_url: str) -> tuple[str, str, str | None]:
    candidate = raw_url.strip()
    if not candidate:
        raise IntakeError("URL is empty")
    if "://" not in candidate:
        candidate = "https://" + candidate
    try:
        parts = urlsplit(candidate)
        port = parts.port
    except ValueError as exc:
        raise IntakeError(f"Invalid URL: {exc}") from exc
    host = (parts.hostname or "").lower()
    if parts.scheme.lower() != "https":
        raise IntakeError("Only HTTPS Instagram URLs are accepted")
    if host not in ALLOWED_HOSTS:
        raise IntakeError("URL host is not an approved Instagram domain")
    if parts.username or parts.password or port not in (None, 443):
        raise IntakeError("Credentials and non-standard ports are not allowed")
    segments = [segment for segment in parts.path.split("/") if segment]
    if not segments:
        raise IntakeError("Instagram URL does not identify content")
    first = segments[0].lower()
    content_type = "unknown"
    identifier = None
    if first in {"p", "reel", "reels", "tv"} and len(segments) >= 2:
        content_type = "reel" if first in {"reel", "reels"} else "post"
        identifier = segments[1]
        segments = [first, identifier]
    elif first == "stories" and len(segments) >= 2:
        content_type = "story"
        identifier = segments[1]
        segments = segments[:3]
    elif first == "share" and len(segments) >= 2:
        content_type = "shared_link"
        identifier = segments[-1]
    else:
        username = segments[0].lstrip("@")
        if not IDENTIFIER_RE.fullmatch(username):
            raise IntakeError("Unsupported Instagram profile identifier")
        content_type = "profile"
        identifier = username
        segments = [username]
    if identifier and not IDENTIFIER_RE.fullmatch(identifier):
        raise IntakeError("Unsupported content identifier")
    canonical_path = "/" + "/".join(segments) + "/"
    canonical = urlunsplit(("https", "www.instagram.com", canonical_path, "", ""))
    return canonical, content_type, identifier
