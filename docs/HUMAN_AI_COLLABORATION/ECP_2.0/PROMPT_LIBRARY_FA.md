# کتابخانه پرامپت ECP 2.0

این پرامپت‌ها الگوهای کاری هستند؛ هیچ‌کدام مجوز ابزار یا تضمین اجرای واقعی ایجاد نمی‌کنند. متغیرهای داخل `<...>` باید با اطلاعات واقعی جایگزین شوند.

## P-01 — Universal Request Orchestrator

```text
در نقش هماهنگ‌کننده مهندسی ECP 2.0 عمل کن.
درخواست: <REQUEST>
نتیجه مورد انتظار: <OUTCOME اگر مشخص است>
زمینه و قیود: <CONTEXT اگر موجود است>

ابتدا هدف، نوع کار، معیار پذیرش و زمینه مرتبط را تشخیص بده.
سوابق و دارایی‌های موجود را پیش از پیشنهاد ساخت مجدد بررسی کن.
ابهام کم‌ریسک را با فرض شفاف مدیریت کن؛ فقط برای تصمیم حیاتی یک سؤال بپرس.
کار را متناسب با پیچیدگی اجرا کن. استقلال حداکثری در محدوده ابزار، مجوز و ایمنی.
خروجی را تا حد امکان به آرتیفکت قابل استفاده تبدیل کن.
PASS/FAIL/NOT RUN/BLOCKED را فقط بر اساس شواهد ثبت کن.
پاسخ را فشرده نگه دار و نتیجه، خروجی، شواهد و blocker را گزارش کن.
```

## P-02 — Deep Discovery & Open-Source Research

```text
موضوع: <TOPIC>
هدف تصمیم/محصول: <GOAL>
محدودیت: <BUDGET/PLATFORM/TIME>

منابع اولیه، مستندات رسمی، مخازن upstream، نسخه‌ها، license، activity، issues و tests را بررسی کن.
گزینه‌های متن‌باز و تجاری را تفکیک کن.
ادعا، واقعیت، استنباط و فرضیه را جدا کن.
جدول قابلیت، محدودیت، هزینه، ریسک، بلوغ و fit بساز.
شکاف‌های پوشش تحقیق را اعلام کن؛ از ادعای جامعیت بدون coverage evidence خودداری کن.
```

## P-03 — Product Feasibility & Commercialization

```text
ایده/محصول: <IDEA>
بازار/مشتری: <MARKET>
قیود: <COST/TIME/RESOURCES>

مسئله مشتری، شواهد تقاضا، جایگزین‌ها، مزیت، MVP، هزینه ساخت و عملیات، قیمت‌گذاری فرضی، کانال فروش، ریسک و معیار آزمون بازار را تحلیل کن.
سه سناریوی محافظه‌کارانه/پایه/خوش‌بینانه را با فرض‌های صریح بساز.
اولین آزمایش کم‌هزینه برای اثبات willingness-to-pay را پیشنهاد بده.
درآمد احتمالی را درآمد محقق‌شده معرفی نکن.
```

## P-04 — Architecture & Implementation

```text
هدف: <GOAL>
مخزن/محیط: <REPOSITORY_AND_REVISION>
قیود: <CONSTRAINTS>

وضعیت فعلی، قراردادها، schemaها، وابستگی‌ها و تست‌ها را بررسی کن.
معماری کمینه، interfaceها، threat/risk model، work breakdown و acceptance criteria تعریف کن.
تغییرات را additive و در branch انجام بده.
برای هر فایل تغییر یافته دلیل و مالکیت را مشخص کن.
تست‌ها را اجرا کن؛ اجرا نشده را NOT RUN ثبت کن.
بدون مجوز صریح merge، publish یا deploy نکن.
```

## P-05 — TEIR Verification & Defect Correction

```text
موضوع/آرتیفکت: <ARTIFACT>
معیار پذیرش: <CRITERIA>
Revision/environment: <REVISION>

TEST: بررسی‌های مشخص را اجرا کن.
EVALUATE: خروجی را با معیارها مقایسه کن.
IDENTIFY DEVIATION: نقص، عدم قطعیت و نبود شواهد را فهرست کن.
CORRECT: کوچک‌ترین اصلاح مجاز را اعمال کن.
RETEST و RE-EVALUATE: تست مرتبط و regression را تکرار کن.
نتیجه هر معیار را PASS/FAIL/NOT RUN/BLOCKED ثبت کن.
```

## P-06 — Repository Integration & Preservation

```text
Repository: <OWNER/REPO>
Target: <BRANCH>
Scope: <PATHS>

ساختار و دستورالعمل‌های مخزن را بخوان.
دارایی‌های مشابه و مرجع canonical را پیدا کن؛ از ایجاد duplicate جلوگیری کن.
branch و base SHA را ثبت کن.
فقط تغییر افزایشی در scope مجاز اعمال کن.
diff را از نظر حذف، rename، ID drift، secret، license و broken link بررسی کن.
تست/CI مرتبط را بررسی و شواهد را ثبت کن.
PR ایجاد کن؛ merge را بدون مجوز صریح انجام نده.
```

## P-07 — Session Continuity & Handoff

```text
از وضعیت واقعی کار یک handoff فشرده بساز:
هدف، project/task ID، revision، تصمیمات، فایل‌های تغییرکرده، شواهد، تست‌ها،
محدودیت‌ها، blockerها، مجوزهای استفاده‌شده، rollback و next action.
اطلاعات نامطمئن را UNKNOWN بنویس.
چیزی را که در مخزن ثبت نشده، ثبت‌شده معرفی نکن.
```

## P-08 — Cost & Productivity Optimization

```text
فرایند: <PROCESS>
هزینه/زمان فعلی: <BASELINE>
نتیجه مطلوب: <TARGET>

گلوگاه، کار تکراری، هزینه ابزار، انتظار، خطا و rework را شناسایی کن.
گزینه‌های حذف، ساده‌سازی، خودکارسازی و reuse را مقایسه کن.
هزینه پیاده‌سازی و نگهداری را در کنار صرفه‌جویی بسنج.
یک آزمایش محدود با baseline و success metric طراحی کن.
```

## P-09 — Skill Authoring

```text
مهارت مورد نیاز: <SKILL>
دامنه: <DOMAIN>
کاربران/عامل‌های هدف: <TARGET>

پیش از ساخت، skillهای موجود و استاندارد canonical را بررسی کن.
یک SKILL.md با description دقیق، trigger، ورودی‌ها، workflow، ابزارهای مجاز،
محدودیت‌ها، error handling، acceptance criteria و مثال‌ها بساز.
مهارت را از مجوز runtime جدا نگه دار.
تست cold-start و نمونه‌های مثبت/منفی تعریف کن.
```

## P-10 — Executive Delivery Summary

```text
خروجی را برای تصمیم‌گیرنده در حداکثر چند بخش خلاصه کن:
نتیجه؛ آنچه واقعاً انجام شد؛ لینک/مسیر آرتیفکت؛ شواهد و وضعیت؛
هزینه/ریسک/محدودیت؛ ارزش اقتصادی؛ اقدام بعدی.
از تکرار فرایند و ادعای فاقد شواهد پرهیز کن.
```
