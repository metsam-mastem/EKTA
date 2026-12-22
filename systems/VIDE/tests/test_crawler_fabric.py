import unittest
from unittest.mock import patch

from systems.VIDE.runtime.crawler_fabric import (
    CrawlRequest, Crawl4AIAdapter, FirecrawlAdapter, CrawlerFabric,
    validate_target_url, CrawlPolicyError, CrawlServiceError,
)

class CrawlerFabricTests(unittest.TestCase):
    def test_rejects_non_http_scheme(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("file:///etc/passwd", ["example.com"])

    def test_rejects_private_ip_literal(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("http://127.0.0.1/admin", ["127.0.0.1"])

    def test_rejects_embedded_credentials(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("https://user:pass@example.com", ["example.com"])

    def test_requires_domain_scope(self):
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("https://example.com", ["other.example"])

    def test_accepts_exact_allowlisted_host(self):
        self.assertEqual(validate_target_url("https://example.com/a", ["example.com"]), "https://example.com/a")

    def test_accepts_subdomain_but_not_suffix_spoof(self):
        self.assertEqual(validate_target_url("https://docs.example.com", ["example.com"]), "https://docs.example.com")
        with self.assertRaises(CrawlPolicyError):
            validate_target_url("https://notexample.com", ["example.com"])

    def test_crawl4ai_payload_is_bounded_and_browser_rendered(self):
        payload = Crawl4AIAdapter.build_payload(CrawlRequest("https://example.com", max_pages=7, max_depth=2))
        strategy = payload["crawler_config"]["params"]["deep_crawl_strategy"]
        self.assertEqual(strategy["params"]["max_pages"], 7)
        self.assertEqual(strategy["params"]["max_depth"], 2)
        self.assertFalse(strategy["params"]["include_external"])

    def test_firecrawl_adapter_uses_v2_scrape(self):
        adapter = FirecrawlAdapter("http://127.0.0.1:3002", api_key="secret")
        request = CrawlRequest("https://example.com", max_pages=1)
        with patch.object(adapter, "_post", return_value={"data":{"markdown":"ok"}}) as post:
            result = adapter.crawl(request)
        self.assertEqual(result["pages"][0]["markdown"], "ok")
        self.assertEqual(post.call_args.args[0], "/v2/scrape")
        self.assertNotIn("cookies", post.call_args.args[1])

    def test_auto_fallback_only_on_retryable_service_failure(self):
        class Broken:
            engine = "crawl4ai"
            def crawl(self, request): raise CrawlServiceError("offline", retryable=True)
        class Working:
            engine = "firecrawl"
            def crawl(self, request): return {"engine":"firecrawl","pages":[]}
        fabric = CrawlerFabric(primary=Broken(), fallback=Working())
        result = fabric.crawl(CrawlRequest("https://example.com", max_pages=1), ["example.com"])
        self.assertEqual(result["engine"], "firecrawl")
        self.assertEqual(result["fallback_from"], "crawl4ai")

    def test_never_falls_back_on_non_retryable_service_failure(self):
        class Denied:
            def crawl(self, request): raise CrawlServiceError("forbidden", retryable=False)
        class Working:
            def crawl(self, request): return {"engine":"firecrawl","pages":[]}
        with self.assertRaises(CrawlServiceError):
            CrawlerFabric(primary=Denied(), fallback=Working()).crawl(
                CrawlRequest("https://example.com", max_pages=1), ["example.com"]
            )

    def test_firecrawl_cannot_silently_run_deep_crawl(self):
        with self.assertRaises(CrawlPolicyError):
            FirecrawlAdapter().crawl(CrawlRequest("https://example.com", max_pages=5))

    def test_crawl4ai_advanced_endpoints_are_explicit(self):
        adapter = Crawl4AIAdapter("http://127.0.0.1:11235", token="secret")
        request = CrawlRequest("https://example.com", max_pages=1)
        for path, method, expected in [
            ("/md", "markdown", {"url":"https://example.com"}),
            ("/html", "html", {"url":"https://example.com"}),
            ("/screenshot", "screenshot", {"url":"https://example.com"}),
            ("/pdf", "pdf", {"url":"https://example.com"}),
        ]:
            with patch.object(adapter, "_post", return_value={"success":True}) as post:
                getattr(adapter, method)(request)
            self.assertEqual(post.call_args.args[0], path)
            self.assertEqual(post.call_args.args[1]["url"], expected["url"])

    def test_crawl4ai_job_lifecycle(self):
        adapter = Crawl4AIAdapter("http://127.0.0.1:11235", token="secret")
        with patch.object(adapter, "_post", return_value={"task_id":"crawl_123"}) as post:
            job = adapter.submit_crawl_job("https://example.com", max_pages=5, max_depth=2)
        self.assertEqual(job["task_id"], "crawl_123")
        self.assertEqual(post.call_args.args[0], "/crawl/job")
        with patch.object(adapter, "_get", return_value={"status":"completed"}) as get:
            status = adapter.job_status("crawl_123")
        self.assertEqual(status["status"], "completed")
        self.assertEqual(get.call_args.args[0], "/job/crawl_123")

    def test_firecrawl_map_and_async_crawl(self):
        adapter = FirecrawlAdapter("http://127.0.0.1:3002", api_key="secret")
        with patch.object(adapter, "_post", return_value={"links":["https://example.com/a"]}) as post:
            result = adapter.map("https://example.com", allowed_domains=["example.com"], limit=12)
        self.assertEqual(result["links"][0], "https://example.com/a")
        self.assertEqual(post.call_args.args[0], "/v2/map")
        with patch.object(adapter, "_post", return_value={"id":"job_123"}) as post:
            job = adapter.start_crawl("https://example.com", allowed_domains=["example.com"], limit=15, max_depth=2)
        self.assertEqual(job["id"], "job_123")
        self.assertEqual(post.call_args.args[0], "/v2/crawl")
        self.assertFalse(post.call_args.args[1]["allowExternalLinks"])

    def test_job_id_path_injection_is_rejected(self):
        adapter = Crawl4AIAdapter()
        with self.assertRaises(CrawlPolicyError):
            adapter.job_status("../secret")

if __name__ == "__main__":
    unittest.main()
