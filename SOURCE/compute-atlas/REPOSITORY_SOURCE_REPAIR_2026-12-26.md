# ممیزی اصلاح مجموعهٔ ۵۰ مخزن — 2026-12-26

## وضعیت و دامنه

این گزارش، اصلاح انتخاب منبع و اعتبارسنجی اولیهٔ آرشیو جایگزین را ثبت می‌کند. ممیزی محتوایی بایت‌به‌بایت تمام ۵۰ مخزن هنوز در GitHub Actions اجرا و تأیید نشده است؛ وضعیت آن در این گزارش **NOT RUN** باقی می‌ماند.

## مورد کنارگذاشته‌شده از مجموعهٔ سورس

| شناسه | Commit | اندازهٔ آرشیو | فایل عادی | طبقه‌بندی |
|---|---|---:|---:|---|
| `yocto-poky` | `5c2b3d184065b0a15695bad7db455ef65653e4c6` | 3,033 B | 2 | `METADATA_ONLY` |

بررسی مستقیم Git tree همان Commit نشان داد که فقط دو Blob با نام‌های `.gitignore` و `README` وجود دارد. بنابراین آرشیو دریافت‌شده با Commit منطبق است و خراب نیست؛ اما این مخزن در آن Revision یک snapshot سورس واقعی نیست و نقش راهنمای دریافت اجزای جداگانه را دارد. README به `bitbake`، `openembedded-core`، `meta-yocto` و `yocto-docs` ارجاع می‌دهد.

این ورودی از بستهٔ ۵۰ سورس کنار گذاشته شد و در `superseded_entries` دفتر ثبت حفظ شد. فایل اصلی در Artifact خام GitHub حذف نشده است.

## منبع جایگزین دریافت‌شده

| فیلد | مقدار |
|---|---|
| شناسه | `openembedded-core` |
| مخزن | `openembedded/openembedded-core` |
| Commit | `176ee54aaf44248135a8e87238b8553f54318f36` |
| اندازهٔ آرشیو TAR.GZ | 6,158,567 B |
| SHA-256 | `10067d67a8aed10263d728f5b5f71011d26cc2715ad84dfe62577ce62f862f22` |
| فایل‌های عادی | 5,040 |
| Symlink | 22 |
| حجم محتوای فایل‌های عادی پس از بازکردن | 23,593,761 B |
| وضعیت مجوز | `NOASSERTION`؛ بررسی دستی مجوز لازم است |

آرشیو جایگزین از GitHub دریافت شد، تعداد فایل‌ها و symlinkها با Git tree همان Commit تطبیق داده شد، مسیرهای عضو TAR بررسی شدند و SHA-256 محاسبه شد. این نتیجه فقط سلامت snapshot و تطبیق ساختار را ثابت می‌کند؛ بررسی امنیتی کد یا build هنوز انجام نشده است.

OpenEmbedded-Core لایهٔ اصلی metadata و recipeها است؛ به‌تنهایی تمام اجزای یک محیط کامل Yocto را شامل نمی‌شود. مستندات جاری Yocto ابزار `bitbake-setup` را روش توصیه‌شدهٔ راه‌اندازی معرفی می‌کنند و تصریح می‌کنند که این ابزار در مخزن BitBake نگهداری می‌شود. برای همین دو مخزن مکمل به فهرست کشف منابع اضافه شدند، اما هنوز جزو بستهٔ ۵۰تایی نیستند:

| منبع مکمل | Commit بررسی‌شده | فایل عادی | Symlink | وضعیت |
|---|---|---:|---:|---|
| `openembedded/bitbake` | `ef4632f054810f1f1e33333da5de621dff2ac849` | 664 | 2 | `DISCOVERED` |
| `yoctoproject/meta-yocto` | `723daa0e4d7d71ab5125bddccc710998bf04f8e2` | 54 | 3 | `DISCOVERED` |

این دو منبع در `repository-set.json` ثبت شده‌اند، اما هنوز دریافت و هش‌گذاری نشده‌اند؛ بنابراین در حجم ۳٫۱۴۴ GiB مجموعهٔ ۵۰تایی محاسبه نشده‌اند. مخزن `openembedded/bitbake` آینهٔ GitHub است و upstream رسمی آن در `git.openembedded.org` معرفی شده است.

