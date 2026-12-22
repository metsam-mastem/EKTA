# Takrazm — Website Reconstruction Package

Version: 0.1.0  
Source: https://takrazm.com/  
Repository: EKTA / Website Template Collection

## Scope
A clean-room implementation of a Persian RTL sports-equipment storefront, informed by publicly indexed information about Takrazm. It is not the original site's source code and is not represented as an exact pixel-perfect clone.

Publicly indexed evidence identifies a Persian sports retail catalog covering martial arts, fitness equipment, cardio, gym equipment, CrossFit, yoga and Pilates. Public technology fingerprints report WordPress, WooCommerce, Yoast SEO and WP Rocket. These fingerprints are third-party observations and may not reflect the live deployment at the time of use.

## Package components
- `wordpress/`: WordPress theme with WooCommerce-aware layout hooks.
- `python/`: FastAPI + Jinja2 reference storefront.
- `research/`: evidence register, route inventory and reverse-engineering methodology.
- `tests/`: smoke tests for the Python app.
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
Copy `wordpress/takrazm-reference/` into `wp-content/themes/`, activate it, then install WooCommerce separately for commerce functionality. Create menus in Appearance → Menus and assign the Primary location.

## Important limitations
The source website could not be fetched directly during this run. Its homepage and shop routes were inaccessible to the browser fetcher, and the execution container had no DNS/network access. Therefore, exact typography, spacing, colors, navigation, responsive breakpoints, product-card geometry, checkout behavior and plugin configuration remain unverified. Replace placeholder content and tune the theme only after obtaining authorized screenshots or a local browser-accessible reference.
