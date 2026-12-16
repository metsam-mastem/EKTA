# Ganjoor source-ingestion package

این بسته مستقل در این مسیر نگهداری می‌شود و با سایر حوزه‌های EKTA ادغام محتوایی نمی‌شود.

محتویات:
- scripts/download_ganjoor_zips.py: دریافت مستقیم ZIP مخازن عمومی Ganjoor و تولید manifest.
- scripts/parse_zips_to_sources.py: استخراج ایمن ZIP، SHA-256 و گزارش ممیزی.
- docs/: راهنمای استخراج و منابع.

این commit فقط ابزارها و مستندات را ثبت می‌کند؛ هیچ ZIP یا دیتاست خارجی در این commit دانلود نشده است. متن اجرایی schema.sql و build_ganjoor_omni.py در ورودی ارائه نشده و عمداً ساخته نشده‌اند. فایل AGENTS.md و Workflowهای ریشه EKTA نیز بازنویسی یا کپی نشده‌اند.

خروجی‌های دانلود و استخراج در زیرشاخه‌های همین بسته قرار می‌گیرند تا از منابع دیگر EKTA مستقل بمانند.
