# EKTA Archive Publisher — راهنمای عملیاتی

این ابزار فایل ZIP یا فایل باینری محلی را به‌عنوان Release Asset در EKTA منتشر می‌کند. فایل باینری وارد Git history نمی‌شود؛ برای هر انتشار manifest و SHA256SUMS نیز ضمیمه می‌شود.

## پیش‌نیاز
- Python 3.11+
- GitHub CLI (gh)
- دسترسی write به مخزن و احراز هویت با gh auth login

## اجرا در رایانه یا Termux
\`\`\`bash
pkg install python gh
gh auth login
git clone https://github.com/metsam-mastem/EKTA.git
cd EKTA
python tools/ekta_archive_publish.py "/path/to/download.zip" --dry-run
python tools/ekta_archive_publish.py "/path/to/download.zip"
\`\`\`
در اندروید مسیر فایل باید برای Termux قابل‌دسترسی باشد؛ در صورت نیاز termux-setup-storage را اجرا کنید.

## گزینه‌ها
\`\`\`bash
python tools/ekta_archive_publish.py FILE.zip --repo metsam-mastem/EKTA
python tools/ekta_archive_publish.py FILE.zip --tag dataset-v1.0.0 --title "Dataset v1.0.0"
python tools/ekta_archive_publish.py FILE.zip --target main --dry-run
\`\`\`

## کنترل‌های ایمنی
- فایل خالی، symlink و ZIP خراب رد می‌شود.
- SHA-256 پیش از انتشار محاسبه می‌شود.
- ZIP با CRC بررسی می‌شود؛ محتویات اجرا یا استخراج نمی‌شوند.
- هر Release Asset باید کمتر از 2 GiB باشد.
- تگ پیش‌فرض بر پایه نام فایل و SHA-256 ساخته می‌شود.
- وجود تگ قبلی باعث توقف می‌شود؛ overwrite انجام نمی‌شود.

## مسیر خودکار
خروجی‌های موفق GitHub Actions توسط .github/workflows/resource-release.yml به Release دائمی تبدیل می‌شوند. آرتیفکت Actions فقط staging موقت است.

## سیاست مقصد
| نوع داده | مقصد |
|---|---|
| کد، مستندات، manifest، schema و checksum | Git |
| ZIP، نصب‌کننده و خروجی قابل دانلود کمتر از 2 GiB | GitHub Releases |
| فایل لازم برای checkout همراه کد | Git LFS، با کنترل سهمیه |
| آرشیوهای حجیم و backup | Object Storage |

## آزمون
\`\`\`bash
python -m pytest tests/test_archive_publish.py -q
python tools/ekta_archive_publish.py FILE.zip --dry-run
\`\`\`
