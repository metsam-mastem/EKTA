#!/usr/bin/env python3
"""Strict schema-v4 manifest parsing and deterministic Ganjoor path discovery."""
from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Any
from urllib.parse import unquote
import re


class GanjoorManifestError(ValueError):
    """Raised when an upstream manifest or hierarchy violates its contract."""


COUNT_FIELDS = (
    "PoetsCount",
    "PoemsCount",
    "PeopleCount",
    "LocationsCount",
    "GeoTagsCount",
    "PersonTagsCount",
    "LiteraryDevicesCount",
    "LiteraryConceptsCount",
    "LiteraryTagsCount",
)

REQUIRED_TEMPLATES = (
    "Poet",
    "Category",
    "Poem",
    "PoetIdIndex",
    "CatIdIndexShard",
    "PoemIdIndexShard",
    "Locations",
    "People",
    "PersonRelations",
    "PersonAffiliations",
    "GeoTags",
    "PersonTagsIndexShard",
    "LiteraryDevices",
    "LiteraryConcepts",
    "LiteraryTagSources",
    "LiteraryTagsByDevice",
)

TEMPLATE_FIELDS = {
    "Poet": {"poetSlug"},
    "Category": {"poetSlug", "catPath"},
    "Poem": {"poetSlug", "catPath", "poemSlug"},
    "PoetIdIndex": set(),
    "CatIdIndexShard": {"bucket"},
    "PoemIdIndexShard": {"bucket"},
    "Locations": set(),
    "People": set(),
    "PersonRelations": set(),
    "PersonAffiliations": set(),
    "GeoTags": set(),
    "PersonTagsIndexShard": {"bucket"},
    "LiteraryDevices": set(),
    "LiteraryConcepts": set(),
    "LiteraryTagSources": set(),
    "LiteraryTagsByDevice": {"deviceId"},
}


@dataclass(frozen=True)
class GanjoorManifest:
    raw: Mapping[str, Any]

    @property
    def schema_version(self) -> int:
        return int(self.raw["SchemaVersion"])

    @property
    def poems_count(self) -> int:
        return int(self.raw["PoemsCount"])

    @property
    def poets(self) -> list[dict[str, Any]]:
        return list(self.raw["Poets"])

    @property
    def url_templates(self) -> Mapping[str, str]:
        return self.raw["UrlTemplates"]

    @property
    def id_index_shard_size(self) -> int:
        return int(self.raw["IdIndexShardSize"])

    @property
    def person_index_shard_size(self) -> int:
        return int(self.raw["PersonIndexShardSize"])

    def format_path(self, template_name: str, **values: Any) -> str:
        template = self.url_templates[template_name]
        try:
            path = template.format(**values)
        except (KeyError, ValueError) as exc:
            raise GanjoorManifestError(
                f"INVALID_URL_TEMPLATE: {template_name}: {exc}"
            ) from exc
        return validate_relative_path(path)


def validate_relative_path(path: str) -> str:
    """Reject absolute, traversal, encoded traversal and platform-specific paths."""
    if not isinstance(path, str) or not path or path.startswith(("/", "\\")):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: path must be relative")
    if "?" in path or "#" in path or "\x00" in path:
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: query, fragment or NUL is forbidden")
    if re.search(r"%(?:2f|5c)", path, flags=re.IGNORECASE):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: encoded path separator")
    decoded = unquote(path)
    if "\\" in decoded or decoded.startswith("/"):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: invalid path separator")
    parts = decoded.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: traversal or empty segment")
    if any(re.match(r"^[A-Za-z]:", part) for part in parts):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: drive-qualified path")
    return path


def path_from_full_url(full_url: str, kind: str) -> str:
    """Map a Ganjoor FullUrl to its documented static JSON file path."""
    if not isinstance(full_url, str) or not full_url.startswith("/") or full_url.startswith("//"):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: FullUrl must be an absolute site path")
    if "?" in full_url or "#" in full_url or "\\" in full_url:
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: invalid FullUrl")
    if re.search(r"%(?:2f|5c)", full_url, flags=re.IGNORECASE):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: encoded path separator")
    decoded = unquote(full_url)
    segments = decoded.strip("/").split("/")
    if not segments or any(segment in ("", ".", "..") for segment in segments):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: invalid FullUrl segment")
    if any("/" in segment or "\\" in segment for segment in segments):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: encoded path separator")
    stem = "/".join(segments)
    if kind == "category":
        path = f"poets/{stem}/_cat.json"
    elif kind == "poem":
        path = f"poets/{stem}.json"
    else:
        raise GanjoorManifestError(f"UNKNOWN_CONTENT_KIND: {kind}")
    return validate_relative_path(path)



