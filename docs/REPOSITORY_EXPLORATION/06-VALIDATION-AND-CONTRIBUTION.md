# 06 — اعتبارسنجی، امنیت، مجوز و مشارکت

## 1. Definition of Done

یک تغییر فقط زمانی آماده بررسی است که:

- مسئله، دامنه و معیار پذیرش روشن باشد؛
- مالک canonical و قراردادهای مرتبط مشخص شده باشند؛
- شناسه‌ها و taxonomy بدون تصمیم مهاجرت تغییر نکرده باشند؛
- schema و نمونه داده معتبر باشند؛
- منابع و حقوق استفاده ثبت شده باشند؛
- تست‌ها و validatorهای مرتبط اجرا شده یا NOT RUN/BLOCKED گزارش شده باشند؛
- لینک‌ها و navigation بررسی شده باشند؛
- diff از حذف/rename ناخواسته، secret، فایل تولیدی بی‌دلیل و تغییر خارج از دامنه پاک باشد؛
- branch، commit، PR، خروجی تست و محدودیت‌ها در handoff درج شده باشند.

## 2. چرخه TEIR

چرخه کیفیت:

`Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate`

هر دور باید قابل بازتولید باشد. فقط «فرمان اجرا شد» کافی نیست؛ خروجی، exit code، نسخه محیط و commit باید ثبت شوند.

وضعیت شواهد:
- PASS: معیار مشخص اجرا شده و موفق بوده؛
- FAIL: معیار اجرا شده و شکست خورده؛
- NOT RUN: اجرا نشده؛
- BLOCKED: مانع مشخص مانع اجراست.

## 3. لایه‌های اعتبارسنجی

| لایه | نمونه بررسی |
|---|---|
| Syntax | JSON/YAML/Python/HTML قابل parse است؟ |
| Schema | داده با قرارداد رسمی منطبق است؟ |
| Semantic | شناسه، رابطه و طبقه‌بندی معنا‌دار و معتبرند؟ |
| Link | مسیرهای داخلی و مقصدهای خارجی درست‌اند؟ |
| Integration | اجزا با interface و نسخه هم سازگارند؟ |
| Runtime | رفتار واقعی در محیط هدف اجرا می‌شود؟ |
| Security | ورودی، مجوز، secret، فایل و شبکه کنترل شده‌اند؟ |
| Performance | latency، memory و throughput با روش ثابت اندازه‌گیری شده‌اند؟ |
| Recovery | backup قابل بازیابی و داده integrity قابل تأیید است؟ |
| Release | بسته، provenance، مجوز و artifactها آماده انتشارند؟ |

پاس شدن یک لایه، لایه‌های دیگر را خودکار تأیید نمی‌کند.

## 4. روال Git و Pull Request

قبل از تغییر:

```bash
git status --short
git branch --show-current
git rev-parse HEAD
git log -5 --oneline
```

پس از تغییر:

```bash
git diff --check
git diff --stat
git diff --name-status
git status --short
```

در PR:
- مسئله و نتیجه مورد انتظار را توضیح دهید؛
- دامنه و مسیرهای تغییر را فهرست کنید؛
- تصمیم‌های معماری را پیوند دهید؛
- فرمان و نتیجه تست را دقیق ثبت کنید؛
- محدودیت‌ها و موارد NOT RUN را پنهان نکنید؛
- اگر migration یا تغییر schema است، سازگاری و rollback را توضیح دهید.

Merge یا بستن PR فقط با مجوز و فرایند governance انجام شود. این راهنما مجوز ادغام PRهای موجود نیست.

## 5. امنیت

پیش از افزودن قابلیت:
- سطح اعتماد ورودی‌ها را مشخص کنید؛
- مسیر فایل، archive، URL، parser و deserialization را بررسی کنید؛
- احراز هویت و authorization را جداگانه بررسی کنید؛
- اصل حداقل دسترسی و deny-by-default را رعایت کنید؛
- secret را در source، log، issue یا artifact قرار ندهید؛
- side effect و عملیات برگشت‌ناپذیر را محدود کنید؛
- برای عامل‌ها و ابزارها، مجوز و سقف منابع تعریف کنید؛
- رفتار خطا و عدم دسترسی را تست کنید؛
- تهدیدهای supply-chain و dependency را لحاظ کنید.

وجود SECURITY.md جایگزین تست امنیتی یا گزارش مستقل نیست.

## 6. مجوز و provenance

قبل از کپی، fork، vendoring یا توزیع:
1. مجوز دقیق فایل/پروژه upstream را پیدا کنید؛
2. dependencyهای transitive را بررسی کنید؛
3. notice و attribution را حفظ کنید؛
4. مجوز code، documentation، media، font، model و dataset را تفکیک کنید؛
5. محدودیت تجاری و redistribution را بررسی کنید؛
6. وضعیت نامعلوم را UNKNOWN/BLOCKED نگه دارید.

مجوز root repository به صورت خودکار مجوز همه فایل‌های ثالث نیست.

## 7. مستندسازی اختلاف و بدهی فنی

اگر دو سند با هم تعارض دارند:
- هر دو منبع و revision را ثبت کنید؛
- تعیین کنید کدام‌یک مصوب، تاریخی، محلی یا مشتق است؛
- بدون تصمیم، یکی را حذف یا overwrite نکنید؛
- پیشنهاد resolution را در ADR یا issue ثبت کنید؛
- مسیر migration و لینک جانشین را حفظ کنید.

اگر قابلیت ناقص است، شکاف را با owner، اثر، شدت، شاهد و acceptance criteria ثبت کنید؛ از اصطلاح مبهم «ناتمام» به تنهایی استفاده نکنید.

## 8. الگوی handoff

```text
Goal:
Scope:
Canonical owner:
Branch:
Base SHA:
Head SHA:
Changed paths:
Architecture/schema impact:
Tests and exact commands:
Results (PASS/FAIL/NOT RUN/BLOCKED):
CI run:
Security/licensing review:
Known limitations:
Open decisions:
Next smallest action:
```

## 9. منابع سیاستی که باید خوانده شوند

- [AGENTS.md](../../AGENTS.md)
- [CONTRIBUTING.md](../../CONTRIBUTING.md)
- [GOVERNANCE.md](../../GOVERNANCE.md)
- [SECURITY.md](../../SECURITY.md)
- [LICENSE-STATUS.md](../../LICENSE-STATUS.md)
- [docs/AGENT_ONBOARDING.md](../AGENT_ONBOARDING.md)
- [docs/REPOSITORY_COVERAGE.md](../REPOSITORY_COVERAGE.md)
