from __future__ import annotations

import unittest

from repository_intelligence_adapters.route import (
    InputRejected,
    build_plan,
    classify_url,
    normalize_url,
)


class UrlNormalizationTests(unittest.TestCase):
    def test_normalizes_host_and_removes_fragment_and_query(self):
        self.assertEqual(
            normalize_url("https://GitHub.com/owner/repo?token=redacted#readme"),
            "https://github.com/owner/repo",
        )

    def test_rejects_non_https(self):
        with self.assertRaises(InputRejected):
            normalize_url("http://github.com/owner/repo")

    def test_rejects_embedded_credentials(self):
        with self.assertRaises(InputRejected):
            normalize_url("https://token@example.com/repo")

    def test_rejects_private_ip(self):
        with self.assertRaises(InputRejected):
            normalize_url("https://127.0.0.1/admin")

    def test_rejects_local_host(self):
        with self.assertRaises(InputRejected):
            normalize_url("https://service.internal/api")


class UrlClassificationTests(unittest.TestCase):
    def test_github_repository(self):
        result = classify_url("https://github.com/owner/repo")
        self.assertEqual(result["resource_type"], "github_repository")
        self.assertEqual(result["identity"], "owner/repo")

    def test_github_file_revision(self):
        result = classify_url("https://github.com/owner/repo/blob/abc123/src/main.py")
        self.assertEqual(result["resource_type"], "github_file_or_directory")
        self.assertEqual(result["revision"], "abc123")
        self.assertEqual(result["path"], "src/main.py")

    def test_raw_github_refs_heads_path(self):
        result = classify_url("https://raw.githubusercontent.com/reacher-z/Awesome-REA/refs/heads/main/docs/repositories/native-analysis.md")
        self.assertEqual(result["resource_type"], "github_raw_file")
        self.assertEqual(result["revision"], "main")
        self.assertEqual(result["path"], "docs/repositories/native-analysis.md")

    def test_npm_package(self):
        result = classify_url("https://www.npmjs.com/package/gitpick")
        self.assertEqual(result["resource_type"], "npm_package")
        self.assertEqual(result["identity"], "gitpick")

    def test_pypi_package(self):
        result = classify_url("https://pypi.org/project/repowiki/")
        self.assertEqual(result["resource_type"], "pypi_package")
        self.assertEqual(result["identity"], "repowiki")

    def test_gitmcp_endpoint(self):
        result = classify_url("https://gitmcp.io/owner/repo")
        self.assertEqual(result["resource_type"], "repository_context_mcp")
        self.assertEqual(result["identity"], "owner/repo")

    def test_apify_actor(self):
        result = classify_url("https://apify.com/theguide/gitmcp-universal-repository-processor")
        self.assertEqual(result["resource_type"], "repository_processor_actor")
        self.assertEqual(result["identity"], "theguide/gitmcp-universal-repository-processor")

    def test_ai_native_landscape_entry(self):
        result = classify_url("https://landscape.jimmysong.io/projects/codebase-memory-mcp/")
        self.assertEqual(result["resource_type"], "ecosystem_catalog_entry")
        self.assertEqual(result["identity"], "codebase-memory-mcp")

    def test_algolia_git2txt_documentation_route(self):
        result = classify_url("https://docsearch.algolia.com/mcp/docs/repo/addyosmani/git2txt")
        self.assertEqual(result["resource_type"], "documentation_repository_entry")
        self.assertEqual(result["identity"], "addyosmani/git2txt")


class RoutingPlanTests(unittest.TestCase):
    def test_auto_routes_packages_without_installing(self):
        plan = build_plan(["https://pypi.org/project/repowiki"])
        item = plan["sources"][0]
        self.assertEqual(item["task"], "package-review")
        self.assertIn("NO_AUTOMATIC_INSTALL", item["approval_gates"])
        self.assertEqual(item["execution_status"], "PLANNED_NOT_EXECUTED")

    def test_auto_routes_apify_with_paid_gate(self):
        plan = build_plan(["https://apify.com/theguide/gitmcp-universal-repository-processor"])
        self.assertIn("PAID_ACTOR_APPROVAL", plan["sources"][0]["approval_gates"])

    def test_digest_route_includes_git2txt_as_benchmark(self):
        plan = build_plan(["https://github.com/owner/repo"], task="digest")
        self.assertIn("rka.git2txt", plan["sources"][0]["cross_check_adapters"])

    def test_gitpick_route_requires_dry_run_and_no_overwrite(self):
        plan = build_plan(["https://github.com/owner/repo"], task="selective-acquisition")
        gates = plan["sources"][0]["approval_gates"]
        self.assertIn("DRY_RUN_REQUIRED", gates)
        self.assertIn("NO_OVERWRITE", gates)

    def test_landscape_route_cross_checks_upstream(self):
        plan = build_plan(["https://landscape.jimmysong.io/projects/mcp/"])
        self.assertIn("LANDSCAPE_CLAIMS_CROSSCHECK_UPSTREAM", plan["sources"][0]["approval_gates"])

    def test_algolia_route_requires_connectivity_verification(self):
        plan = build_plan(["https://docsearch.algolia.com/mcp/docs/repo/addyosmani/git2txt"])
        self.assertIn("DOCSEARCH_ROUTE_CONNECTIVITY_NOT_VERIFIED", plan["sources"][0]["approval_gates"])

    def test_codebase_memory_mutations_are_gated(self):
        plan = build_plan(["https://github.com/owner/repo"], task="architecture")
        self.assertIn("CODEBASE_MEMORY_MUTATING_TOOLS_DISABLED_BY_DEFAULT", plan["sources"][0]["approval_gates"])

    def test_all_user_supplied_source_types_are_classified(self):
        urls = [
            "https://github.com/abhigyanpatwari/GitNexus",
            "https://raw.githubusercontent.com/reacher-z/Awesome-REA/refs/heads/main/docs/repositories/native-analysis.md#1",
            "https://deepwiki.com",
            "https://zread.ai",
            "https://apify.com/theguide/gitmcp-universal-repository-processor",
            "https://www.npmjs.com/package/gitpick?__cf_chl_rt_tk=redacted#keywords#1",
            "https://landscape.jimmysong.io/projects/gitnexus/#1",
            "https://landscape.jimmysong.io/projects/chrome-devtools-mcp/",
            "https://landscape.jimmysong.io/projects/mcp/",
            "https://landscape.jimmysong.io/projects/codebase-memory-mcp/",
            "https://docsearch.algolia.com/mcp/docs/repo/addyosmani/git2txt#1",
        ]
        plan = build_plan(urls)
        self.assertEqual(plan["source_count"], 11)
        self.assertEqual(plan["rejected_count"], 0)
        self.assertTrue(all(not row["unregistered_adapter_ids"] for row in plan["sources"]))

    def test_no_unregistered_adapter_ids(self):
        plan = build_plan([
            "https://github.com/owner/repo",
            "https://github.com/owner/repo",
        ], task="impact")
        self.assertEqual(plan["sources"][0]["unregistered_adapter_ids"], [])

    def test_rejects_unsafe_and_keeps_safe_inputs(self):
        plan = build_plan([
            "http://github.com/owner/repo",
            "https://github.com/owner/repo",
        ])
        self.assertEqual(plan["source_count"], 1)
        self.assertEqual(plan["rejected_count"], 1)

    def test_deduplicates_normalized_urls(self):
        plan = build_plan([
            "https://github.com/owner/repo#readme",
            "https://github.com/owner/repo",
        ])
        self.assertEqual(plan["source_count"], 1)


if __name__ == "__main__":
    unittest.main()
