# EKTA Git Ecosystem

> وضعیت: معماری و بسته مستنداتی اولیه ثبت‌شده؛ اجرای مهاجرت و پشتیبان‌گیری هنوز تأیید نشده است.

## پیکربندی مصوب

- Scope: `full`
- Organization: `single`
- Migration: `archive`
- Execution: `hybrid`
- قانون ایمنی: تا زمانی که همه پشتیبان‌ها ایجاد، مستقل نگهداری و بازیابی آزمایش نشده‌اند، هیچ مخزنی حذف یا آرشیو نهایی نمی‌شود.

## هدف

تبدیل GitHub به لایه مدیریت کد و همکاری در یک اکوسیستم فناوری مستقل، ماژولار، قابل اجرا به‌صورت محلی و قابل حمل؛ شامل دانش، نرم‌افزار، سرویس‌ها، موتورهای تخصصی، AI، سخت‌افزار و محصولات.

## نقشه اسناد

- [منشور و اصول](CHARTER.md)
- [معماری کلان](ARCHITECTURE.md)
- [برنامه ممیزی، پشتیبان‌گیری و مهاجرت](MIGRATION_AND_BACKUP.md)
- [فهرست اولیه مخازن موجود](REPOSITORY_INVENTORY.yml)
- [قرارداد Manifest](REPOSITORY_MANIFEST.schema.json)
- [Registry اولیه](REGISTRY.yml)
- [کارخانه تولید پروژه](PROJECT_FACTORY.md)
- [CI/CD و کنترل کیفیت](CI_CD.md)
- [مشخصات داشبورد](DASHBOARD_SPEC.md)
- [راهنمای عملیات](OPERATIONS_RUNBOOK.md)
- [کنترل چرخه عمر Repository](REPOSITORY_CONTROL.md) — CLI محلی و Bridge فقط‌خواندنی برای فهرست و بازرسی مخازن؛ ایجاد و حذف مشروط از CLI
- [Git Remote Connectivity](../GIT_REMOTE_CONNECTIVITY.md) — مدیریت Remoteهای SSH/HTTPS، احراز هویت واگذارشده به Git، عملیات Fetch/Push با تأیید صریح و راه‌اندازی Termux
- [ثبت پیوستگی این جلسه](CHAT_SESSION_ARCHIVE_2026-12-19.md)

## واقعیت فعلی

مخزن `metsam-mastem/EKTA` از قبل یک پایگاه دانش و پروژه چنددامنه‌ای موجود است. این بسته افزایشی است و نباید ساختارها، Taxonomyها، Registries یا قراردادهای معتبر موجود را تکرار یا جایگزین کند. قبل از افزودن هر Registry اجرایی، باید آن را با registries و schemas موجود تطبیق داد.

## وضعیت اجرا

| مورد | وضعیت |
|---|---|
| بررسی اتصال GitHub | انجام شد |
| فهرست اولیه مخازن قابل مشاهده | انجام شد؛ 25 مخزن در یک صفحه |
| بررسی ساختار سطح بالای EKTA | انجام شد |
| مستندات این طرح | ثبت در این مسیر |
| کنترل چرخه عمر Repository | CLI محلی و قرارداد مجوزها در Branch مستقل؛ آزمون CI در انتظار PR |
| نسخه پشتیبان مستقل و قابل بازیابی | در انتظار اجرا |
| ممیزی کامل هر مخزن، PR، Issue، Release و LFS | در انتظار |
| ایجاد Organization واحد | در انتظار اقدام مالک؛ اتصال فعلی عضویت سازمانی نشان نداد |
| آرشیو مخازن قدیمی | ممنوع تا تأیید پشتیبان |
| حذف مخزن | ممنوع و خارج از این مرحله |

## نقطه شروع

ابتدا `REPOSITORY_INVENTORY.yml` را به‌عنوان فهرست اولیه در نظر بگیرید؛ این فایل ممیزی محتوا یا تأیید سلامت مخازن نیست. اجرای بعدی باید اطلاعات زنده هر مخزن، شاخه‌ها، تگ‌ها، PRها، Issues، Releases، Actions، LFS، Submodules و مجوزها را تکمیل کند.


## Latest audit and operational tooling

- [Repository portfolio audit (2026-12-19)](REPOSITORY_AUDIT_2026-12-19.md)
- [Backup tooling instructions](BACKUP_TOOLING.md)
- Backup runner: `tools/git-ecosystem/backup_repositories.sh`
- Verification runner: `tools/git-ecosystem/verify_backup.sh`
- CI workflow: `.github/workflows/ekta-git-ecosystem.yml`

The audit is read-only. Backup scripts must be run on an owner-controlled machine with encrypted storage; their successful execution and restore evidence are prerequisites for any future archive operation.

- [Execution status update (2026-12-19)](EXECUTION_STATUS_2026-12-19.md)


## Repository intelligence and external visualization

EKTA's local repository analysis tool and its external-service operating contracts are documented in the [Repository Intelligence Atlas](../REPOSITORY_INTELLIGENCE/README.md). It covers GitIngest, GitDiagram, repository presentation requirements, safe ingestion, source-kit provenance and evidence-led reverse engineering. This is an additive consumer-integration layer; it does not replace the Git Ecosystem repository Manifest or Registry.
