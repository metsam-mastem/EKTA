# راهنمای اجرای محلی Dropbox → EKTA/VIA در Termux

**شناسه:** VIA-DROPBOX-TERMUX-RUNBOOK-0001  
**نسخه:** 0.1.0  
**وضعیت:** راهنمای عملیاتی؛ اجرای زنده هنوز ثبت نشده است.

این راهنما برای اجرای محلی و خصوصی است. توکن Dropbox را در چت، Git، اسکرین‌شات یا فایل عمومی قرار نده.

## 1. پیش‌نیاز

در Termux اجرا کن:

```bash
pkg update
pkg install rclone
umask 077
```

## 2. اتصال تعاملی Dropbox

```bash
rclone config
```

در منوی تعاملی:
1. گزینه ساخت remote جدید را انتخاب کن.
2. نام remote را `dbx` بگذار.
3. نوع Storage را Dropbox انتخاب کن.
4. اگر App Key و App Secret اختصاصی نداری، طبق راهنمای خود rclone آن‌ها را خالی بگذار.
5. OAuth را در مرورگر تکمیل و دسترسی حساب را تأیید کن.
6. تنظیمات را ذخیره کن.

این مرحله نیازمند اقدام و تأیید مستقیم صاحب حساب است. توکن در تنظیمات محلی rclone نگهداری می‌شود؛ آن را به هیچ‌کس ارسال نکن.

## 3. حفاظت از تنظیمات

مسیر فایل تنظیمات را ببین:

```bash
rclone config file
```

سپس روی همان مسیر مجوز دسترسی را محدود کن؛ نمونه معمول:

```bash
chmod 600 ~/.config/rclone/rclone.conf
```

اگر مسیر خروجی دستور متفاوت بود، همان مسیر واقعی را استفاده کن. فایل تنظیمات را در مخزن Git قرار نده.

## 4. آزمون اتصال فقط‌خواندنی

```bash
rclone about dbx:
rclone lsd dbx:
```

خروجی مورد انتظار: اطلاعات فضای حساب و فهرست پوشه‌های سطح اول. اگر خطای OAuth یا دسترسی دیدی، متن خطا را بدون توکن و اطلاعات حساس نگه دار.

برای مشاهده فهرست متادیتا:

```bash
rclone lsjson dbx: --recursive --files-only
```

این فرمان ممکن است خروجی زیادی تولید کند؛ آن را عمومی نکن.

## 5. ایجاد فضای خصوصی محلی

```bash
install -d -m 700 "$HOME/.local/share/ekta/dropbox-bridge/objects"
install -d -m 700 "$HOME/.local/share/ekta/dropbox-bridge/reports"
```

## 6. دریافت آزمایشی محدود

ابتدا فقط یک پوشه کوچک و غیرحساس را انتخاب کن؛ نام واقعی پوشه را فقط در محیط محلی خودت جایگزین کن:

```bash
rclone copy "dbx:YOUR_FOLDER_NAME" \
  "$HOME/.local/share/ekta/dropbox-bridge/objects/selected-folder" \
  --progress --transfers 2 --checkers 4
```

این فرمان کپی می‌کند و فایل‌های مبدأ را حذف یا جابه‌جا نمی‌کند. از `rclone sync`، `move`، `purge` و گزینه‌های حذف استفاده نکن.

## 7. تولید SHA-256 محلی

```bash
cd "$HOME/.local/share/ekta/dropbox-bridge/objects/selected-folder"
find . -type f -print0 | sort -z | xargs -0 sha256sum > ../reports/jet-brain-SHA256SUMS.txt
chmod 600 ../reports/jet-brain-SHA256SUMS.txt
```

این هش‌ها فقط محتوای فایل‌های محلی دریافت‌شده را توصیف می‌کنند. تا زمانی که نسخه مبدأ Dropbox با revision دقیق مقایسه نشده، این مرحله به‌تنهایی اثبات نمی‌کند که فایل محلی دقیقاً همان revision مورد انتظار است.

## 8. خروجی لازم برای ادامه

فقط این موارد غیرمحرمانه را گزارش کن:
- آیا `rclone about dbx:` موفق شد؟
- آیا `rclone lsd dbx:` موفق شد؟
- تعداد فایل‌های دریافت‌شده در پوشه آزمایشی
- مجموع حجم محلی
- تعداد هش‌های تولیدشده
- خطاها، پس از حذف مسیرهای شخصی و هر داده حساس

توکن، فایل `rclone.conf`، URL امضاشده، نام فایل‌های شخصی و محتوای رسانه را در چت نفرست.

## 9. وضعیت فعلی اجزای نرم‌افزاری

| جزء | وضعیت |
|---|---|
| Dropbox metadata worker در VIA | IMPLEMENTED در PR #241 |
| CI آخرین head ثبت‌شده | PASS |
| اجرای زنده روی حساب Dropbox | NOT RUN |
| rclone نصب/پیکربندی روی دستگاه | NOT CONFIRMED |
| دریافت آزمایشی محلی | NOT RUN |
| acquisition worker داخل VIA | NOT IMPLEMENTED |
| SHA-256 مبدأ-به-مقصد با revision pin | NOT IMPLEMENTED |
| OCR / VLM / ASR / keyframes | NOT RUN |
| ورود داده خصوصی به Git عمومی | ممنوع |

## 10. معیار پایان

این مرحله فقط زمانی PASS است که اتصال زنده، inventory کامل، دریافت محدود، صحت revision/hash، گزارش قابل بازتولید و حفاظت از داده خصوصی اثبات شوند. اجرای موفق یک دستور یا ساخته‌شدن یک manifest به‌تنهایی به معنی تکمیل کل پروژه نیست.
