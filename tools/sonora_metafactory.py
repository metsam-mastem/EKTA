#!/usr/bin/env python3
"""SONORA MetaFactory starter: scaffold and validate agent/character JSON records.

Standard-library only. Generates drafts; it does not execute agents or generate audio.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sonora"

def slug(value: str) -> str:
    value = re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")
    if not value:
        raise ValueError("name must contain ASCII letters or digits")
    return value

def write_new(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(f"refusing to overwrite: {path}")
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path.relative_to(ROOT))

def character(args):
    key = slug(args.name)
    payload = {
      "id": f"sonora.character.{key}", "name": args.name, "status": "draft",
      "fictional_or_authorized": "fictional-original", "role": [args.role],
      "persona": {"traits": [], "values": ["originality", "collaboration"], "boundaries": ["no impersonation", "respect rights and consent"]},
      "creative_identity": {"domains": [args.role], "influences": [], "original_vocabulary": []},
      "visual_brief": {"silhouette": "", "palette": [], "wardrobe": "", "distinctive_features": []},
      "voice": {"type": "original-synthetic", "consent_reference": None},
      "rights": {"creator": "EKTA SONORA", "usage_scope": "internal draft", "likeness_clearance": "not-applicable-original"}
    }
    write_new(DATA / "characters" / f"{key}.json", payload)

def agent(args):
    key = slug(args.name)
    payload = {
      "id": f"sonora.agent.{key}", "name": args.name, "squad": args.squad,
      "mission": args.mission, "tools": [], "permission_tier": "T0",
      "human_approval": ["publication", "external-actions"]
    }
    write_new(DATA / "agents" / f"{key}.json", payload)

def validate(args):
    path = Path(args.path)
    if not path.is_absolute():
        path = (ROOT / path).resolve()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if args.kind == "character":
            required = ["id","name","status","fictional_or_authorized","role","persona","creative_identity","visual_brief","rights"]
            prefix = "sonora.character."
        else:
            required = ["id","name","squad","mission","tools","permission_tier"]
            prefix = "sonora.agent."
        missing = [key for key in required if key not in data]
        if missing:
            raise ValueError("missing fields: " + ", ".join(missing))
        if not str(data["id"]).startswith(prefix):
            raise ValueError(f"id must start with {prefix}")
        if args.kind == "agent" and data["permission_tier"] not in {"T0","T1","T2","T3","T4"}:
            raise ValueError("invalid permission_tier")
        print(f"VALID (structural starter checks): {path}")
    except Exception as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        raise SystemExit(1)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("new-character")
    c.add_argument("--name", required=True); c.add_argument("--role", required=True)
    c.set_defaults(func=character)
    a = sub.add_parser("new-agent")
    a.add_argument("--name", required=True); a.add_argument("--squad", required=True); a.add_argument("--mission", required=True)
    a.set_defaults(func=agent)
    v = sub.add_parser("validate")
    v.add_argument("--kind", choices=["agent","character"], required=True); v.add_argument("path")
    v.set_defaults(func=validate)
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