## تغییر دفتر ثبت ۵۰ مخزن

| شاخص | قبل | بعد | اختلاف |
|---|---:|---:|---:|
| تعداد منابع | 50 | 50 | 0 |
| حجم آرشیوها | 3,369,550,719 B | 3,375,706,253 B | +6,155,534 B |
| حجم دودویی | 3.138 GiB | 3.144 GiB | +0.006 GiB |

محاسبهٔ تغییر حجم:
`3,375,706,253 - 3,369,550,719 = 6,155,534 B`

این مقدار، مجموع بایت آرشیوهای منبع است؛ نه اندازهٔ نهایی دو ZIP بسته‌بندی‌شده.

## سیاست پاک‌سازی و نگهداشت

- آرشیو metadata-only مربوط به `yocto-poky` از مجموعهٔ ۵۰ سورس کنار گذاشته شد؛ رکورد و دلیل کنارگذاری در دفتر ثبت باقی است.
- نسخهٔ جایگزین `openembedded-core` با Commit و SHA-256 مشخص وارد مجموعه شد.
- نسخهٔ placeholder قدیمی Ardour نیز طبق رکورد قبلی با snapshot نوع `GIT_WORKTREE` جایگزین شده است.
- هیچ Artifact اصلی GitHub حذف یا بازنویسی نشده است.
- حذف فایل‌های هم‌محتوا از داخل snapshotهای مخازن انجام نمی‌شود؛ ممکن است فایل‌های تکراری بین دو مخزن مستقل برای build یا provenance لازم باشند.
- فایل‌های صفر‌بایت فقط گزارش می‌شوند و تا بررسی معنایی حذف نمی‌شوند.
- در بستهٔ کامل Artifactها فقط ZIPهای کاملاً یکسان بر اساس SHA-256 قابل حذف از نسخهٔ تجمیعی هستند؛ شناسه‌های حذف‌شده در Manifest نگهداری می‌شوند.

## وضعیت آزمون‌ها

| کنترل | وضعیت |
|---|---|
| دریافت آرشیو OpenEmbedded-Core | PASS |
| SHA-256 آرشیو جایگزین | PASS |
| تطبیق 5,040 فایل و 22 symlink با Git tree | PASS |
| اصلاح دفتر ثبت و allowlist به 50 شناسهٔ منطبق | PASS |
| ممیزی محتوایی بایت‌به‌بایت تمام 50 مخزن | NOT RUN |
| ممیزی محتوایی تمام Artifactهای Actions | IN PROGRESS — run 51994472267، اجرای ترتیبی ۱۰ بخش برای رعایت سقف GITHUB_TOKEN |
| انتشار دو ZIP مجموعهٔ ۵۰ مخزن | NOT RUN |
| انتشار ده ZIP مجموعهٔ کامل Artifactها | NOT RUN |


## فهرست ۵۰ مخزن باقی‌مانده

فهرست زیر از allowlist نهایی استخراج شده است؛ شناسهٔ `yocto-poky` در آن نیست و `openembedded-core` جایگزین شده است:

`aider`, `ardour`, `blender`, `cadquery`, `comfyui`, `diffusers`, `duckdb`, `executorch`, `faust`, `ffmpeg`, `freecad`, `gmsh`, `godot`, `gstreamer`, `huggingface-hub`, `kicad-source-mirror`, `langgraph`, `llama.cpp`, `mcp-python-sdk`, `mlt`, `mujoco`, `nextpnr`, `ngspice`, `numpy`, `onnxruntime`, `opencascade`, `opencolorio`, `opencv`, `openembedded-core`, `openexr`, `openfoam`, `openimageio`, `openroad`, `openroad-flow`, `opentimelineio`, `openusd`, `paraview`, `piper1-gpl`, `polars`, `pydantic-ai`, `pytorch`, `qdrant`, `scipy`, `sentence-transformers`, `sympy`, `tesseract`, `transformers`, `verilator`, `whisper.cpp`, `yosys`.