def manifest_content_path(manifest: GanjoorManifest, full_url: str, kind: str) -> str:
    """Resolve content paths through the pinned manifest's URL templates."""
    if not isinstance(full_url, str) or not full_url.startswith("/") or full_url.startswith("//"):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: FullUrl must be an absolute site path")
    if "?" in full_url or "#" in full_url or "\\" in full_url:
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: invalid FullUrl")
    if re.search(r"%(?:2f|5c)", full_url, flags=re.IGNORECASE):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: encoded path separator")
    decoded = unquote(full_url)
    segments = decoded.strip("/").split("/")
    if not segments or any(segment in ("", ".", "..") for segment in segments):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: invalid FullUrl segment")
    if any("/" in segment or "\\" in segment for segment in segments):
        raise GanjoorManifestError("UNSAFE_SOURCE_PATH: encoded path separator")
    poet_slug = segments[0]
    if kind == "category":
        cat_path = "/".join(segments[1:])
        template = manifest.url_templates["Category"]
        if cat_path:
            return manifest.format_path("Category", poetSlug=poet_slug, catPath=cat_path)
        root_template = template.replace("/{catPath}/", "/")
        if root_template == template:
            raise GanjoorManifestError("INVALID_URL_TEMPLATE: Category root path")
        return validate_relative_path(root_template.format(poetSlug=poet_slug))
    if kind == "poem":
        if len(segments) < 2:
            raise GanjoorManifestError("INVALID_POEM_FULL_URL")
        cat_path = "/".join(segments[1:-1])
        if cat_path:
            return manifest.format_path(
                "Poem", poetSlug=poet_slug, catPath=cat_path, poemSlug=segments[-1]
            )
        root_template = manifest.url_templates["Poem"].replace("/{catPath}/", "/")
        if root_template == manifest.url_templates["Poem"]:
            raise GanjoorManifestError("INVALID_URL_TEMPLATE: root poem path")
        return validate_relative_path(
            root_template.format(poetSlug=poet_slug, poemSlug=segments[-1])
        )
    raise GanjoorManifestError(f"UNKNOWN_CONTENT_KIND: {kind}")

