# 01 — شروع و ناوبری در EKTA

## 1. EKTA چیست؟

EKTA مخزن و محیط مهندسی دانش است که می‌خواهد پرسش و منبع را به دانش ساخت‌یافته، رابطه قابل بررسی، تصمیم مهندسی، روش اجرایی و شواهد اعتبارسنجی متصل کند.

جریان مفهومی پروژه:

`Discover → Capture → Normalize → Classify → Model → Review → Decide → Execute → Verify → Learn`

چهار فضای کاری محصول عبارت‌اند از:

1. **DISCOVERY:** پرسش، تحقیق، منابع، ادعاها و مواد خام؛
2. **ENCYCLOPEDIA:** مفاهیم، روش‌ها، فناوری‌ها، معماری‌ها و روابط canonical؛
3. **DECISION LAB:** گزینه‌ها، معیارها، ریسک‌ها، بده‌بستان‌ها و تصمیم‌ها؛
4. **EXECUTION LAB:** دستورالعمل‌ها، آزمایش‌ها، پیاده‌سازی و شواهد.

این چهار فضا لزوماً چهار سرویس یا چهار پوشه مستقل نیستند؛ مرزهای تجربه و چرخه کارند.

## 2. سه سطح کاوش

### سطح A — جهت‌یابی

پرسش‌ها: پروژه چیست؟ کجا هستم؟ از کجا شروع کنم؟ کدام سند مرجع است؟

ترتیب:
1. [README.md](../../README.md)
2. [Project Overview](../PROJECT_OVERVIEW.md)
3. [Master Handoff](../MASTER_HANDOFF.md)
4. [Repository Map](../REPOSITORY_MAP.md)
5. همین راهنما

### سطح B — فهم ساختار

پرسش‌ها: هر پوشه چه مسئولیتی دارد؟ داده canonical کجاست؟ کد و تست به کدام سند وصل‌اند؟

ترتیب:
1. [Unified Architecture](../UNIFIED_ARCHITECTURE.md)
2. [Repository Integration Map](../REPOSITORY_INTEGRATION_MAP.yml)
3. [Repository Coverage](../REPOSITORY_COVERAGE.md)
4. [AGENTS.md](../../AGENTS.md)
5. README و قراردادهای محلی زیرسامانه موردنظر

### سطح C — کاوش تخصصی

پرسش‌ها: رفتار واقعی کجاست؟ قرارداد ورودی/خروجی چیست؟ چه تستی آن را پوشش می‌دهد؟ چه چیزی هنوز اثبات نشده؟

برای هر قابلیت این زنجیره را دنبال کنید:

`README/spec → schema/config → implementation → tests/fixtures → CI/workflow → evidence/report → decision/history`

وجود سند یا نام قابلیت در README، به‌تنهایی اثبات وجود رفتار اجرایی نیست.

## 3. مسیر مطالعه برای نقش‌ها

| نقش | مسیر پیشنهادی |
|---|---|
| کاربر محصول | docs/USER_DOCUMENTATION_INDEX.md → PROJECT_OVERVIEW → USER_SETUP → USER_INSTALLATION → USER_MANUAL |
| پژوهشگر | DISCOVERY docs → research/ → references/ → workflows/knowledge-intake.md |
| مهندس دانش | taxonomy/ → schemas/ → encyclopedia/ → maps/ → tools/ |
| توسعه‌دهنده Runtime | docs/RUNTIME_ARCHITECTURE.md → runtime/ → tests/ → scripts/ |
| طراح معماری | PROJECT_CHARTER → UNIFIED_ARCHITECTURE → architecture/ → decision-lab/ |
| مشارکت‌کننده AI | AGENTS.md → docs/AGENT_ONBOARDING.md → scope-specific docs |
| مسئول انتشار | GOVERNANCE → SECURITY → LICENSE-STATUS → workflows/ → .github/workflows/ |

## 4. قبل از جست‌وجو، سؤال را نوع‌بندی کن

یک عبارت مبهم را به یکی از این انواع تبدیل کنید:

- **Concept:** یک مفهوم یا اصطلاح؛
- **Artifact:** یک فایل، تصویر، مدل، سند یا خروجی؛
- **Capability:** رفتاری که سامانه باید انجام دهد؛
- **Subsystem:** یک بخش دارای مالکیت و مرز مشخص؛
- **Source:** مرجع بیرونی یا منبع اولیه؛
- **Decision:** انتخابی که باید ثبت و توجیه شود؛
- **Task/Defect:** کار اجرایی یا نقص؛
- **Evidence:** نتیجه تست، اندازه‌گیری یا تأیید.

سپس نوع رکورد و محل canonical را انتخاب کنید. برای مثال، «Rust» می‌تواند هم موضوع اطلس زبان باشد، هم dependency یک ابزار، هم یک implementation؛ این‌ها یک رکورد واحد نیستند.

## 5. قواعدی که از ابتدا باید رعایت شوند

- شاخه، commit و وضعیت کاری خود را بشناسید.
- پیش از ساخت فایل، جست‌وجو کنید که موضوع قبلاً ثبت نشده باشد.
- شناسه canonical را حدس نزنید و دوباره استفاده نکنید.
- نام پوشه را با مالکیت معنایی اشتباه نگیرید.
- اسناد تاریخی را بدون ثبت جانشین و دلیل بازنویسی نکنید.
- ادعای «کامل»، «تأییدشده» یا «آفلاین» را بدون آزمون دقیق مطرح نکنید.
- منابع ثالث را با محتوای تألیفی EKTA یکی نکنید.
- برای شروع توسعه، [AGENTS.md](../../AGENTS.md) قرارداد الزام‌آور عامل‌ها و مشارکت‌کنندگان است.

## 6. چک‌لیست اولین ۳۰ دقیقه

- [ ] README و منشور را بخوان.
- [ ] شاخه و SHA را ثبت کن.
- [ ] Repository Map و Integration Map را باز کن.
- [ ] موضوع را در اسناد و کد جست‌وجو کن.
- [ ] README زیرسامانه و schema آن را پیدا کن.
- [ ] تست‌ها و وضعیت CI را پیدا کن.
- [ ] مشخص کن چه چیز معلوم، نامعلوم، پیشنهادی یا اجرا‌نشده است.
- [ ] قبل از تغییر، دامنه و معیار پذیرش را بنویس.
