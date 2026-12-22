# VIDE Source Access Policy

| Source | Preferred access | Default retained data | Restrictions |
|---|---|---|---|
| Pinterest | Official API / user-provided references | URLs, permitted metadata, notes | API scopes and platform terms govern; no session scraping |
| Dribbble | Official API / user-provided references | URLs, permitted metadata, notes | Respect API authorization and content rights |
| Freepik / Magnific | Official APIs and licensed downloads | Licensed assets and license receipts | Subscription does not automatically grant model-training rights |
| Figma | Authorized REST API / user files | File metadata, permitted exports, design tokens | Respect file permissions and API scopes |
| Adobe | Authorized Stock/Firefly APIs | Licensed outputs and provenance | Respect product-specific licensing and generation terms |
| Unsplash | Official API or user-provided files | Allowed attribution metadata and references | Do not extract API content into datasets or train ML models on it |

## Enforcement

1. Connector must declare its policy profile before acquisition.
2. Unknown license or rights status => metadata/reference only; no binary retention or training.
3. User-provided asset => retain only within user-authorized scope.
4. No authentication bypass, DRM circumvention, paywall bypass or private-content scraping.
5. Record terms URL, retrieval time, source identity, attribution and permitted operations.
6. Every dataset export requires a rights manifest and human review.
