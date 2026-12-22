# 03 — روش عملی کاوش مرحله‌به‌مرحله

## 1. پروتکل 10 مرحله‌ای

### مرحله 1 — تثبیت زمینه
ثبت کنید: repository، branch، commit SHA، تاریخ، هدف کاوش و مجوز دسترسی. در checkout محلی:

```bash
git status --short
git branch --show-current
git rev-parse HEAD
git log -8 --oneline --decorate
```

### مرحله 2 — صورت‌بندی پرسش
پرسش را به خروجی قابل سنجش تبدیل کنید. «بررسی موتور جست‌وجو» مبهم است؛ «تعیین ورودی‌های index، فیلترها، tokenizer، ranking، محدودیت پوشش و تست‌های regression» قابل کاوش است.

### مرحله 3 — یافتن ورودی رسمی
README، index، repository map، integration map و README محلی را پیدا کنید. اگر چند سند ادعای مرجعیت دارند، اختلاف را ثبت کنید.

### مرحله 4 — جست‌وجوی چندلایه
در محیط محلی نمونه فرمان‌ها:

```bash
# جست‌وجوی نام/اصطلاح در اسناد و کد
rg -n -i "search|index|retrieval" docs runtime tools tests

# یافتن فایل‌های مرتبط
find runtime tests tools -type f | sort

# یافتن قراردادها و تست‌های یک قابلیت
rg -n "class .*Search|def .*search|SearchRequest|search" runtime tests schemas

# بررسی ارجاع‌ها و importها
rg -n "from .*search|import .*search|search.py" .
```

اگر `rg` نصب نیست از `grep -RIn` و `find` استفاده کنید. در GitHub نیز جست‌وجوی کد، تاریخچه commit، PR و issue را جداگانه بررسی کنید.

### مرحله 5 — ساخت زنجیره ردیابی
برای هر قابلیت حداقل این موارد را پیدا کنید:

- سند معرفی/مشخصات؛
- schema یا قرارداد ورودی/خروجی؛
- implementation واقعی؛
- تست‌ها و fixtureها؛
- workflow/CI که تست را اجرا می‌کند؛
- نمونه داده و خروجی؛
- تصمیم یا محدودیت شناخته‌شده.

### مرحله 6 — تعیین بلوغ
هر ادعا را در یکی از وضعیت‌های مجاز قرار دهید. اگر بخشی اجرا شده و بخش دیگری صرفاً طراحی شده، قابلیت را یک‌پارچه «implemented» ننامید؛ وضعیت اجزای آن را تفکیک کنید.

### مرحله 7 — بررسی وابستگی
وابستگی را در هر دو جهت دنبال کنید:
- این ماژول چه چیزی را import/call می‌کند؟
- چه ماژول‌ها، workflowها یا تست‌هایی به آن وابسته‌اند؟
- تغییر schema چه مصرف‌کننده‌هایی را تحت تأثیر قرار می‌دهد؟
- داده از کجا می‌آید و به کجا می‌رود؟

### مرحله 8 — بررسی شواهد و ریسک
آزمون‌ها، CI، provenance، مجوز، امنیت، ورودی نامعتبر، خطا، عملکرد و رفتار آفلاین را بررسی کنید. وجود تست، به معنی پوشش کامل نیست.

### مرحله 9 — ثبت یافته
یافته را همراه مسیر دقیق، خط/بخش، revision، نوع شواهد، وضعیت، محدودیت و پیشنهاد اقدام ثبت کنید. مشاهده را از تفسیر جدا نگه دارید.

### مرحله 10 — پیشنهاد تغییر محدود
پیش از پیاده‌سازی، مالک canonical، فایل‌های اثرپذیر، معیار پذیرش و تست را مشخص کنید. تغییر کوچک و additive را به بازسازی وسیع ترجیح دهید.

## 2. روش کاوش یک قابلیت نرم‌افزاری

مثال: «آیا جست‌وجوی EKTA کل مخزن را می‌گردد؟»

