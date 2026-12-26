"""Provider-neutral HTTP gateway for VIDE crawling engines."""
from __future__ import annotations

import ipaddress
import json
import os
import re
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


class CrawlPolicyError(ValueError):
    """A target or crawl request violates the declared acquisition policy."""


class CrawlServiceError(RuntimeError):
    """A configured crawler service failed."""

    def __init__(self, message: str, retryable: bool = False):
        self.retryable = retryable
        super().__init__(message)


@dataclass(frozen=True)
class CrawlRequest:
    url: str
    max_pages: int = 20
    max_depth: int = 1
    timeout_seconds: int = 120
    include_screenshots: bool = False

    def __post_init__(self):
        if not 1 <= self.max_pages <= 500:
            raise CrawlPolicyError("max_pages must be between 1 and 500")
        if not 0 <= self.max_depth <= 5:
            raise CrawlPolicyError("max_depth must be between 0 and 5")
        if not 5 <= self.timeout_seconds <= 600:
            raise CrawlPolicyError("timeout_seconds must be between 5 and 600")


def validate_target_url(url: str, allowed_domains: list[str] | tuple[str, ...]) -> str:
    """Validate HTTP(S), reject embedded credentials/private IPs and enforce host scope.

    This is an intake guard, not a complete SSRF boundary. Production workers
    must also enforce DNS/IP validation and redirect checks at network egress.
    """
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise CrawlPolicyError("Only absolute HTTP(S) URLs are accepted")
    if parsed.username or parsed.password:
        raise CrawlPolicyError("URLs containing embedded credentials are rejected")
    host = parsed.hostname.rstrip(".").lower()
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        address = None
    if address is not None and not address.is_global:
        raise CrawlPolicyError("Non-public IP targets are blocked")
    normalized = {item.rstrip(".").lower() for item in allowed_domains if item.strip()}
    if not normalized:
        raise CrawlPolicyError("An explicit allowed_domains policy is required")
    if not any(host == item or host.endswith("." + item) for item in normalized):
        raise CrawlPolicyError("Target host is outside the configured domain allowlist")
    return url


