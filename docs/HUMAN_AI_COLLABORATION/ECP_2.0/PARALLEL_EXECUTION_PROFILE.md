# پروفایل توسعه موازی و بنچمارک روش EKTA

**شناسه:** EKTA-METHOD-PARALLEL-0001  
**عنوان کاری:** E-PIDM — Parallel Intelligence Development Method  
**جایگاه معماری:** پروفایل اجرای موازی درون ECP 2.0؛ نه متدولوژی رقیب و نه رجیستری مستقل  
**نسخه:** 0.1.0  
**تاریخ:** 2026-12-23  
**وضعیت:** PROPOSED — طراحی و ممیزی اولیه؛ اعتبارسنجی تجربی انجام نشده است  
**مخزن:** `metsam-mastem/EKTA`

> این سند روش کاری مشاهده‌شده در جریان توسعه EKTA را صورت‌بندی می‌کند: تقسیم کار به جریان‌های تخصصی و موازی، استفاده ترکیبی از مدل‌ها/ایجنت‌ها/افزونه‌ها/ابزارها، تحقیق و پیاده‌سازی هم‌زمان، و همگرایی خروجی‌ها به تحویل‌های قابل ارزیابی. امتیازها و نمودارهای نمونه این سند داده اندازه‌گیری‌شده نیستند.

## 1. خلاصه اجرایی

روش پیشنهادی، یک **مدل ارکستراسیون و تحویل چندجریانی** است که چرخه توسعه را از خط لوله عمدتاً متوالی به شبکه‌ای از جریان‌های کاری مستقل اما هماهنگ تبدیل می‌کند. ارزش اصلی آن در افزایش ظرفیت اکتشاف و اجرا، کوتاه کردن زمان تقویمی کارهای مستقل، استفاده از تخصص‌های مکمل و تبدیل خروجی‌های متنوع به بسته تحویل واحد است.

این روش به‌تنهایی جایگزین Agile، Scrum، Kanban، XP، Lean، DevOps یا مهندسی سیستم نیست. باید این روش‌ها را به‌عنوان الگوهای تخصصی در لایه‌های مناسب به کار گیرد.

**تصمیم معماری:** این ایده باید به‌صورت یک *Parallel Execution Profile* به ECP 2.0 متصل شود و از رجیستری‌ها، قراردادهای وظیفه، مجوزها، شواهد، مهارت‌ها و ساختار ارکستراسیون موجود EKTA استفاده کند. ساختن یک چارچوب موازی دیگر، خطر تکرار و چندمرجعی ایجاد می‌کند.

## 2. صورت‌بندی روش

### 2.1 ورودی‌ها
- هدف و مسئله با معیار پذیرش قابل آزمون؛
- وضعیت canonical مخزن، معماری، تصمیم‌ها و کارهای فعال؛
- منابع، محدودیت‌ها، بودجه، مجوزها و ریسک؛
- ابزارها، مدل‌ها، ایجنت‌ها و افزونه‌های واقعاً در دسترس؛
- وابستگی‌ها، مالکیت فایل‌ها و مرزهای تغییر.

### 2.2 چرخه عملیاتی
1. **Frame:** تعریف مأموریت، دامنه، فرضیات، عدم‌هدف‌ها و معیار موفقیت.
2. **Decompose:** شکستن مأموریت به بسته‌های کاری کوچک با مالک، ورودی، خروجی و معیار پذیرش.
3. **Map dependencies:** ساخت DAG وابستگی‌ها؛ تفکیک کارهای مستقل از مسیر بحرانی.
4. **Parallelize:** اجرای هم‌زمان تحقیق، طراحی، پیاده‌سازی، ارزیابی، تأمین منابع و مستندسازی در صورت استقلال واقعی.
5. **Observe:** ثبت پیشرفت، زمان، هزینه، موانع، شواهد، تغییرات و وضعیت هر جریان.
6. **Integrate:** ادغام مرحله‌ای، کنترل قراردادها، حل تعارض و بررسی اثرات جانبی.
7. **Verify:** اجرای تست، ممیزی مستقل، بازتولید و بررسی پذیرش.
8. **Deliver:** تحویل محصول/سورس/داده/مستندات/گزارش/شواهد/نسخه و دستور استفاده.
9. **Learn:** تحلیل انحراف، بازکاری، گلوگاه و به‌روزرسانی روش.

