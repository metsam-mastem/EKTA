# Takrazm — Website Reconstruction Package

Version: 0.2.0  
Source: https://takrazm.com/  
Repository: EKTA / Website Template Collection

## Scope
A clean-room implementation of a Persian RTL sports retail site, informed by real rendered-page captures and public HTML extraction. This is a reusable reference implementation, not the original site's source code and not a claim of pixel-perfect parity.

## Verified live observations
- WordPress and WooCommerce product/category routes are directly observable.
- Elementor header markup, a hierarchical WordPress navigation menu and Fibosearch (dgwt-wcas) search markup are directly observable.
- The captured shop archive reports 1–30 of 5,695 results.
- The inspected category page exposes nested category tiles and item counts.
- The inspected product detail page exposes a multi-image gallery, description / additional information / reviews tabs, variable attributes (length and color), and related products.
- Branding extraction observed #EC1B21 primary, #FF0000 accent, #EEEEEE background, Iran Yekan body font and 4px spacing unit.

Full evidence, screenshot links, viewport dimensions, known gaps and provenance are recorded in [LIVE_CAPTURE_2026-12-22.md](research/LIVE_CAPTURE_2026-12-22.md), with the normalized page model in [PAGE_MODEL.md](research/PAGE_MODEL.md).

## Package components
- `wordpress/takrazm-reference/`: WordPress theme with WooCommerce integration, responsive header, search, account/cart links, hierarchical menu, category grid and latest products on the front page.
- `python/`: FastAPI + Jinja2 multi-page reference storefront with home, shop/search, category and product routes.
- `research/`: evidence register, route inventory, capture records, brand tokens and repeatable reverse-engineering workflow.
- `tests/`: Python smoke tests.
- `manifest.json`: machine-readable package metadata.

## Run Python version
```bash
cd python
python -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
uvicorn takrazm.app:app --reload
```
Open http://127.0.0.1:8000

## Install WordPress theme
Copy `wordpress/takrazm-reference/` into `wp-content/themes/`, activate it, install WooCommerce separately, create a Primary menu in Appearance → Menus, and configure a site logo. The theme uses native WooCommerce product/category APIs; product catalog data is not bundled.

## Verification
- Python smoke tests: PASS (6/6 in local isolated test run).
- PHP syntax lint: PASS for functions.php, header.php and front-page.php.
- WordPress runtime and WooCommerce integration: NOT RUN.
- Screenshot pixel-diff / visual parity: NOT RUN.
- Checkout and payment flows: NOT RUN.

## Limitations
The screenshot files are currently hosted as signed temporary capture links; desktop and mobile captures expire around 2026-12-29 17:05–17:10 UTC. The images have not yet been exported as durable binary files into the repository. Exact computed CSS geometry and interaction states require a browser DevTools measurement pass. Do not copy Takrazm's logo, proprietary font files, product photography or page copy into a redistributed theme without permission.
