# EKTA StickerForge — Local-first Sticker Production Studio

[فارسی](#فارسی) · [Architecture](ARCHITECTURE.md) · [Operations](OPERATIONS.md) · [Sources](REFERENCES.md)

StickerForge is the reproducible, local-first asset pipeline for authoring, importing, validating and exporting sticker collections. Git remains the source of truth; generated binaries are build artifacts and are not committed by default.

## Current implementation

- Editable SVG source and deterministic PNG sheet export (existing Nerdy Rainbow Space pack).
- Raster import into a pack manifest with per-item provenance fields.
- Canonical transparent 512×512 PNG masters.
- Export targets: Telegram-ready static PNGs, WhatsApp-oriented WebP interchange files, social-media canvas presets, and A4 print-sheet PDF.
- Local CLI; no network calls, accounts, API keys or cloud dependency.
- Build report records targets and output count.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r tools/stickers/requirements.txt
python tools/stickers/stickerforge.py init work/my-pack --name "My Sticker Pack"
python tools/stickers/stickerforge.py add work/my-pack ./my-art.png --title "Hello" --creator "Me" --permission "created-by-me"
python tools/stickers/stickerforge.py build work/my-pack --out dist/my-pack --targets all
```

You can add multiple images with repeated `add` commands. Preserve transparency in source PNGs for best results.

## Output map

- `masters/*.png`: transparent 512×512 canonical masters.
- `telegram/*.png`: static PNGs for the Telegram sticker workflow; publish through the official @Stickers bot.
- `whatsapp/*.webp`: 512×512 lossless WebP and a descriptive pack manifest. This is not a directly installable Android/iOS application.
- `social/*.png`: individual compositions for Instagram story/post/landscape, Facebook post, X post and Discord emoji.
- `print/*-print-sheet.pdf`: A4 contact/print sheet; printer scaling and physical cut lines still need print-shop review.
- `build-report.json`: machine-readable build summary.

## Image inspiration and AI adapters

The import command accepts raster image inputs. It does not claim to reproduce an image or perform AI generation. Future adapters can connect local image models, segmentation/background removal, vector tracing and vision-language models behind explicit interfaces. See [Architecture](ARCHITECTURE.md). Only use source images you own or have permission to adapt; record source, creator, permission and transformations. Do not imitate protected characters, logos or living artists' signature styles without authorization.

## Platform limits

Telegram publishing, WhatsApp pack installation, iOS sticker extensions, Android keyboard/IME integration and social account publishing are separate platform integrations. This repository currently produces useful interchange assets; it does not install keyboards, publish to accounts, or bypass app-specific validation. Platform requirements change, so check the official links in [References](REFERENCES.md) before release.

## فارسی

StickerForge زیرسامانه تولید استیکر EKTA است: ورودی تصویری را به بسته ساخت‌یافته تبدیل می‌کند، نسخه مادر شفاف می‌سازد و خروجی‌های مناسب گردش‌کار تلگرام، واتساپ، شبکه‌های اجتماعی و چاپ تولید می‌کند. اجرای هسته محلی است و به API یا اینترنت وابسته نیست.

**مرز شفاف قابلیت‌ها:** ورودی تصویر و بسته‌بندی/تبدیل خروجی پیاده‌سازی شده؛ تولید تصویر با مدل هوش مصنوعی، حذف پس‌زمینه هوشمند، نصب مستقیم در کیبورد و انتشار خودکار در حساب‌ها هنوز Adapter/اپلیکیشن جداگانه می‌خواهند. خروجی واتساپ یک بسته تبادلی است، نه APK نصب‌شونده. Telegram PNGها نیز باید از مسیر رسمی منتشر شوند.

## Quality and rights

Every pack should have a human-reviewed preview, provenance, permission status, readable contrast, transparent-edge inspection, target-size checks and a release manifest. Never treat a successful file conversion as proof of platform acceptance.