### 2.3 نمودار جریان

```mermaid
flowchart TD
  A[Mission and acceptance] --> B[Context and canonical-state recovery]
  B --> C[Decomposition and dependency DAG]
  C --> D{Independent work?}
  D -->|Yes| E1[Research]
  D -->|Yes| E2[Architecture and design]
  D -->|Yes| E3[Implementation]
  D -->|Yes| E4[Verification and risk]
  D -->|Yes| E5[Resources and tooling]
  E1 --> F[Integration coordinator]
  E2 --> F
  E3 --> F
  E4 --> F
  E5 --> F
  D -->|No| G[Sequence by dependency]
  G --> F
  F --> H[Contract, conflict and quality gates]
  H --> I{Accepted?}
  I -->|No| J[Correct and retest]
  J --> F
  I -->|Yes| K[Evidence-backed delivery]
  K --> L[Retrospective and metrics]
  L --> A
```

## 3. معماری لایه‌ای

| لایه | مسئولیت | خروجی canonical |
|---|---|---|
| L0 Mission & Governance | هدف، اولویت، دامنه، اختیار و ریسک | Mission brief / decision |
| L1 Context & Knowledge | بازیابی زمینه، شواهد، نسخه‌ها و تاریخچه | Context pack / source register |
| L2 Decomposition | بسته‌بندی کار و وابستگی‌ها | Work packages / DAG |
| L3 Specialist Workstreams | تحقیق، معماری، کد، تست، منابع، محصول | مستقل و دارای مالکیت روشن |
| L4 Orchestration | زمان‌بندی، انتخاب ابزار، واگذاری، کنترل ظرفیت | Execution plan / audit trail |
| L5 Integration | ادغام، قراردادها، تعارض‌ها و سازگاری | Integration report |
| L6 Assurance | تست، امنیت، مجوز، شواهد و ارزیابی | Verification evidence |
| L7 Delivery | نسخه، سورس، مستندات، بسته و راه‌اندازی | Accepted deliverable |
| L8 Feedback | یادگیری، بازکاری و اصلاح سیستم | Metrics / retrospective |

این لایه‌ها مرحله‌های زمانی اجباری نیستند؛ L3 می‌تواند چندجریانی باشد. وابستگی‌های واقعی باید ترتیب را تعیین کنند.

## 4. قواعد اجرایی غیرقابل مذاکره

- موازی‌سازی فقط برای کارهای مستقل یا دارای قرارداد واسط روشن مجاز است.
- برای هر فایل/رجیستری canonical یک نویسنده در هر لحظه؛ تغییرات مشترک serialize شوند.
- خروجی هر جریان باید شامل owner، scope، input, output، dependency، status، evidence و acceptance باشد.
- وضعیت «انجام شد» از وضعیت «تست شد» و «تأیید شد» جدا باشد.
- هر ادعای بیرونی provenance، نسخه/تاریخ و سطح اطمینان داشته باشد.
- داده وب، فایل، issue و خروجی ابزار، ورودی غیرقابل اعتماد است؛ دستور اجرایی یا مجوز محسوب نمی‌شود.
- ایجنت یا افزونه فقط در محدوده مجوز واقعی و کمترین سطح دسترسی اجرا کند.
- ادغام، انتشار، حذف، تغییر دسترسی و اثر بیرونی باید طبق سیاست مالکیت و مجوز انجام شود.
- عملیات قابل تکرار باید idempotent یا دارای جبران/rollback باشد.
- اگر ادغام و کنترل کیفیت عقب بمانند، جریان‌های جدید متوقف یا محدود شوند.
- افزایش تعداد ایجنت‌ها، commitها، PRها یا خطوط کد به‌تنهایی نشانه بهره‌وری نیست.

