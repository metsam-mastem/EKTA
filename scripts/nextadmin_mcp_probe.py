#!/usr/bin/env python3
"""Read-only schema discovery client for the public NextAdmin MCP endpoint.

Install: python -m pip install "mcp>=1.0"
Inspect: python scripts/nextadmin_mcp_probe.py --output build/nextadmin/mcp-schema.json
Call one documented read-only tool:
  python scripts/nextadmin_mcp_probe.py --call-tool list_course_phases --arguments '{}'
"""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
from typing import Any

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

DEFAULT_ENDPOINT = "https://nextadmin.net/mcp"
READ_ONLY_TOOLS = {
    "search_site", "list_categories", "list_articles", "get_article",
    "list_course_phases", "list_lessons", "get_lesson", "lookup_glossary",
    "list_course_resources", "get_cheatsheet", "get_learning_path",
    "get_interview_question", "get_manual_section",
}


def dump_model(value: Any) -> Any:
    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json", exclude_none=True)
    if hasattr(value, "dict"):
        return value.dict(exclude_none=True)
    if isinstance(value, list):
        return [dump_model(item) for item in value]
    if isinstance(value, dict):
        return {key: dump_model(item) for key, item in value.items()}
    return value


async def collect_pages(method: Any, max_pages: int) -> list[Any]:
    items: list[Any] = []
    cursor = None
    for _ in range(max_pages):
        page = await method(cursor=cursor)
        payload = dump_model(page)
        if isinstance(payload, dict):
            for key in ("tools", "resources", "prompts"):
                if key in payload:
                    items.extend(payload[key] or [])
                    break
            cursor = payload.get("nextCursor") or payload.get("next_cursor")
        else:
            values = getattr(page, "tools", None) or getattr(page, "resources", None) or getattr(page, "prompts", None) or []
            items.extend(dump_model(values))
            cursor = getattr(page, "nextCursor", None) or getattr(page, "next_cursor", None)
        if not cursor:
            return items
    raise RuntimeError(f"Pagination exceeded --max-pages={max_pages}; refusing to mark inventory complete.")


async def run(args: argparse.Namespace) -> dict[str, Any]:
    async with streamable_http_client(args.endpoint) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            init = await session.initialize()
            tools = await collect_pages(session.list_tools, args.max_pages)
            resources = await collect_pages(session.list_resources, args.max_pages)
            prompts = await collect_pages(session.list_prompts, args.max_pages)
            report: dict[str, Any] = {
                "endpoint": args.endpoint,
                "server": dump_model(getattr(init, "serverInfo", None) or getattr(init, "server_info", None)),
                "protocolVersion": getattr(init, "protocolVersion", None) or getattr(init, "protocol_version", None),
                "tools": tools,
                "resources": resources,
                "prompts": prompts,
                "readOnlyAllowlist": sorted(READ_ONLY_TOOLS),
                "inventoryComplete": True,
            }
            if args.call_tool:
                if args.call_tool not in READ_ONLY_TOOLS:
                    raise ValueError(f"Tool is not in the documented read-only allowlist: {args.call_tool}")
                arguments = json.loads(args.arguments)
                if not isinstance(arguments, dict):
                    raise ValueError("--arguments must decode to a JSON object")
                report["toolCall"] = {
                    "name": args.call_tool,
                    "arguments": arguments,
                    "result": dump_model(await session.call_tool(args.call_tool, arguments)),
                }
            return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", default=DEFAULT_ENDPOINT)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--max-pages", type=int, default=100)
    parser.add_argument("--call-tool", choices=sorted(READ_ONLY_TOOLS))
    parser.add_argument("--arguments", default="{}", help="JSON object for the selected read-only tool")
    args = parser.parse_args()
    if args.max_pages < 1:
        parser.error("--max-pages must be >= 1")
    report = asyncio.run(run(args))
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\\n", encoding="utf-8")
        print(f"Wrote {args.output} ({len(rendered.encode('utf-8'))} bytes)")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
