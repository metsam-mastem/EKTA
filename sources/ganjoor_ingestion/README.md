# Ganjoor source-ingestion package

این بسته مستقل در این مسیر نگهداری می‌شود و با سایر حوزه‌های EKTA ادغام محتوایی نمی‌شود.

محتویات:
- scripts/download_ganjoor_zips.py: دریافت مستقیم ZIP مخازن عمومی Ganjoor و تولید manifest.
- scripts/parse_zips_to_sources.py: استخراج ایمن ZIP، SHA-256 و گزارش ممیزی.
- docs/: راهنمای استخراج و منابع.

این commit فقط ابزارها و مستندات را ثبت می‌کند؛ هیچ ZIP یا دیتاست خارجی در این commit دانلود نشده است. متن اجرایی schema.sql و build_ganjoor_omni.py در ورودی ارائه نشده و عمداً ساخته نشده‌اند. فایل AGENTS.md و Workflowهای ریشه EKTA نیز بازنویسی یا کپی نشده‌اند.

خروجی‌های دانلود و استخراج در زیرشاخه‌های همین بسته قرار می‌گیرند تا از منابع دیگر EKTA مستقل بمانند.

## Acquisition scope

The downloader discovers the live public repository list for the `ganjoor` GitHub organization (73 repositories were returned on 2026-12-16) and also attempts the separately listed historical candidate `srazi/Saaghar`. It includes archived organization repositories unless `--skip-archived` is supplied.

The dated discovery snapshot is in `docs/REPOSITORY_INVENTORY_2026-12-16.md`. GitHub's aggregate repository-size metadata for that snapshot is approximately 2.68 GiB; this is not a measured archive download total.

## Local execution

From the EKTA repository root:

```bash
python sources/ganjoor_ingestion/scripts/download_ganjoor_zips.py --workers 4
python sources/ganjoor_ingestion/scripts/parse_zips_to_sources.py
python -m unittest discover -s tests -p 'test_ganjoor_source_ingestion.py' -v
```

Raw ZIPs and extracted source files remain under `sources/ganjoor_ingestion/` and are not automatically committed to Git. Review source licenses and redistribution rights before publishing any upstream payload.
