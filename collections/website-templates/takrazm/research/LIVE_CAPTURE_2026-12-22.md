# Live Site Capture — Takrazm
Date: 2026-12-22
Target: https://takrazm.com/
Method: public rendered-page capture and read-only HTML extraction via Firecrawl.
Purpose: evidence for clean-room reconstruction; not authorization to reuse protected assets.

## Captured screenshots
Genuine browser-rendered captures. Signed hosting URLs expire around 2026-12-29 17:05 UTC; these are temporary evidence links, not permanent binary repository assets.

| Page | Viewport | Capture |
|---|---:|---|
| Homepage | 1440 × 1000 | [Desktop](https://storage.googleapis.com/firecrawl-scrape-media/screenshot-aff3128b-dcfb-4012-a659-fa67ccbfac5b.jpeg) |
| Homepage | 390 × 844 | [Mobile](https://storage.googleapis.com/firecrawl-scrape-media/screenshot-c209a98f-2ccc-4a5e-84de-ef33be78c0eb.jpeg) |
| Shop archive | 1440 × 1000 | [Shop](https://storage.googleapis.com/firecrawl-scrape-media/screenshot-9884b31f-1fa1-4d81-a65a-dc866f09e5f0.jpeg) |
| Category: تجهیزات ایمنی | 1440 × 1000 | [Category](https://storage.googleapis.com/firecrawl-scrape-media/screenshot-af0aa8df-012c-4dbb-949e-aca8dacaba01.jpeg) |
| Product: فوم رولر | 1440 × 1000 | [Product](https://storage.googleapis.com/firecrawl-scrape-media/screenshot-c15d3bc3-aa0c-46a6-a05a-29606dc4168a.jpeg) |
| Homepage additional | 1365 × 900 | [Additional](https://storage.googleapis.com/firecrawl-scrape-media/screenshot-11ef5c83-4418-4665-b6d9-27f8a726a674.jpeg) |

## Verified page facts
- Homepage, shop archive, category archive and product detail pages were publicly retrievable.
- Shop archive reports 1–30 of 5,695 results on the captured page.
- Category archive تجهیزات ایمنی displays child categories with counts: gloves 278, shin guards 60, headgear 55, mouth guards 21, bandages 40, plus additional categories.
- Product detail فوم رولر displays a multi-image gallery, short description, tabs for description / additional information / reviews, variable attributes for length and color, and related products.
- Product archive cards expose image, title, price, add-to-cart action and product detail links.
- Public page HTML exposes an Elementor-built header region with logo, product search, account/profile link, mini-cart and hierarchical WordPress navigation.
- Search widget markup uses the dgwt-wcas / Fibosearch class family.
- Responsive header markup includes a mobile menu toggle and separate desktop/mobile visibility rules.

## Observed brand tokens
| Token | Extracted value |
|---|---|
| Brand label | فروشگاه ورزشی تک رزم |
| Primary | #EC1B21 |
| Accent/link | #FF0000 |
| Secondary action (homepage extraction) | #3BC171 |
| Background | #EEEEEE |
| Primary text | #000000 |
| Body font family | Iran Yekan |
| Base spacing unit | 4px |
| Input radius | 10px |
| Button radius | 15px |
| Logo | [Public logo asset](https://takrazm.com/wp-content/uploads/2024/10/takrazm-logo-mobile.png) |

Font-family and logo URLs are observations only. Do not redistribute proprietary font files or copy brand assets into the template package without permission.

## Technology evidence
- WordPress / WooCommerce routes and product taxonomies are directly observable.
- Elementor markup is directly observable in the page header.
- Fibosearch markup is directly observable in the search component.
- A previous third-party technology fingerprint reported Yoast SEO and WP Rocket; not independently confirmed in the HTML captures; medium confidence only.

## Known gaps
- Exact computed CSS values, breakpoint thresholds, header pixel dimensions and interaction states have not yet been measured with a live DevTools session.
- The full site was not crawled exhaustively. Map results provide route candidates, not proof every URL is current.
- Cart, checkout, account login and search submission were not exercised.
- Screenshots are temporarily hosted and must be exported to durable binary storage before being considered archived repository evidence.