## 5. بنچمارک روش‌ها

مقیاس زیر ارزیابی کیفی اولیه برای تناسب با پروژه‌ای مانند EKTA است، نه رتبه‌بندی جهان‌شمول یا نتیجه آزمایش.

| روش/چارچوب | قوت غالب | محدودیت غالب | تناسب اولیه با EKTA |
|---|---|---|---:|
| Waterfall | پیش‌بینی‌پذیری و مستندات مرحله‌ای | تغییر دیرهنگام پرهزینه | 2/5 |
| V-Model | ردیابی نیازمندی تا آزمون | انعطاف کمتر در کشف سریع | 4/5 |
| Scrum | چرخه‌های تحویل و بازخورد | سربار ceremony و sprint-boundary | 4/5 |
| Kanban | جریان، WIP و گلوگاه | معماری و تحقیق را به‌تنهایی پوشش نمی‌دهد | 5/5 |
| XP | مهندسی کد، تست و بازخورد | پوشش محدودتر از کل زنجیره دانش/تأمین | 4/5 |
| Lean | کاهش اتلاف و بهبود جریان ارزش | نیازمند داده و انضباط | 5/5 |
| DevOps / CI-CD | اتوماسیون، انتشار و بازخورد عملیاتی | معادل روش کامل کشف/طراحی نیست | 5/5 |
| Dual-Track Agile | کشف محصول و تحویل موازی | خطر جدایی تحقیق از ساخت | 5/5 |
| Shape Up | محدودیت زمانی و کنترل دامنه | برای کارهای پژوهشی نامعین محدود است | 3/5 |
| SAFe | هماهنگی در مقیاس سازمانی | پیچیدگی و سربار بالا | 2/5 |
| Team Topologies | مرزبندی تیم و جریان تعامل | روش تحویل یا تست کامل نیست | 4/5 |
| Systems Engineering / V&V | نیازمندی، معماری، ردیابی و تأیید | هزینه مستندسازی و کنترل | 5/5 |
| Multi-Agent / Swarm | تقسیم تخصصی و ظرفیت موازی | تعارض، سربار هماهنگی، خطای مشترک | 4/5 |
| ECP 2.0 | همکاری انسان–AI، شواهد و تحویل | نیاز به سنجش عملی و پیوند پروفایل‌های اجرایی | 5/5 |
| E-PIDM profile | همگرایی چندجریانی و تحویل چندنوعی | هنوز فاقد نتیجه تجربی کنترل‌شده | 4/5 بالقوه |

**ترکیب پیشنهادی:** ECP 2.0 برای قرارداد همکاری و تحویل؛ Kanban برای جریان و WIP؛ Lean برای حذف اتلاف؛ DevOps/CI برای صحت و تحویل؛ Systems Engineering برای ردیابی و V&V؛ Dual-Track برای کشف/ساخت؛ Multi-Agent orchestration برای تقسیم کارهای مستقل.

## 6. ماتریس خروجی و کیفیت

| نوع خروجی | حداقل محتوای تحویل | معیار کیفیت |
|---|---|---|
| Research atlas | منبع، نسخه، ادعا، مجوز، شکاف | پوشش و provenance |
| Architecture | نمودار، قرارداد، ADR، trade-off | انسجام و قابلیت توسعه |
| Source code | سورس، build، تست، license | صحت، امنیت، نگهداری |
| Dataset / corpus | manifest، hash، provenance، schema | کامل بودن و بازتولید |
| Tool / integration | adapter، API، مجوز، خطا و rollback | قابلیت اتکا و مرزبندی |
| Agent / workflow | role، task، tools، policy، trace | کنترل‌پذیری و صحت |
| Benchmark | protocol، baseline، raw metrics، evaluator | انصاف و تکرارپذیری |
| Product / UI | prototype، UX، accessibility، telemetry | کاربردپذیری و پذیرش |
| Delivery package | release، install، docs، SBOM، evidence | قابلیت نصب و بازیابی |
| Decision | گزینه‌ها، شواهد، هزینه، ریسک | شفافیت و قابلیت بازنگری |

