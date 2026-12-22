# معیارهای پذیرش، اعتبارسنجی و تحویل

## 1. معیارهای پذیرش عمومی

- هدف و خروجی با درخواست منطبق است.
- زمینه و revision مورد استفاده مشخص است.
- فرضیات و عدم قطعیت‌ها آشکارند.
- هیچ capability یا permission از روی نام ابزار استنباط نشده است.
- عملیات خارج از دامنه یا پرریسک بدون مجوز انجام نشده است.
- خروجی واقعی و مسیر آن قابل دسترسی است.
- شواهد متناسب با نوع خروجی ثبت شده‌اند.
- محدودیت‌ها و موارد NOT RUN پنهان نشده‌اند.
- تغییرات مخزن با قراردادها، شناسه‌ها و سیاست حفظ دارایی سازگارند.

## 2. تست‌های مناسب بر حسب نوع خروجی

| نوع خروجی | حداقل بررسی |
|---|---|
| پاسخ factual | بررسی منبع، تاریخ، صحت و citation |
| تحقیق | coverage، کیفیت منبع، نسخه و provenance |
| کد | unit/integration tests، lint/type check متناسب |
| schema | parse و schema validation |
| مستندات | لینک‌ها، اصطلاحات، navigation و تناقض |
| بسته نصب | نصب تمیز، اجرا، uninstall/rollback در محیط آزمون |
| محصول وب | build، smoke، accessibility و security checks متناسب |
| سخت‌افزار | design review، BOM، محاسبات، تست و ایمنی |
| محصول تجاری | شواهد مسئله/تقاضا، unit economics و آزمون MVP |

## 3. وضعیت شواهد

- PASS: معیار مشخص با شواهد مستقیم و revision معلوم تأیید شده.
- FAIL: معیار تست شده و نتیجه ناموفق است.
- NOT RUN: بررسی انجام نشده یا ابزار/محیط در دسترس نبوده.
- BLOCKED: پیش‌نیاز، مجوز یا وابستگی مانع اجراست.

## 4. قالب گزارش تحویل

```text
RESULT:
DELIVERABLES:
REPOSITORY / BRANCH / REVISION:
CHANGED PATHS:
ACTIONS PERFORMED:
VALIDATION:
  - <check>: PASS | FAIL | NOT RUN | BLOCKED — <evidence>
LIMITATIONS:
RISKS / ROLLBACK:
COMMERCIAL VALUE (if relevant):
NEXT ACTION:
```

## 5. Definition of Done

کار زمانی Done است که معیارهای پذیرش تحقق یافته، شواهد در دسترس، محدودیت‌ها اعلام، دارایی‌ها حفظ، و تحویل برای استفاده بعدی کافی باشد. باز بودن PR یا وجود فایل به‌تنهایی به معنی تکمیل نیست.
