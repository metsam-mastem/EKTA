# VIDE Source Access Policy

| Source | Preferred access | Default retained data | Restrictions |
|---|---|---|---|
| Pinterest | Official API / user-provided references | URLs, permitted metadata, notes | API scopes and platform terms govern; no session scraping |
| Dribbble | Official API / user-provided references | URLs, permitted metadata, notes | Respect API authorization and content rights |
| Freepik / Magnific | Official APIs and licensed downloads | Licensed assets and license receipts | Subscription does not automatically grant model-training rights |
| Figma | Authorized REST API / user files | File metadata, permitted exports, design tokens | Respect file permissions and API scopes |
| Adobe | Authorized Stock/Firefly APIs | Licensed outputs and provenance | Respect product-specific licensing and generation terms |
| Unsplash | Official API or user-provided files | Allowed attribution metadata and references | Do not extract API content into datasets or train ML models on it |
| Public websites | Crawl4AI / Crawlee / Firecrawl through approved policy | Permitted text, metadata, references and evidence | robots, terms, rate limits, domain scope, SSRF and retention policy apply |
| User-provided media | ICI intake | User-authorized files and provenance | File transfer does not establish ownership or redistribution rights |

## Engine licensing

- Crawl4AI: Apache-2.0; deployment pin currently targets upstream 0.9.6. Include required notices/attribution when distributing according to upstream terms.
- Crawlee: Apache-2.0; include license and notice obligations when distributing.
- Firecrawl: primarily AGPL-3.0; no vendoring or modified redistribution without a component-level license and compliance review. Keep the API adapter.
- Pin exact release versions and record repository URL, tag/commit, license, checksum, dependency inventory and review date before production deployment.

## Enforcement

1. Connector declares its policy profile before acquisition.
2. Unknown license or rights status => metadata/reference only; no binary retention or training.
3. User-provided asset => retain only within user-authorized scope.
4. No authentication bypass, DRM circumvention, paywall bypass or private-content scraping.
5. Record source identity, terms URL, retrieval time, attribution and permitted operations.
6. Every dataset export requires a rights manifest and human review.
7. Network egress must deny loopback, private, link-local and cloud metadata destinations; revalidate DNS and redirects.