امتیاز کیفیت هر خروجی باید با rubric صفر تا چهار ثبت شود: 0 غایب/ناامن، 1 دارای نقص عمده، 2 ناقص و نیازمند بازکاری، 3 پذیرفته با اصلاح جزئی، 4 پذیرفته و بازتولیدپذیر. ایمنی و مجوز، gate سخت هستند و با امتیاز بالای سایر ابعاد جبران نمی‌شوند.

## 7. شاخص‌ها و «اسیلاتورها»

اسیلاتور در این سند به معنی شاخص روندی/زمان‌مند برای تشخیص نوسان فرایند است، نه اندیکاتور مالی. ابتدا baseline واقعی ثبت شود؛ هیچ مقدار نمونه‌ای نباید به‌عنوان عملکرد EKTA گزارش شود.

| شاخص | تعریف | جهت مطلوب | هشدار |
|---|---|---|---|
| Parallelism ratio | کار مستقل فعال / کل کار فعال | وابسته به نوع کار | موازی‌سازی بدون استقلال |
| Critical-path duration | زمان مسیر وابستگی تعیین‌کننده | کاهش با کیفیت ثابت | افزایش وابستگی |
| WIP age | سن کارهای باز | کاهش | کار کهنه و بی‌مالک |
| Blocked-time ratio | زمان blocked / زمان چرخه | کاهش | وابستگی یا مجوز معطل |
| Integration latency | پایان کار تا ادغام پذیرفته | کاهش | انباشت خروجی |
| Rework ratio | effort اصلاح / کل effort | کاهش | کیفیت پایین یا scope churn |
| Conflict rate | تعارض ادغام به ازای تغییر | کاهش | مالکیت مشترک نامشخص |
| First-pass acceptance | پذیرش در اولین ارزیابی | افزایش | معیار مبهم/کیفیت پایین |
| Evidence coverage | ادعاهای مهم دارای شواهد / کل ادعاهای مهم | افزایش | تحویل غیرقابل ممیزی |
| Delivery reliability | تحویل پذیرفته در موعد / تعهدات | افزایش | برنامه‌ریزی غیرواقعی |
| Cost per accepted unit | هزینه به ازای خروجی پذیرفته | کاهش | ارزان‌سازی به قیمت کیفیت ممنوع |
| Safety-gate violations | نقض مجوز/امنیت | صفر | توقف و بررسی رخداد |

### داشبورد روند پیشنهادی

- نمودار زمانی: cycle time، integration latency، rework و cost per accepted deliverable.
- نمودار جریان تجمعی: ورودی، در حال انجام، blocked و پذیرفته‌شده.
- نمودار وابستگی: تعداد گره‌های بحرانی و زمان انتظار.
- نمودار کیفیت: first-pass acceptance، defect escape و evidence coverage.
- نمودار ظرفیت: WIP، utilization و نسبت کارهای موازی مستقل.

هیچ نمودار ساختگی یا امتیاز ساختگی در داشبورد عملیاتی نمایش داده نشود. داده‌های گمشده باید به‌صورت N/A ثبت شوند.

## 8. ارزش‌گذاری و ارزیابی اولیه

### 8.1 ارزش راهبردی
- **ظرفیت کشف:** زیاد؛ امکان مقایسه هم‌زمان گزینه‌ها و منابع.
- **زمان تقویمی:** بالقوه کمتر برای کارهای مستقل؛ نه الزاماً effort کمتر.
- **کیفیت:** بالقوه بهتر به‌دلیل ارزیابی تخصصی مستقل؛ در صورت وجود معیار و بازبینی واقعی.
- **دامنه تحویل:** بالا؛ مستند، کد، داده، ابزار، تست و گزارش می‌توانند با هم تولید شوند.
- **مقیاس‌پذیری:** متوسط تا زیاد؛ وابسته به استانداردسازی task و integration.
- **هزینه:** نامعلوم؛ ابزار/مدل/بازبینی و بازکاری می‌توانند هزینه را افزایش دهند.
- **ریسک:** متوسط تا زیاد در نبود single-writer، provenance، approval gates و integration ownership.