1. [Repository Coverage](../REPOSITORY_COVERAGE.md) را بخوانید.
2. implementation جست‌وجو در `runtime/ekta_runtime/search.py` را بررسی کنید.
3. ببینید چه rootها و پسوندهایی وارد index می‌شوند.
4. مسیر concept search را از generic document search جدا کنید.
5. محدودیت‌های فایل، فیلتر و ranking را در کد بیابید.
6. تست‌های جست‌وجو و داده‌های fixture را بخوانید.
7. UI و API را بررسی کنید که scope را بیش از واقع توصیف نکنند.
8. شمارنده و denominator گزارش پوشش را پیدا کنید.
9. یک query مثبت، یک مورد خارج از scope و یک edge case را بازتولید کنید.
10. نتیجه را با SHA و شواهد ثبت کنید.

**نتیجه مورد انتظار:** یک پاسخ محدود و دقیق، نه ادعای «جست‌وجوی کامل کل مخزن».

## 3. روش کاوش یک اطلس دانشی

1. README اطلس و سند scope را بخوانید.
2. مشخص کنید اطلس کدام قلمرو، domain، layer و knowledge type را پوشش می‌دهد.
3. schema و نمونه رکوردها را بررسی کنید.
4. source register و روش ارزیابی منابع را بخوانید.
5. روابط با اطلس‌ها و رجیستری‌های موجود را بررسی کنید.
6. validator، test و گزارش پوشش را پیدا کنید.
7. موارد پژوهش‌شده را از موارد تجربی/آزمایشگاهی جدا کنید.
8. شکاف‌ها و ابهام‌ها را با شناسه و evidence ثبت کنید.

## 4. روش کاوش یک پروژه یا محصول

برای یک پروژه مثل SHEED-FORGE یا PowerBox P30:

- Problem/Charter: مسئله و کاربر؛
- Requirements: نیازمندی و محدودیت؛
- Architecture: مرز زیرسامانه و interface؛
- Manifest/Schema: قرارداد داده؛
- BOM/Assets: اجزا و دارایی‌ها؛
- Source Register: منشأ و مجوز؛
- Implementation: کد یا مدل؛
- Verification: تست و معیار پذیرش؛
- Risk/Safety: خطرها و کنترل‌ها؛
- Release: بسته، نسخه و محدودیت استفاده.

وجود CAD یا BOM اولیه، به معنی آماده بودن نقشه تولید یا محصول ایمن نیست.

## 5. ماتریس سؤال به محل کاوش

| اگر سؤال این است... | از اینجا شروع کن |
|---|---|
| این اصطلاح یعنی چه؟ | encyclopedia/ و taxonomy/ |
| چه منابعی داریم؟ | research/ و references/ |
| داده معتبر چه ساختاری دارد؟ | schemas/ و schema محلی |
| چه کسی این قابلیت را اجرا می‌کند؟ | runtime/ یا projects/ |
| چرا چنین تصمیمی گرفته شد؟ | decision-lab/ و ADR |
| چطور کار را تکرار کنم؟ | workflows/ و execution-lab/ |
| آیا قابلیت واقعاً کار می‌کند؟ | implementation + tests + CI |
| چه چیزهایی هنوز پوشش داده نشده؟ | docs/REPOSITORY_COVERAGE.md و audit |
| کدام کارها وابسته‌اند؟ | orchestration/ و issue/PR |
| وضعیت و ادامه کار چیست؟ | upds/ و handoff |

## 6. قالب ثبت یافته

برای گزارش کاوش، این فیلدها را ثبت کنید:

```yaml
exploration_id: "assign-through-governed-process"
topic: "specific question"
repository: "metsam-mastem/EKTA"
revision: "full-git-sha"
date: "YYYY-MM-DD"
scope:
  included: []
  excluded: []
observations: []
interpretations: []
evidence:
  - path: "path/to/file"
    locator: "heading, line, symbol, test, or commit"
    kind: "source|schema|implementation|test|ci|measurement"
status: "RESEARCHED"
unknowns: []
risks: []
recommendations: []
owner_to_confirm: ""
acceptance_criteria: []
```

این نمونه یک قالب راهنماست؛ تا زمانی که schema رسمی برای Exploration Record تعریف نشده، آن را به عنوان قرارداد canonical معرفی نکنید.
