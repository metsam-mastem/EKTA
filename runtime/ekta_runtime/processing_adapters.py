"Bounded in-process processing adapters with result and provenance envelopes."
from __future__ import annotations

import base64
import hashlib
import json
import re
import unicodedata
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Protocol

from .processing import ProcessingEngineError, ProcessingEngineRegistry


class ProcessingAdapterError(ValueError):
    """Invalid adapter registration, input, or output."""


@dataclass(frozen=True)
class ProvenanceEvent:
    event_id: str
    event_type: str
    occurred_at: str
    engine_id: str
    engine_version: str
    input_sha256: str
    output_sha256: str
    source_ref: str | None
    actor: str
    status: str


@dataclass(frozen=True)
class ProcessingResult:
    result_id: str
    engine_id: str
    engine_version: str
    status: str
    created_at: str
    input_sha256: str
    output_sha256: str
    output: dict[str, Any]
    provenance: ProvenanceEvent
    side_effects: bool
    execution_mode: str = "in_process"
    _output_snapshot: dict[str, Any] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        if not isinstance(self.side_effects, bool):
            raise ProcessingAdapterError("side_effects must be a boolean declaration")
        snapshot = json.loads(_canonical_json(self.output))
        object.__setattr__(self, "_output_snapshot", snapshot)
        object.__setattr__(self, "output", json.loads(_canonical_json(snapshot)))

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data.pop("_output_snapshot", None)
        data["output"] = json.loads(_canonical_json(self._output_snapshot))
        return data


class ProcessingAdapter(Protocol):
    engine_id: str
    version: str
    side_effects: bool
    side_effects: bool

    def process(self, payload: dict[str, Any]) -> dict[str, Any]: ...


def _canonicalize(value: Any, *, allow_bytes: bool) -> Any:
    if isinstance(value, bytes):
        if not allow_bytes:
            raise ProcessingAdapterError("Bytes are permitted only in input payloads")
        return {"$ekta_internal_type": "bytes", "base64": base64.b64encode(value).decode("ascii")}
    if isinstance(value, dict):
        if any(not isinstance(key, str) for key in value):
            raise ProcessingAdapterError("Object keys must be strings")
        if "$ekta_internal_type" in value:
            raise ProcessingAdapterError("Payload uses a reserved canonicalization key")
        return {key: _canonicalize(item, allow_bytes=allow_bytes) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_canonicalize(item, allow_bytes=allow_bytes) for item in value]
    return value