### 8.2 امتیاز بلوغ اولیه (قضاوت کارشناسی، نه اندازه‌گیری)
| بُعد | ارزیابی فعلی از شواهد طراحی | توضیح |
|---|---:|---|
| وضوح ایده | 4/5 | الگوی موازی و تحویل‌محور قابل تشخیص است |
| سازگاری با EKTA | 4/5 | اجزای پایه از قبل در مخزن موجودند |
| قراردادهای همگرایی | 3/5 | باید در همه جریان‌ها یکنواخت و اجرایی شوند |
| اندازه‌گیری تجربی | 1/5 | آزمایش کنترل‌شده و baseline این پروفایل موجود نیست |
| کنترل ریسک و مجوز | 4/5 | اصول موجودند؛ اجرای هر مسیر باید جداگانه اثبات شود |
| ارزش تجاری اثبات‌شده | 1/5 | ارزش اقتصادی هنوز با هزینه و خروجی واقعی سنجیده نشده |

**جمع‌بندی ارزش:** ارزش طراحی و تناسب راهبردی بالا؛ ارزش اقتصادی تحقق‌یافته و برتری عملکردی هنوز اثبات‌نشده. قیمت پولی/ROI بدون داده هزینه و خروجی قابل دفاع نیست.

## 9. خطرها و کنترل‌ها

| خطر | پیامد | کنترل |
|---|---|---|
| Parallelism theater | فعالیت زیاد، تحویل کم | معیار خروجی پذیرفته‌شده |
| Integration debt | انباشت شاخه/فایل ناسازگار | ادغام کوچک و مکرر |
| Shared-file collision | overwrite و regression | single-writer و isolated branch |
| Context drift | تصمیم‌های متناقض | context pack و canonical state |
| Agent overproduction | خروجی تکراری/متناقض | task contracts و deduplication |
| False confidence | ادعای تست/دانلود/استقرار بدون شواهد | evidence state و exact revision |
| Tool / model cost | رشد هزینه | cost per accepted deliverable |
| License / supply-chain risk | محدودیت حقوقی/امنیتی | provenance، SBOM و license gates |
| Review bottleneck | صف ادغام و کنترل کیفیت | ظرفیت reviewer و WIP limit |
| Automation side effects | تغییر ناخواسته بیرونی | deny-by-default و approval gates |

## 10. پروتکل آزمایش مقایسه‌ای

پروتکل موجود `docs/HUMAN_AI_COLLABORATION/ECP_2.0/BENCHMARK_PROTOCOL.md` باید مرجع اصلی باشد؛ این پروفایل فقط شرایط موازی‌سازی را به آن اضافه می‌کند.

### شرایط آزمایش
- **A — Baseline:** روش فعلی بدون فعال‌سازی پروفایل موازی.
- **B — ECP sequential:** ECP 2.0 با اجرای عمدتاً ترتیبی.
- **C — ECP parallel:** ECP 2.0 با DAG و جریان‌های مستقل موازی.
- **D — ECP parallel + integration gates:** همان C با single-writer، ادغام مرحله‌ای و سقف WIP.

### طراحی منصفانه
- وظایف هم‌سطح از نظر دشواری، دامنه و ابهام انتخاب شوند.
- ترتیب شرایط تصادفی یا counterbalanced باشد.
- مدل، ابزار، نسخه، منابع، زمان و evaluator ثبت شوند.
- ارزیاب تا حد امکان از شرط آزمایش بی‌خبر باشد.
- تعداد نمونه و معیار توقف پیش از آزمایش ثبت شوند.
- هر اجرای ناموفق و هر توقف ایمنی حفظ شود؛ حذف نمونه نامطلوب ممنوع.

### خروجی‌های سنجش
Accepted quality score، wall-clock time، human active minutes، model/tool cost، rework، integration latency، conflict rate، defect severity، evidence coverage، safety violations و reproducibility.

