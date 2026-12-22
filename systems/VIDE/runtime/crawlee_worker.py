"""Optional Crawlee Python worker with HTTP and browser execution modes.

Install with: pip install 'crawlee[playwright]>=1.11,<2'
For browser mode: playwright install chromium
No proxy rotation, stealth mode, credentials or session reuse is enabled.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

try:
    from .crawler_fabric import CrawlPolicyError, validate_target_url
except ImportError:  # Direct script execution from this directory.
    from crawler_fabric import CrawlPolicyError, validate_target_url


async def run_crawl(url: str, output: Path, max_pages: int, max_depth: int, mode: str) -> int:
    try:
        from crawlee.crawlers import BeautifulSoupCrawler, BeautifulSoupCrawlingContext
        from crawlee.crawlers import PlaywrightCrawler, PlaywrightCrawlingContext
    except ImportError:
        print(json.dumps({"status": "BLOCKED", "reason": "Install crawlee[playwright]>=1.11,<2"}), file=sys.stderr)
        return 2

    parsed = urlsplit(url)
    validate_target_url(url, [parsed.hostname or ""])

    if mode == "http":
        crawler = BeautifulSoupCrawler(
            max_requests_per_crawl=max_pages,
            max_crawl_depth=max_depth,
            max_request_retries=2,
            respect_robots_txt_file=True,
            configure_logging=True,
        )

        @crawler.router.default_handler
        async def handle_http(context: BeautifulSoupCrawlingContext) -> None:
            soup = context.soup
            title_node = soup.title
            title = title_node.get_text(" ", strip=True) if title_node else ""
            body_text = soup.get_text(" ", strip=True)
            await context.push_data({
                "url": context.request.url,
                "title": title[:1000],
                "text": body_text[:200_000],
                "depth": getattr(context.request, "crawl_depth", 0),
                "engine": "crawlee-http",
            })
            await context.enqueue_links(strategy="same-hostname")

    else:
        crawler = PlaywrightCrawler(
            headless=True,
            max_requests_per_crawl=max_pages,
            max_crawl_depth=max_depth,
            max_request_retries=2,
            max_session_rotations=0,
            use_session_pool=False,
            retry_on_blocked=False,
            respect_robots_txt_file=True,
            configure_logging=True,
        )

        @crawler.router.default_handler
        async def handle_browser(context: PlaywrightCrawlingContext) -> None:
            title = await context.page.title()
            try:
                body_text = await context.page.locator("body").inner_text(timeout=10_000)
            except Exception:
                body_text = ""
            await context.push_data({
                "url": context.request.url,
                "title": title[:1000],
                "text": body_text[:200_000],
                "depth": getattr(context.request, "crawl_depth", 0),
                "engine": "crawlee-playwright",
            })
            await context.enqueue_links(strategy="same-hostname")

    await crawler.run([url])
    dataset = await crawler.get_data()
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")
    temporary.write_text(json.dumps(dataset.items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(output)
    print(json.dumps({"status": "PASS", "engine": "crawlee-" + mode, "pages": len(dataset.items), "output": str(output)}))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="VIDE bounded Crawlee worker")
    parser.add_argument("url")
    parser.add_argument("--output", type=Path, default=Path(".vide/crawlee-results.json"))
    parser.add_argument("--max-pages", type=int, default=20)
    parser.add_argument("--max-depth", type=int, default=1)
    parser.add_argument("--mode", choices=("http", "browser"), default="http")
    args = parser.parse_args(argv)
    if not 1 <= args.max_pages <= 500 or not 0 <= args.max_depth <= 5:
        parser.error("max-pages must be 1..500 and max-depth must be 0..5")
    return asyncio.run(run_crawl(args.url, args.output, args.max_pages, args.max_depth, args.mode))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CrawlPolicyError as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}), file=sys.stderr)
        raise SystemExit(3)