def validate_manifest(raw: Mapping[str, Any]) -> GanjoorManifest:
    if not isinstance(raw, Mapping):
        raise GanjoorManifestError("INVALID_MANIFEST: root must be an object")
    version = raw.get("SchemaVersion")
    if version != 4:
        raise GanjoorManifestError(f"UNSUPPORTED_SCHEMA_VERSION: {version!r}")
    for field in COUNT_FIELDS:
        value = raw.get(field)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise GanjoorManifestError(f"INVALID_COUNT: {field}")
    poets = raw.get("Poets")
    if not isinstance(poets, list):
        raise GanjoorManifestError("INVALID_POETS: expected an array")
    if len(poets) != raw["PoetsCount"]:
        raise GanjoorManifestError("POET_COUNT_MISMATCH")
    seen_ids: set[int] = set()
    seen_urls: set[str] = set()
    for poet in poets:
        if not isinstance(poet, Mapping):
            raise GanjoorManifestError("INVALID_POET_ENTRY")
        poet_id, nickname, full_url = poet.get("Id"), poet.get("Nickname"), poet.get("FullUrl")
        if isinstance(poet_id, bool) or not isinstance(poet_id, int) or poet_id <= 0:
            raise GanjoorManifestError("INVALID_POET_ID")
        if poet_id in seen_ids:
            raise GanjoorManifestError("DUPLICATE_POET_ID")
        if not isinstance(nickname, str) or not nickname.strip():
            raise GanjoorManifestError("INVALID_POET_NICKNAME")
        if not isinstance(full_url, str):
            raise GanjoorManifestError("INVALID_POET_FULL_URL")
        path_from_full_url(full_url, "category")
        if full_url in seen_urls:
            raise GanjoorManifestError("DUPLICATE_POET_FULL_URL")
        seen_ids.add(poet_id)
        seen_urls.add(full_url)

    templates = raw.get("UrlTemplates")
    if not isinstance(templates, Mapping):
        raise GanjoorManifestError("INVALID_URL_TEMPLATES")
    missing = [name for name in REQUIRED_TEMPLATES if name not in templates]
    if missing:
        raise GanjoorManifestError(f"MISSING_URL_TEMPLATES: {','.join(missing)}")
    for name in REQUIRED_TEMPLATES:
        template = templates[name]
        if not isinstance(template, str) or not template:
            raise GanjoorManifestError(f"INVALID_URL_TEMPLATE: {name}")
        fields = set(re.findall(r"\{([A-Za-z][A-Za-z0-9]*)\}", template))
        if fields != TEMPLATE_FIELDS[name]:
            raise GanjoorManifestError(f"INVALID_URL_TEMPLATE_FIELDS: {name}")
        probe = {field: "1" for field in fields}
        try:
            validate_relative_path(template.format(**probe))
        except (KeyError, ValueError) as exc:
            raise GanjoorManifestError(f"INVALID_URL_TEMPLATE: {name}") from exc

    for field in ("IdIndexShardSize", "PersonIndexShardSize"):
        value = raw.get(field)
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise GanjoorManifestError(f"INVALID_SHARD_SIZE: {field}")
    generated = raw.get("GeneratedAtUtc")
    if not isinstance(generated, str) or not generated.strip():
        raise GanjoorManifestError("MISSING_GENERATION_TIMESTAMP")
    return GanjoorManifest(raw=dict(raw))


