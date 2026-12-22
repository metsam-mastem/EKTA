import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from systems.VIDE.runtime.crawler_fabric import (
    CrawlRequest, Crawl4AIAdapter, FirecrawlAdapter, CrawlerFabric,
    validate_target_url, CrawlPolicyError,
)

class CrawlerFabricTests(unittest.TestCase):
    def test_rejects_non_http_scheme(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("file:///etc/passwd", ["example.com"])

    def test_rejects_private_ip_literal(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("http://127.0.0.1/admin", ["127.0.0.1"])

    def test_requires_domain_scope(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("https://example.com", ["other.example"])

    def test_accepts_exact_allowlisted_host(self):
        self.assertEqual(validate_target_url("https://example.com/a", ["example.com"]), "https://example.com/a")

    def test_crawl4ai_payload_is_bounded_and_browser_rendered(self):
        request = CrawlRequest("https://example.com", max_pages=7, max_depth=2)
        payload = Crawl4AIAdapter.build_payload(request)
        self.assertEqual(payload["urls"], ["https://example.com"])
        self.assertEqual(payload["crawler_config"]["params"]["max_pages"], 7)
        self.assertEqual(payload["crawler_config"]["params"]["deep_crawl_strategy"]["params"]["max_depth"], 2)

    def test_firecrawl_adapter_uses_v2_scrape_and_no_cookie_headers(self):
        request = CrawlRequest("https://example.com", max_pages=1)
        adapter = FirecrawlAdapter("http://127.0.0.1:3002", api_key="secret")
        with patch.object(adapter, "_post", return_value={"data":{"markdown":"ok"}}) as post:
            result = adapter.crawl(request)
        self.assertEqual(result["pages"][0]["markdown"], "ok")
        args, _ = post.call_args
        self.assertEqual(args[0], "/v2/scrape")
        self.assertNotIn("Cookie", args[1])

    def test_auto_fallback_only_on_service_failure(self):
        class Broken:
            def crawl(self, request): raise ConnectionError("offline")
        class Working:
            def crawl(self, request): return {"engine":"firecrawl","pages":[]}
        fabric = CrawlerFabric(primary=Broken(), fallback=Working())
        result = fabric.crawl(CrawlRequest("https://example.com"), allowed_domains=["example.com"])
        self.assertEqual(result["engine"], "firecrawl")

if __name__ == "__main__":
    unittest.main()
