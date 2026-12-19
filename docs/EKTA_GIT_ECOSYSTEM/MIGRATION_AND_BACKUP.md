# Repository Audit, Backup & Archive Runbook

## قانون توقف تخریب

تا وقتی برای هر مخزن تمام Gateهای زیر با شواهد ثبت نشده‌اند، حذف یا Archive نهایی ممنوع است:

- Git mirror مستقل و قابل خواندن
- Git bundle یا clone مستقل دوم
- checksum فایل‌های Backup
- آزمون clone/fetch از Backup
- بررسی LFS objectها و submoduleها
- Export داده‌های GitHub خارج از Git
- ثبت branch/tag/default branch/visibility/permissions
- تأیید مالک برای نگهداری یا انتقال

## Scope موجود

فهرست اولیه 25 مخزن در `REPOSITORY_INVENTORY.yml` آمده است. این فهرست از API متصل خوانده شده و تنها snapshot اولیه است؛ ممکن است دسترسی‌ها یا اطلاعات تغییر کرده باشند.

## دسته داده‌هایی که باید حفظ شوند

1. Git objects، تمام refs، branches و tags.
2. Git LFS objects؛ pointerها به‌تنهایی کافی نیستند.
3. Submodule references و منابعی که در دسترس و مجازند.
4. Releases، release assets و checksums.
5. Issues، comments، labels، milestones و assignees.
6. Pull Requests، review comments، reviews، merge status و diffs.
7. Discussions و Wiki در صورت استفاده.
8. Actions workflow definitions، run metadata و artifacts مهم.
9. Repository metadata، topics، descriptions، visibility و default branch.
10. Branch protection/rulesets، environments و deploy configuration.
11. Secrets و variables: هرگز مقدار Secret را در فایل متنی یا Git ذخیره نکنید؛ فقط نام، scope و روش بازسازی را ثبت کنید.
12. Webhooks، deploy keys، collaborators، teams و permission mappings.

## اجرای Backup

برای هر مخزن:

```bash
git clone --mirror https://github.com/OWNER/REPO.git REPO.git
git -C REPO.git lfs fetch --all
git -C REPO.git bundle create ../REPO.bundle --all
sha256sum REPO.git REPO.bundle > SHA256SUMS
git clone REPO.git REPO-restore-test
git -C REPO-restore-test fsck --full
```

در صورت نیاز به mirror به مقصد دوم، مقصد باید خصوصی، رمزگذاری‌شده و تحت کنترل مالک باشد. اجرای mirror push به مقصد جدید فقط پس از تعیین مقصد و مجوز انجام شود.

## Export خارج از Git

از GitHub CLI/API یا ابزار رسمی متناسب برای export مواردی مثل Issues، PRها، Discussions، Wiki، Releases و metadata استفاده کنید. خروجی‌ها باید JSON/JSONL یا فرمت قابل پردازش، همراه timestamp و repository ID باشند. Secret values را export یا commit نکنید.

## محل نگهداری

- Copy A: دیسک محلی رمزگذاری‌شده.
- Copy B: رسانه فیزیکی جداگانه و آفلاین.
- Copy C: فضای ذخیره‌سازی خصوصی دوم، در صورت دسترسی.
- Manifest و checksums در کنار هر backup.
- حداقل یک آزمون بازیابی کامل برای هر مخزن منتخب و نمونه‌گیری خودکار برای بقیه؛ برای مخازن حیاتی آزمون کامل اجباری است.

## مراحل ممیزی

A. Inventory: شناسه، URL، visibility، default branch، size، updated_at، owner و permissions.
B. Git audit: branches، tags، commits، orphaned refs و repository health.
C. Collaboration audit: PRها، Issues، reviews، releases و Discussions.
D. Build audit: Actions، workflow status، artifacts، package dependencies.
E. Security audit: secrets exposure، dependency alerts، branch rules و permission review.
F. Content audit: README، license، source provenance، docs، binaries، LFS و submodules.
G. Classification: KEEP_ACTIVE، ARCHIVE_AFTER_BACKUP، MERGE_CANDIDATE، REWRITE_CANDIDATE، LEGAL_REVIEW، UNKNOWN.

## Migration=archive policy

در این پروژه «archive» به معنی حفظ تاریخچه و داده‌ها و سپس فقط read-only کردن مخازن قدیمی پس از عبور از Gateهاست؛ حذف فیزیکی پیش‌فرض نیست. تا زمان تأیید کتبی کاربر، حتی archive کردن مخزن نیز اجرا نمی‌شود.

## Archive approval gate

برای هر مخزن یک رکورد شامل backup ID، checksum، restore test، داده‌های جانبی export شده، مقصد جدید، تصمیم مالک و زمان تأیید لازم است. نبود هر یک یعنی وضعیت BLOCKED.

## وضعیت فعلی

- Backup واقعی: NOT RUN / NOT VERIFIED.
- Restore test: NOT RUN.
- GitHub metadata export کامل: NOT RUN.
- Archive operations: NOT RUN.
- Delete operations: NOT RUN.