def _json_post(base_url: str, path: str, payload: dict, token: str | None, timeout: int):
    endpoint = base_url.rstrip("/") + path
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    request = Request(endpoint, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise CrawlServiceError(
            f"Crawler endpoint returned HTTP {exc.code}",
            retryable=exc.code in {500, 502, 503, 504},
        ) from None
    except (URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        raise CrawlServiceError(f"Crawler endpoint failed: {type(exc).__name__}", retryable=True) from None


def _json_get(base_url: str, path: str, token: str | None, timeout: int = 60):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    request = Request(base_url.rstrip("/") + path, headers=headers, method="GET")
    try:
        with urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise CrawlServiceError(
            f"Crawler endpoint returned HTTP {exc.code}",
            retryable=exc.code in {500, 502, 503, 504},
        ) from None
    except (URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        raise CrawlServiceError(f"Crawler endpoint failed: {type(exc).__name__}", retryable=True) from None


def _validate_job_id(job_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,160}", job_id or ""):
        raise CrawlPolicyError("Invalid crawler job identifier")
    return job_id


class Crawl4AIAdapter:
    engine = "crawl4ai"

    def __init__(self, base_url: str | None = None, token: str | None = None):
        self.base_url = base_url or os.getenv("VIDE_CRAWL4AI_URL", "http://127.0.0.1:11235")
        self.token = token if token is not None else os.getenv("CRAWL4AI_API_TOKEN")

    def _post(self, path: str, payload: dict, timeout: int = 120):
        return _json_post(self.base_url, path, payload, self.token, timeout)

    def _get(self, path: str, timeout: int = 60):
        return _json_get(self.base_url, path, self.token, timeout)

    @staticmethod
    def build_payload(request: CrawlRequest) -> dict:
        deep_strategy = None
        if request.max_pages > 1:
            deep_strategy = {
                "type": "BFSDeepCrawlStrategy",
                "params": {
                    "max_depth": request.max_depth,
                    "max_pages": request.max_pages,
                    "include_external": False,
                },
            }
        params = {
            "stream": False,
            "cache_mode": "enabled",
            "word_count_threshold": 20,
            "exclude_external_links": True,
            "check_robots_txt": True,
        }
        if deep_strategy:
            params["deep_crawl_strategy"] = deep_strategy
        return {
            "urls": [request.url],
            "browser_config": {"type": "BrowserConfig", "params": {"headless": True}},
            "crawler_config": {"type": "CrawlerRunConfig", "params": params},
        }

    def crawl(self, request: CrawlRequest) -> dict:
        result = self._post("/crawl", self.build_payload(request), request.timeout_seconds)
        pages = result.get("results", result.get("data", [])) if isinstance(result, dict) else []
        if isinstance(pages, dict):
            pages = [pages]
        normalized = []
        for page in pages if isinstance(pages, list) else []:
            if not isinstance(page, dict):
                continue
            markdown = page.get("markdown", "")
            if isinstance(markdown, dict):
                markdown = markdown.get("fit_markdown") or markdown.get("raw_markdown") or ""
            normalized.append({
                "url": page.get("url") or page.get("requested_url") or request.url,
                "title": (page.get("metadata") or {}).get("title", ""),
                "markdown": markdown if isinstance(markdown, str) else "",
                "metadata": page.get("metadata") or {},
                "links": page.get("links") or {},
                "success": bool(page.get("success", True)),
                "engine": self.engine,
            })
        return {"engine": self.engine, "pages": normalized}

    def markdown(self, request: CrawlRequest) -> dict:
        return self._post("/md", {"url": request.url}, request.timeout_seconds)

    def html(self, request: CrawlRequest) -> dict:
        return self._post("/html", {"url": request.url}, request.timeout_seconds)

    def screenshot(self, request: CrawlRequest, wait_seconds: int = 2) -> dict:
        if not 0 <= wait_seconds <= 30:
            raise CrawlPolicyError("screenshot wait must be between 0 and 30 seconds")
        return self._post("/screenshot", {"url": request.url, "screenshot_wait_for": wait_seconds}, request.timeout_seconds)

    def pdf(self, request: CrawlRequest) -> dict:
        return self._post("/pdf", {"url": request.url}, request.timeout_seconds)

    def execute_js(self, request: CrawlRequest, scripts: list[str]) -> dict:
        if not scripts or len(scripts) > 10 or any(not isinstance(item, str) or len(item) > 2000 for item in scripts):
            raise CrawlPolicyError("Provide 1..10 bounded JavaScript snippets")
        return self._post("/execute_js", {"url": request.url, "scripts": scripts}, request.timeout_seconds)

    def submit_crawl_job(self, url: str, max_pages: int = 100, max_depth: int = 2) -> dict:
        request = CrawlRequest(url, max_pages=max_pages, max_depth=max_depth)
        payload = self.build_payload(request)
        payload["crawler_config"]["params"]["stream"] = False
        return self._post("/crawl/job", payload, request.timeout_seconds)

    def submit_llm_job(self, url: str, question: str, provider: str | None = None, schema: dict | None = None) -> dict:
        if not question.strip() or len(question) > 4000:
            raise CrawlPolicyError("LLM extraction question must contain 1..4000 characters")
        payload = {"url": url, "q": question, "cache": True}
        if provider:
            payload["provider"] = provider
        if schema:
            payload["schema"] = json.dumps(schema, ensure_ascii=False)
        return self._post("/llm/job", payload, 300)

    def job_status(self, task_id: str) -> dict:
        return self._get("/job/" + quote(_validate_job_id(task_id), safe=""))

    def health(self) -> dict:
        return _json_get(self.base_url, "/health", None, 10)

    def mcp_schema(self) -> dict:
        return self._get("/mcp/schema")


class FirecrawlAdapter:
    engine = "firecrawl"

    def __init__(self, base_url: str | None = None, api_key: str | None = None):
        self.base_url = base_url or os.getenv("VIDE_FIRECRAWL_URL", os.getenv("FIRECRAWL_API_URL", "http://127.0.0.1:3002"))
        self.api_key = api_key if api_key is not None else os.getenv("FIRECRAWL_API_KEY")

    def _post(self, path: str, payload: dict, timeout: int = 120):
        return _json_post(self.base_url, path, payload, self.api_key, timeout)

    def _get(self, path: str, timeout: int = 60):
        return _json_get(self.base_url, path, self.api_key, timeout)

    def crawl(self, request: CrawlRequest) -> dict:
        if request.max_pages != 1:
            raise CrawlPolicyError("Firecrawl scrape fallback supports one page; use Crawl4AI or Crawlee for deep crawl")
        result = self._post(
            "/v2/scrape",
            {"url": request.url, "formats": ["markdown", "links", "metadata"]},
            request.timeout_seconds,
        )
        data = result.get("data", result) if isinstance(result, dict) else {}
        return {"engine": self.engine, "pages": [{
            "url": request.url,
            "title": (data.get("metadata") or {}).get("title", ""),
            "markdown": data.get("markdown", ""),
            "metadata": data.get("metadata") or {},
            "links": data.get("links") or [],
            "success": bool(result.get("success", True)) if isinstance(result, dict) else True,
            "engine": self.engine,
        }]}

    def map(self, url: str, allowed_domains: list[str], limit: int = 100) -> dict:
        if not 1 <= limit <= 5000:
            raise CrawlPolicyError("map limit must be between 1 and 5000")
        validate_target_url(url, allowed_domains)
        return self._post("/v2/map", {"url": url, "limit": limit, "includeSubdomains": False}, 120)

    def start_crawl(self, url: str, allowed_domains: list[str], limit: int = 100, max_depth: int = 2) -> dict:
        if not 1 <= limit <= 500 or not 0 <= max_depth <= 5:
            raise CrawlPolicyError("crawl limit must be 1..500 and depth 0..5")
        validate_target_url(url, allowed_domains)
        payload = {
            "url": url,
            "limit": limit,
            "maxDiscoveryDepth": max_depth,
            "allowExternalLinks": False,
            "allowSubdomains": False,
            "scrapeOptions": {"formats": ["markdown", "links", "metadata"]},
        }
        return self._post("/v2/crawl", payload, 120)

    def crawl_status(self, job_id: str) -> dict:
        return self._get("/v2/crawl/" + quote(_validate_job_id(job_id), safe=""))

    def batch_scrape(self, urls: list[str], allowed_domains: list[str]) -> dict:
        if not urls or len(urls) > 100:
            raise CrawlPolicyError("batch scrape requires 1..100 URLs")
        for url in urls:
            validate_target_url(url, allowed_domains)
        return self._post("/v2/batch/scrape", {"urls": urls, "formats": ["markdown", "links", "metadata"]}, 300)

    def batch_status(self, job_id: str) -> dict:
        return self._get("/v2/batch/scrape/" + quote(_validate_job_id(job_id), safe=""))


class CrawlerFabric:
    """Crawl4AI primary; Firecrawl fallback only for retryable service failures."""

    def __init__(self, primary=None, fallback=None):
        self.primary = primary or Crawl4AIAdapter()
        self.fallback = fallback or FirecrawlAdapter()

    def crawl(self, request: CrawlRequest, allowed_domains: list[str]) -> dict:
        validate_target_url(request.url, allowed_domains)
        try:
            return self.primary.crawl(request)
        except CrawlPolicyError:
            raise
        except CrawlServiceError as exc:
            if not exc.retryable or request.max_pages != 1:
                raise
        except (ConnectionError, TimeoutError):
            if request.max_pages != 1:
                raise
        result = self.fallback.crawl(request)
        result["fallback_from"] = getattr(self.primary, "engine", "primary")
        return result
