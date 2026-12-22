# EKTA Ecosystem Dashboard — Specification

## Purpose

یک Control Plane خوانا برای مشاهده سلامت و روابط اکوسیستم؛ داشبورد نباید تنها محل نگهداری داده یا تنها راه اجرای سرویس‌ها باشد.

## صفحات

1. Overview: شمار مخازن، پروژه‌ها، وضعیت CI، هشدارهای Backup و بلوغ.
2. Repository Explorer: جست‌وجو، فیلتر، مالک، نوع، visibility، maturity و lifecycle.
3. Project Forest: رابطه محصول، سرویس، موتور، کتابخانه و ابزار.
4. Knowledge Forest: مفهوم، اطلس، منبع و ارتباط با پیاده‌سازی.
5. Dependency Graph: وابستگی مستقیم/غیرمستقیم، نسخه و چرخه اثر.
6. Service Health: health/readiness، latency، error rate و uptime.
7. Build & Release: workflowها، artifactها، نسخه‌ها و provenance.
8. Backup Center: آخرین backup، checksum، restore-test و وضعیت تأیید.
9. Security Center: آسیب‌پذیری، license risk، secret incident و permission drift.
10. AI/Agent Center: وضعیت مدل‌ها و Agentها، policy و execution logs.
11. Hardware Lab: دستگاه، board revision، firmware، BOM و test evidence.
12. Roadmap: milestones، blockers، progress و owner.

## Canonical data

Dashboard باید از Registryها و APIهای canonical بخواند؛ داده‌های موجود در EKTA taxonomy و registries نباید در داشبورد دوباره تعریف شوند.

## Minimum viable dashboard

مرحله اول فقط Repository Registry، Manifest status، CI status، backup status و dependency links را نمایش دهد. اجرای command یا deploy از داشبورد تا زمان تکمیل permission model غیرفعال بماند.

## Offline mode

- Cache محلی read-only برای metadata.
- Export/import امضاشده Registry.
- نمایش آخرین sync timestamp.
- مشخص کردن داده stale و offline.
- عدم ذخیره tokenهای GitHub در مخزن یا فایل عمومی.
