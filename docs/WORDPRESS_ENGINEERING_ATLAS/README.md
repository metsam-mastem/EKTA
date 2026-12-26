# EKTA WordPress Engineering Atlas (WPEA)

**Atlas ID:** EKTA-ATL-000013  
**Version:** 0.1.0  
**Status:** DOCUMENTED (scope and source inventory); implementation and live downloads are not yet validated.  
**Canonical owner:** `docs/WORDPRESS_ENGINEERING_ATLAS/`

## Mission

Build an evidence-led, reusable engineering atlas for the WordPress ecosystem: core, extension APIs, themes, block editor, hosting/runtime, operations, security, data migration, integrations and commercial delivery. The atlas is a knowledge and engineering workbench, not a copy of WordPress.org and not a bundle of third-party binaries.

## Scope map

| ID | Domain | Coverage |
|---|---|---|
| WPEA-CORE | Core runtime | bootstrap, request lifecycle, hooks, options, users, content, database, filesystem |
| WPEA-API | APIs and extension contracts | Actions/Filters, REST API, XML-RPC, application passwords, metadata, cron, capabilities |
| WPEA-PLUGIN | Plugin engineering | plugin lifecycle, architecture, packaging, dependencies, tests, security, release |
| WPEA-THEME | Theme engineering | classic/block themes, templates, template parts, theme.json, child themes, patterns |
| WPEA-BLOCK | Block editor | Gutenberg, block.json, block APIs, editor packages, Interactivity API, patterns |
| WPEA-OPS | Runtime and operations | PHP, web server, database, object/page cache, CDN, Docker, CI/CD, WP-CLI |
| WPEA-SEC | Security and privacy | threat model, hardening, identity, authorization, secrets, supply chain, incident response |
| WPEA-DATA | Data and recovery | schema, export/import, backup/restore, migration, multisite, media |
| WPEA-COMM | Commerce and products | WooCommerce, payments, subscriptions, membership, LMS, marketplace, headless commerce |
| WPEA-UX | Experience and accessibility | design systems, editor experience, responsive design, RTL/i18n, WCAG |
| WPEA-TEST | Quality engineering | PHPUnit, WP_UnitTestCase, Playwright, E2E, PHPCS, PHPStan, performance |
| WPEA-ECOSYSTEM | Ecosystem intelligence | WordPress.org directories, package registries, hosting, managed services, governance, licensing |

## System architecture

```text
EKTA
├── Atlas of Atlases registry (identity and navigation)
├── Software Intelligence Atlas (software identity and comparison)
├── WPEA knowledge model
│   ├── concepts / patterns / procedures / ADRs
│   ├── source catalog + provenance + license metadata
│   ├── compatibility and dependency matrices
│   └── evidence and validation records
├── WPEA resource acquisition
│   ├── official source adapters
│   ├── release metadata and checksums
│   └── local artifact cache (not committed by default)
└── Future execution adapters
    ├── WordPress Playground / wp-env / Docker
    ├── WP-CLI
    ├── Composer / npm
    └── GitHub Actions / deployment targets
```

WPEA is a specialist atlas inside EKTA's existing modular-monolith knowledge environment. External runtimes remain independent processes behind adapters; do not turn the atlas into a microservice deployment.

## Core engineering topics

1. **Core internals:** bootstrap sequence, loading order, request routing, query lifecycle, template hierarchy, hooks, database abstraction, object cache, filesystem.
2. **Extension model:** plugin headers, activation/deactivation/uninstall, dependency declaration, settings, custom post types, taxonomies, metadata, roles/capabilities, REST endpoints.
3. **Theme model:** classic themes, block themes, theme.json, templates, template parts, patterns, styles, child themes, localization.
4. **Block editor:** Gutenberg monorepo, block registration, static/dynamic rendering, block supports, data stores, editor packages, Interactivity API.
5. **Operations:** PHP compatibility, MariaDB/MySQL, Apache/Nginx, PHP-FPM, TLS, cron, backups, caching, CDN, observability, deployment and rollback.
6. **Security:** nonce limitations, capability checks, sanitization, validation, escaping, SQL safety, SSRF, XSS, CSRF, uploads, secrets, supply-chain and patch management.
7. **Data lifecycle:** export/import, WXR, database migrations, URL replacement, media references, multisite, restore drills and disaster recovery.
8. **Commerce:** WooCommerce is a separate product/plugin ecosystem; payment gateways, tax, shipping, subscriptions and marketplace modules require their own licensing and threat reviews.
9. **Headless and integration:** REST API, GraphQL (third-party), webhooks, authentication, decoupled front ends, mobile clients and external services.
10. **Quality:** coding standards, unit/integration/E2E tests, accessibility, load tests, profiling, compatibility matrix and release gates.

## Source and artifact policy

- Canonical sources and repository URLs are recorded in [sources.json](sources.json).
- Use official upstream release endpoints or repository tags. Resolve the exact version before acquisition.
- Do not commit full WordPress core distributions, plugin/theme ZIPs, vendor trees, node_modules, database dumps, credentials or customer content into Git.
- Downloaded artifacts belong in a local cache or approved external artifact store; retain URL, version, retrieval timestamp, SHA-256, license, source commit/tag and verification status.
- Never mirror a third-party plugin/theme without confirming its license and redistribution terms. WordPress.org availability does not automatically grant unrestricted redistribution.
- Keep source repositories as external references/submodules only after a deliberate size, update and license decision. Prefer pinned source references and reproducible acquisition scripts.
- Do not run downloaded PHP or installer packages automatically. Review, scan and test in an isolated disposable environment first.

## Status semantics

Use EKTA's evidence vocabulary. A source being listed means DISCOVERED, not DOWNLOADED. A download means ACQUIRED, not VERIFIED. A passing schema check does not mean runtime compatibility. Mark unavailable tests NOT RUN and environmental restrictions BLOCKED.

## Initial delivery boundary

This v0.1.0 commit establishes the atlas identity, scope, source catalog, resource policy and a safe acquisition utility. It does not claim exhaustive coverage of every plugin/theme, a complete mirror, a production WordPress runtime, or a tested installation. Follow-up research should expand the catalog in bounded, source-backed batches.

## Official entry points

- [WordPress Developer Resources](https://developer.wordpress.org/)
- [Core source: wordpress-develop](https://github.com/WordPress/wordpress-develop)
- [Gutenberg source](https://github.com/WordPress/gutenberg)
- [Plugin Handbook](https://developer.wordpress.org/plugins/)
- [Theme Handbook](https://developer.wordpress.org/themes/)
- [Block Editor Handbook](https://developer.wordpress.org/block-editor/)
- [REST API Handbook](https://developer.wordpress.org/rest-api/)
- [WP-CLI](https://wp-cli.org/)
- [WordPress Playground](https://wordpress.org/playground/)
