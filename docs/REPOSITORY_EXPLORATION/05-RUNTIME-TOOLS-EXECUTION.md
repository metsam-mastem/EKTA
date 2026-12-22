# 05 — کاوش Runtime، ابزارها و قابلیت‌های اجرایی

## 1. مرز مهم: معماری با اجرای واقعی یکی نیست

برای هر قابلیت، این چهار پرسش را جدا کنید:

1. **Designed:** آیا معماری و قرارداد تعریف شده؟
2. **Implemented:** آیا کد یا artifact اجرایی وجود دارد؟
3. **Tested:** آیا تستی برای رفتار آن نوشته شده؟
4. **Validated:** آیا معیار پذیرش و شواهد اجرای موفق موجود است؟

یک سند طراحی می‌تواند کامل باشد در حالی که runtime آن هنوز ساخته نشده باشد. یک تست واحد نیز پوشش همه شرایط را اثبات نمی‌کند.

## 2. نقاط ورود Runtime

ساختار runtime را از READMEهای محلی و معماری اجرایی بررسی کنید. مسیرهای مهم شناخته‌شده:

- `runtime/ekta_runtime/`: سرویس‌ها و منطق Python؛
- `runtime/web/`: رابط وب و تجربه RTL؛
- `scripts/`: فرمان‌های راه‌اندازی و نگهداری؛
- `tools/`: validatorها و builderها؛
- `tests/`: تست‌های رفتاری و regression؛
- `.github/workflows/`: اجرای خودکار اعتبارسنجی.

برای درک واقعی، فقط به نام پوشه اکتفا نکنید؛ entry point، dependency، configuration، route و test را دنبال کنید.

## 3. مسیر کاوش یک درخواست از UI تا داده

برای هر صفحه یا عملیات، trace زیر را بسازید:

`UI event → client state → API route → service/repository facade → canonical files or staging → response → UI rendering`

سپس مسیر خطا را نیز دنبال کنید:

`invalid input → validation → error mapping → safe response → observable test`

در بررسی API، مشخص کنید:
- route و method چیست؟
- schema ورودی و خروجی کدام است؟
- سقف اندازه و نوع داده چیست؟
- احراز هویت/مجوز لازم است یا endpoint محلی و read-only است؟
- side effect دارد یا فقط خواندنی است؟
- خطاها و کدهای پاسخ چگونه مدل شده‌اند؟
- آیا تست منفی برای ورودی نامعتبر وجود دارد؟

## 4. جست‌وجو، ایندکس و گراف

سند [Repository Coverage](../REPOSITORY_COVERAGE.md) صریحاً می‌گوید generic document search انتخابی است و نباید «جست‌وجوی کل مخزن» نامیده شود. graph نیز از مجموعه مشخصی از canonical concept records ساخته می‌شود و معادل ontology کامل نیست.

برای بررسی:
1. source roots و file extensions را در کد پیدا کنید؛
2. مسیرهای excluded را ثبت کنید؛
3. concept search را از document search جدا کنید؛
4. tokenizer، normalization، ranking و filters را بررسی کنید؛
5. builder و schema خروجی graph را بررسی کنید؛
6. dangling/ambiguous/invalid edges را بشمارید؛
7. tests و benchmark را با داده ثابت اجرا کنید؛
8. coverage را به SHA متصل کنید.

Index و graph مشتق باید قابل بازسازی باشند؛ رکورد canonical نباید فقط در یک cache یا خروجی تولیدی وجود داشته باشد.

## 5. ورود داده و staging

در نسخه مستندشده Workspace، برخی قابلیت‌های staging و draft از canonical publishing جدا هستند. هنگام بررسی import:

- فرمت‌های مجاز را از کد و راهنمای نسخه جاری بخوانید؛
- سقف اندازه و تعداد را پیدا کنید؛
- فایل‌های مخرب، path traversal، archive bomb و محتوای بزرگ را در threat model لحاظ کنید؛
- ببینید import فقط staging را تغییر می‌دهد یا canonical را؛
- preview و validation را از publish جدا کنید؛
- backup و restore را واقعاً آزمایش کنید.

هیچ سند عمومی را مجوز اجرای import روی داده واقعی یا حساس تلقی نکنید.

## 6. عامل‌ها و orchestration

عامل هوشمند نباید صرفاً به دلیل دسترسی به ابزار، اختیار نامحدود داشته باشد. برای هر عامل مشخص کنید:

- مأموریت و دامنه؛
- ورودی و خروجی ساخت‌یافته؛
- ابزارهای مجاز؛
- سطح دسترسی read/write/execute؛
- سقف منابع و زمان؛
- تأیید انسانی برای side effect؛
- مدیریت secret و داده شخصی؛
- logging و provenance؛
- سیاست توقف، rollback و خطا.

Agent orchestration را با workflow، scheduler، plugin manager یا runtime اشتباه نگیرید. مرزهای موجود را از معماری و مالک زیرسامانه بخوانید.

## 7. حالت‌های اجرا

«Local-first»، «Offline» و «Hybrid» مترادف نیستند:

- **Local-first:** طراحی اولویت را به داده و پردازش محلی می‌دهد؛
- **Offline:** قابلیت موردنظر بدون اتصال شبکه در شرایط تعریف‌شده کار می‌کند؛
- **Hybrid:** برخی عملیات محلی و برخی عملیات وابسته به سرویس بیرونی‌اند.

برای ادعای offline باید وابستگی‌های transitive، نصب clean-room، مدل‌ها، فونت‌ها، assetها، update، telemetry و رفتار شکست شبکه را بررسی کنید. سورس موجود به تنهایی اثبات نمی‌کند که نصب آفلاین کامل است.

## 8. اجرای محلی و تست

دستورهای موجود در [Agent Onboarding](../AGENT_ONBOARDING.md) و READMEهای runtime را مبنا قرار دهید. نمونه‌های شناخته‌شده در راهنمای onboarding:

```bash
python -m pip install -e ".[dev]"
python tools/validate_docs.py
python -m unittest discover -s tests -v
python tools/validate_frontend.py
python tools/build_graph.py
```

این فهرست را بدون بررسی نسخه جاری به عنوان فرمان تضمینی برای همه محیط‌ها تلقی نکنید. وابستگی‌ها، نسخه Python، سیستم‌عامل و مسیر اجرا را ثبت کنید. اگر فرمان اجرا نشده، NOT RUN بنویسید.

## 9. Benchmark درست

برای سنجش جست‌وجو یا گراف:
- dataset و commit را ثابت کنید؛
- سخت‌افزار، سیستم‌عامل و نسخه runtime را ثبت کنید؛
- warm-up و تعداد تکرار را تعریف کنید؛
- median و percentileها را گزارش کنید؛
- اندازه ورودی و خروجی را ثبت کنید؛
- correctness را کنار سرعت بسنجید؛
- raw result و script را نگه دارید؛
- نتایج قبل/بعد را با شرایط یکسان مقایسه کنید.

یک عدد سرعت بدون dataset، محیط و روش قابل اتکا نیست.