def index_shard_paths(ids: list[int], shard_size: int) -> list[int]:
    if isinstance(shard_size, bool) or not isinstance(shard_size, int) or shard_size <= 0:
        raise GanjoorManifestError("INVALID_SHARD_SIZE")
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 0 for value in ids):
        raise GanjoorManifestError("INVALID_INDEX_ID")
    return sorted({value // shard_size for value in ids})


def discover_content_paths(
    manifest: GanjoorManifest,
    fetch_json: Callable[[str], Mapping[str, Any]],
) -> dict[str, list[Any]]:
    """Walk every poet root and category tree; retain source order and reject ambiguity."""
    poet_paths: list[str] = []
    category_paths: list[str] = []
    poem_paths: list[str] = []
    poet_ids: list[int] = []
    category_ids: list[int] = []
    poem_ids: list[int] = []
    poet_refs: list[dict[str, int | str]] = []
    category_refs: list[dict[str, int | str]] = []
    poem_refs: list[dict[str, int | str]] = []
    seen_category_ids: set[int] = set()
    seen_category_paths: set[str] = set()
    seen_poem_ids: set[int] = set()
    seen_poem_paths: set[str] = set()

    queue: list[tuple[int, str, int | None, int | None]] = []
    for poet in manifest.poets:
        full_url = poet["FullUrl"]
        slug = full_url.strip("/").split("/")[0]
        poet_path = manifest.format_path("Poet", poetSlug=slug)
        poet_payload = fetch_json(poet_path)
        if not isinstance(poet_payload, Mapping) or poet_payload.get("Id") != poet["Id"]:
            raise GanjoorManifestError(f"POET_ID_MISMATCH: {poet_path}")
        if poet_payload.get("FullUrl") not in (None, full_url):
            raise GanjoorManifestError(f"POET_URL_MISMATCH: {poet_path}")
        poet_paths.append(poet_path)
        poet_ids.append(poet["Id"])
        poet_refs.append({"id": poet["Id"], "full_url": full_url, "path": poet_path})
        queue.append((
            poet["Id"],
            manifest_content_path(manifest, full_url, "category"),
            None,
            None,
        ))

    cursor = 0
    while cursor < len(queue):
        poet_id, category_path, expected_category_id, expected_parent_id = queue[cursor]
        cursor += 1
        if category_path in seen_category_paths:
            raise GanjoorManifestError(f"CATEGORY_CYCLE_OR_DUPLICATE_PATH: {category_path}")
        seen_category_paths.add(category_path)
        category_payload = fetch_json(category_path)
        if not isinstance(category_payload, Mapping):
            raise GanjoorManifestError(f"INVALID_CATEGORY: {category_path}")
        category_id = category_payload.get("Id")
        if isinstance(category_id, bool) or not isinstance(category_id, int) or category_id <= 0:
            raise GanjoorManifestError(f"INVALID_CATEGORY_ID: {category_path}")
        if category_id in seen_category_ids:
            raise GanjoorManifestError(f"DUPLICATE_CATEGORY_ID: {category_id}")
        if expected_category_id is not None and category_id != expected_category_id:
            raise GanjoorManifestError(f"CATEGORY_ID_MISMATCH: {category_path}")
        if category_payload.get("PoetId") != poet_id:
            raise GanjoorManifestError(f"CATEGORY_POET_MISMATCH: {category_path}")
        expected_parent_values = (None, 0) if expected_parent_id is None else (expected_parent_id,)
        if category_payload.get("ParentId") not in expected_parent_values:
            raise GanjoorManifestError(f"CATEGORY_PARENT_MISMATCH: {category_path}")
        expected_full_url = "/" + category_path.removeprefix("poets/").removesuffix("/_cat.json")
        if category_payload.get("FullUrl") not in (None, expected_full_url):
            raise GanjoorManifestError(f"CATEGORY_URL_MISMATCH: {category_path}")

        seen_category_ids.add(category_id)
        category_ids.append(category_id)
        category_paths.append(category_path)
        category_refs.append({
            "id": category_id,
            "poet_id": poet_id,
            "parent_id": expected_parent_id,
            "full_url": expected_full_url,
            "path": category_path,
        })

        child_categories = category_payload.get("ChildCats", [])
        poems = category_payload.get("Poems", [])
        if not isinstance(child_categories, list) or not isinstance(poems, list):
            raise GanjoorManifestError(f"INVALID_CATEGORY_CHILDREN: {category_path}")
        for child in child_categories:
            if not isinstance(child, Mapping) or not isinstance(child.get("FullUrl"), str):
                raise GanjoorManifestError(f"INVALID_CHILD_CATEGORY: {category_path}")
            child_id = child.get("Id")
            if isinstance(child_id, bool) or not isinstance(child_id, int) or child_id <= 0:
                raise GanjoorManifestError(f"INVALID_CHILD_CATEGORY_ID: {category_path}")
            child_path = manifest_content_path(manifest, child["FullUrl"], "category")
            queue.append((poet_id, child_path, child_id, category_id))
        for poem in poems:
            if not isinstance(poem, Mapping) or not isinstance(poem.get("FullUrl"), str):
                raise GanjoorManifestError(f"INVALID_POEM_REFERENCE: {category_path}")
            poem_id = poem.get("Id")
            if isinstance(poem_id, bool) or not isinstance(poem_id, int) or poem_id <= 0:
                raise GanjoorManifestError(f"INVALID_POEM_ID: {category_path}")
            if poem_id in seen_poem_ids:
                raise GanjoorManifestError(f"DUPLICATE_POEM_ID: {poem_id}")
            poem_path = manifest_content_path(manifest, poem["FullUrl"], "poem")
            if poem_path in seen_poem_paths:
                raise GanjoorManifestError(f"DUPLICATE_POEM_PATH: {poem_path}")
            seen_poem_ids.add(poem_id)
            seen_poem_paths.add(poem_path)
            poem_ids.append(poem_id)
            poem_paths.append(poem_path)
            poem_refs.append({
                "id": poem_id,
                "path": poem_path,
                "full_url": poem["FullUrl"],
                "category_id": category_id,
                "poet_id": poet_id,
            })

    if len(poem_ids) != manifest.poems_count:
        raise GanjoorManifestError(
            f"POEM_COUNT_MISMATCH: expected {manifest.poems_count}, discovered {len(poem_ids)}"
        )
    return {
        "poets": poet_paths,
        "categories": category_paths,
        "poems": poem_paths,
        "poet_ids": poet_ids,
        "category_ids": category_ids,
        "poem_ids": poem_ids,
        "poet_refs": poet_refs,
        "category_refs": category_refs,
        "poem_refs": poem_refs,
    }