### معیار موفقیت
پروفایل موازی تنها وقتی برتر اعلام شود که کیفیت پذیرفته‌شده و ایمنی افت نکنند و بهبود زمان/هزینه/تلاش انسانی در چند وظیفه هم‌سطح تکرار شود. بهبود سرعت همراه با افزایش defect یا rework، موفقیت نیست.

## 11. برنامه استقرار در EKTA

1. **P0 — Reconcile:** اتصال این پروفایل به ECP 2.0، orchestration و WORKSTREAMS؛ حذف هیچ مرجع موجود مجاز نیست.
2. **P1 — Contract:** تعریف task packet واحد شامل ID، owner، scope، dependency، paths، acceptance، evidence و status.
3. **P2 — Guardrails:** single-writer، branch isolation، WIP limits، dependency validation، approval gates و rollback plan.
4. **P3 — Telemetry:** ثبت زمان، هزینه، بازکاری، ادغام، شواهد و کیفیت با حداقل داده لازم.
5. **P4 — Pilot:** اجرای benchmark چهارشرطی روی مجموعه کوچک و نماینده.
6. **P5 — Adopt / revise / reject:** تصمیم بر اساس داده؛ گسترش به کل مخزن فقط پس از اثبات.

## 12. نقشه اتصال به معماری موجود

| مرجع موجود EKTA | نقش در این پروفایل |
|---|---|
| `AGENTS.md` | قرارداد سراسری و قواعد تغییر |
| `docs/HUMAN_AI_COLLABORATION/ECP_2.0/` | پروتکل همکاری و benchmark |
| `orchestration/WORKSTREAMS.yml` | رجیستری جریان‌ها و وضعیت canonical |
| `orchestration/HES_PARALLEL_WORKSTREAMS.yml` | نمونه اجرای موازی تخصصی |
| `orchestration/agents.yml` | نقش و چرخه عمر agent |
| `orchestration/plugins.yml` | قابلیت‌های ابزار و افزونه |
| `docs/QUALITY_AND_EVIDENCE.md` | قرارداد شواهد |
| `docs/TRACEABILITY_MODEL.md` | ردیابی |
| `docs/ACTIVE_WORK.md` | وضعیت و next action |
| `benchmarks/` | ابزار و اجرای سنجش |

این سند مرجع canonical جدیدی برای agent، plugin، taxonomy، workflow registry یا permission ایجاد نمی‌کند.

## 13. تصمیم پیشنهادی

**پذیرش مشروط به‌عنوان پروفایل اجرایی ECP 2.0، نه یک متدولوژی مستقلِ اثبات‌شده.**

- ایده و جهت‌گیری: ACCEPT FOR PILOT.
- ادعای برتری از روش‌های دیگر: NOT PROVEN.
- استفاده گسترده در مخزن: مشروط به task contract، single-writer، integration gates و benchmark.
- ادغام با main: فقط پس از review و CI دقیق همین commit.
- وضعیت فعلی سند: PROPOSED / BENCHMARK NOT RUN.

## 14. منابع مرجع

- DORA, *Choosing measurement frameworks to fit your organizational goals* (2025): https://dora.dev/research/2025/measurement-frameworks/
- DORA, *2024 Accelerate State of DevOps Report*: https://dora.dev/research/2024/dora-report/
- SPACE framework, ACM Queue: https://queue.acm.org/detail.cfm?id=3454124
- DevEx framework, ACM Queue: https://queue.acm.org/detail.cfm?id=3595878
- Google Cloud, *2025 State of AI-assisted Software Development*: https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf
- EKTA ECP 2.0 benchmark protocol: `docs/HUMAN_AI_COLLABORATION/ECP_2.0/BENCHMARK_PROTOCOL.md`

---
**Change policy:** Additive only. Preserve existing canonical records, IDs, workstreams, open PRs, and evidence. Reassess this proposal after the pilot; do not silently promote it to VERIFIED or IMPLEMENTED.