def _canonical_json(value: Any, *, allow_bytes: bool = False) -> bytes:
    try:
        safe_value = _canonicalize(value, allow_bytes=allow_bytes)
        return json.dumps(safe_value, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ProcessingAdapterError("Payload must be finite JSON-compatible data") from exc


def _sha256(value: Any, *, allow_bytes: bool = False) -> str:
    return hashlib.sha256(
        value if isinstance(value, bytes) else _canonical_json(value, allow_bytes=allow_bytes)
    ).hexdigest()


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def _normalize_text(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold()
    value = value.replace("ي", "ی").replace("ى", "ی").replace("ك", "ک")
    value = "".join(
        char for char in value
        if not (
            unicodedata.category(char).startswith("M")
            and unicodedata.name(char, "").startswith("ARABIC ")
        )
    )
    return re.sub(r"\s+", " ", value).strip()


class TextNormalizationAdapter:
    """Deterministic Persian/Arabic-aware Unicode and whitespace normalization."""
    engine_id = "EKTA-ENG-NORMALIZE"
    version = "0.1.0"
    side_effects = False
    side_effects = False

    def process(self, payload: dict[str, Any]) -> dict[str, Any]:
        value = payload.get("text")
        if not isinstance(value, str):
            raise ProcessingAdapterError("NORMALIZE requires a string field named text")
        normalized = _normalize_text(value)
        return {
            "normalized_text": normalized,
            "character_count": len(normalized),
            "normalization": "NFKC+Persian-Arabic-glyphs+whitespace-v1",
        }


class ProvenanceHashAdapter:
    """Create a content-addressed provenance payload without persisting it."""
    engine_id = "EKTA-ENG-PROVENANCE"
    version = "0.1.0"
    side_effects = False
    side_effects = False

    def process(self, payload: dict[str, Any]) -> dict[str, Any]:
        content = payload.get("content")
        if not isinstance(content, (str, bytes)):
            raise ProcessingAdapterError("PROVENANCE requires string or bytes field content")
        raw = content.encode("utf-8") if isinstance(content, str) else content
        return {
            "content_sha256": hashlib.sha256(raw).hexdigest(),
            "byte_length": len(raw),
        }


class ProcessingAdapterRegistry:
    """Explicit allow-list; catalog metadata never triggers dynamic imports."""
    def __init__(self, engine_registry: ProcessingEngineRegistry,
                 adapters: tuple[ProcessingAdapter, ...] | None = None):
        selected = adapters if adapters is not None else (
            TextNormalizationAdapter(), ProvenanceHashAdapter()
        )
        self._adapters: dict[str, ProcessingAdapter] = {}
        for adapter in selected:
            engine_id = getattr(adapter, "engine_id", None)
            version = getattr(adapter, "version", None)
            if not isinstance(engine_id, str) or not isinstance(version, str):
                raise ProcessingAdapterError("Adapter must declare engine_id and version")
            if not re.fullmatch(r"\d+\.\d+\.\d+", version):
                raise ProcessingAdapterError("Adapter version must use semantic versioning")
            if not callable(getattr(adapter, "process", None)):
                raise ProcessingAdapterError("Adapter must expose a callable process method")
            side_effects = getattr(adapter, "side_effects", None)
            if not isinstance(side_effects, bool):
                raise ProcessingAdapterError("Adapter must explicitly declare side_effects as a boolean")
            if engine_id in self._adapters:
                raise ProcessingAdapterError(f"Duplicate adapter registration: {engine_id}")
            try:
                declaration = engine_registry.get_engine(engine_id)
            except ProcessingEngineError as exc:
                raise ProcessingAdapterError(f"Undeclared engine: {engine_id}") from exc
            if version != declaration.get("version"):
                raise ProcessingAdapterError(f"Adapter version does not match engine declaration: {engine_id}")
            implementation = declaration.get("implementation", {})
            if implementation.get("status") not in {"PARTIAL", "IMPLEMENTED"}:
                raise ProcessingAdapterError(f"Engine is not implemented: {engine_id}")
            execution_mode = declaration.get("execution_mode")
            if execution_mode not in {"deterministic", "read_only"}:
                raise ProcessingAdapterError(f"Engine execution mode is not permitted by this adapter runtime: {engine_id}")
            if side_effects and execution_mode == "read_only":
                raise ProcessingAdapterError(f"Side-effecting adapter cannot register to read-only engine: {engine_id}")
            if declaration.get("risk_class") != "LOW":
                raise ProcessingAdapterError(f"Engine risk class is not permitted by this adapter runtime: {engine_id}")
            self._adapters[engine_id] = adapter

    def list_adapters(self) -> list[dict[str, str]]:
        return [{"engine_id": key, "version": self._adapters[key].version}
                for key in sorted(self._adapters)]

    def run(self, engine_id: str, payload: dict[str, Any], *,
            source_ref: str | None = None, actor: str = "local-user",
            run_id: str | None = None) -> ProcessingResult:
        if not isinstance(engine_id, str) or not engine_id.strip():
            raise ProcessingAdapterError("engine_id must be a non-empty string")
        if not isinstance(payload, dict):
            raise ProcessingAdapterError("Adapter payload must be an object")
        if not isinstance(actor, str) or not actor.strip():
            raise ProcessingAdapterError("Actor must be a non-empty string")
        if source_ref is not None and not isinstance(source_ref, str):
            raise ProcessingAdapterError("source_ref must be a string or None")
        payload_source_ref = payload.get("source_ref")
        if payload_source_ref is not None and not isinstance(payload_source_ref, str):
            raise ProcessingAdapterError("payload source_ref must be a string or None")
        if source_ref is not None and payload_source_ref is not None and source_ref != payload_source_ref:
            raise ProcessingAdapterError("source_ref argument conflicts with payload source_ref")
        effective_source_ref = source_ref if source_ref is not None else payload_source_ref
        if run_id is not None and (not isinstance(run_id, str) or not run_id.strip()):
            raise ProcessingAdapterError("run_id must be a non-empty string or None")
        adapter = self._adapters.get(engine_id)
        if adapter is None:
            raise ProcessingAdapterError(f"No adapter explicitly registered for {engine_id}")
        input_digest = _sha256(payload, allow_bytes=True)
        output = adapter.process(payload)
        if not isinstance(output, dict):
            raise ProcessingAdapterError("Adapter output must be an object")
        output_digest = _sha256(output)
        created_at = _utc_now()
        result_id = run_id or f"EKTA-RUN-{uuid.uuid4().hex[:16].upper()}"
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{2,127}", result_id):
            raise ProcessingAdapterError("run_id has an invalid format")
        event = ProvenanceEvent(
            event_id=f"EKTA-EVT-{uuid.uuid4().hex[:16].upper()}",
            event_type="processing.completed", occurred_at=created_at,
            engine_id=engine_id, engine_version=adapter.version,
            input_sha256=input_digest, output_sha256=output_digest,
            source_ref=effective_source_ref, actor=actor.strip(), status="SUCCEEDED",
        )
        return ProcessingResult(
            result_id=result_id, engine_id=engine_id, engine_version=adapter.version,
            status="SUCCEEDED", created_at=created_at, input_sha256=input_digest,
            output_sha256=output_digest, output=output, provenance=event,
            side_effects=adapter.side_effects,
        )
