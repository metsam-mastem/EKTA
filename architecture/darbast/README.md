# DARBAST — Dynamic Context, Meta-Context & Knowledge-State Framework

**عنوان فارسی:** چارچوب پویای زمینه، فرازمینه و وضعیت دانش  
**Document ID:** EKTA-ARCH-DARBAST-0001  
**نسخه:** 0.1.0  
**وضعیت:** PROPOSED — architecture baseline for review  
**مالکیت معماری:** EKTA cross-cutting architecture  
**محل نگهداری مرجع:** `architecture/darbast/README.md`  
**تاریخ ایجاد:** 2026-12-11

> DARBAST defines how EKTA represents, composes, evaluates, updates, and invalidates the conditions under which knowledge, data, decisions, systems, and actions are interpreted.

## 1. هدف و مسئله معماری

«زمینه» به‌تنهایی برای تفسیر قابل اعتماد دانش کافی نیست. یک گزاره ممکن است از نظر معنایی درست، اما برای نسخه‌ای قدیمی، محیطی متفاوت، سطحی خاص از سیستم، فرضی نامعتبر یا تصمیمی منسوخ باشد. همچنین ممکن است دو منبع درباره یک موضوع ظاهراً متعارض باشند، در حالی که هرکدام به زمان، دامنه، شرایط یا تعریف متفاوتی اشاره می‌کنند.

DARBAST یک چارچوب فراداده‌ای و رابطه‌ای برای مدیریت این شرایط است. این چارچوب فقط اطلاعات زمینه‌ای را ذخیره نمی‌کند؛ بلکه مشخص می‌کند:

- چه چیزی در حال تفسیر است و هویت مرجع آن چیست؛
- چه شرایطی بر معنا، اعتبار یا کاربرد آن اثر می‌گذارند؛
- زمینه از چه منابع، فرض‌ها، مشاهدات و تصمیم‌هایی ساخته شده است؛
- چه کسی/چه سامانه‌ای، از چه دیدگاه و برای چه هدفی آن را مصرف می‌کند؛
- کدام بخش‌ها معتبر، نامعلوم، متعارض، منقضی یا نیازمند بازبینی‌اند؛
- چه تغییراتی باید زمینه‌های وابسته را دوباره ارزیابی یا بی‌اعتبار کنند؛
- چگونه وضعیت تفسیر در طول زمان بازسازی و ممیزی می‌شود.

**تعریف فشرده:** DARBAST = Context Modeling + Meta-Context + Context Composition + Temporal/Epistemic State + Change Propagation + Traceability.

## 2. جایگاه در معماری EKTA

DARBAST یک چارچوب عرضی (cross-cutting) است؛ نه مخزن دانش مستقل، نه طبقه‌بندی موازی، نه موتور گراف جداگانه و نه جایگزین Runtime.

| قابلیت موجود EKTA | مسئولیت موجود | رابطه DARBAST |
|---|---|---|
| Taxonomy | واژگان و طبقه‌بندی کنترل‌شده | استفاده از شناسه‌ها و مقادیر موجود؛ بدون ساخت طبقه‌بندی رقیب |
| Knowledge Architecture | هویت مفاهیم، انواع گره و روابط نوع‌دار | افزودن قرارداد زمینه به رکوردها و روابط در صورت نیاز |
| UMSF | نشانی معنایی، تجزیه ساختاری، زمان و نما | استفاده از هویت/نما/زمان UMSF؛ زمینه را به محور مختصات جدید تبدیل نمی‌کند |
| Engineering Fabric | قراردادهای مشترک اتصال زیرسامانه‌ها | استفاده از قراردادهای مشترک و مرزهای مالکیت |
| Provenance / Evidence | منبع، شواهد و منشأ ادعا | اتصال هر مؤلفه زمینه به منشأ و شواهد قابل ردیابی |
| Context Continuity | بازیابی و تداوم وضعیت پروژه و نشست | استفاده از DARBAST برای توصیف وضعیت بازیابی‌پذیر؛ جایگزین پروتکل تداوم نیست |
| Runtime / Search / Graph | پردازش و نمایش مشتق‌شده | مصرف مدل مرجع و تولید projection قابل بازسازی |

### 2.1 قواعد عدم هم‌پوشانی

1. هویت موجودیت در شناسه canonical نگهداری می‌شود؛ زمینه نباید هویت جدیدی برای همان موجودیت بسازد.
2. Domain، Territory، Layer، Knowledge Type، Module، Scope، View و Relationship معانی مستقل موجود را حفظ می‌کنند.
3. زمینه یک مجموعه ویژگی و رابطه با دامنه اعتبار مشخص است؛ مختصات هندسی یا فاصله معنایی نیست.
4. گراف دانش همچنان از رابطه‌های نوع‌دار تشکیل می‌شود؛ شباهت زمینه‌ای به‌تنهایی رابطه قطعی ایجاد نمی‌کند.
5. شواهد، منشأ و وضعیت اعتبار باید مستقل بمانند؛ امتیاز اطمینان جایگزین شواهد نیست.
6. وضعیت طراحی، وضعیت پیاده‌سازی، نتیجه آزمون و وضعیت تصویب با یکدیگر ادغام نمی‌شوند.

## 3. واژگان و مدل مفهومی

| اصطلاح | تعریف عملیاتی |
|---|---|
| Entity | موضوع دارای هویت پایدار؛ مانند مفهوم، سند، داده، تصمیم، سامانه یا رویداد |
| Context | مجموعه شرایط مرتبط با تفسیر یا کاربرد یک Entity در یک هدف و دامنه مشخص |
| Context Frame | بسته نسخه‌دار و قابل ارجاع از مؤلفه‌های زمینه |
| Context Dimension | بُعد مستقل توصیف زمینه؛ مانند زمان، محیط، دامنه یا وضعیت شواهد |
| Meta-Context | توصیف چرایی، روش و محدودیت ساخت/انتخاب یک Context |
| Hypercontext | شبکه‌ای از Context Frameها و روابط بین آن‌ها، شامل ترکیب، تعارض، تخصص‌یافتگی و انتقال |
| Viewpoint | زاویه نگرانی/تحلیل که تعیین می‌کند چه جنبه‌هایی برجسته شوند |
| Scope | مرز صریح شمول و عدم شمول |
| Assumption | گزاره موقت پذیرفته‌شده برای تحلیل که باید مالک، دلیل و شرط بازبینی داشته باشد |
| Constraint | محدودیت الزام‌آور یا قراردادی بر تفسیر یا اجرا |
| Evidence | داده یا مدرک قابل بررسی پشتیبان/مخالف یک ادعا |
| Provenance | زنجیره منشأ، تبدیل، استخراج و نسخه منبع |
| Valid Time | بازه‌ای که گزاره در جهان موضوعی معتبر فرض می‌شود |
| Record Time | زمان ثبت یا تغییر گزاره در EKTA |
| Freshness | میزان تازگی نسبت به سیاست به‌روزرسانی و نوع منبع |
| Invalidation | اعلام اینکه Context یا بخشی از آن دیگر برای مصرف مشخص قابل اتکا نیست |
| Projection | نمایش مشتق‌شده از Context Frame برای جست‌وجو، UI، API یا گراف |

## 4. لایه‌های زمینه

لایه‌ها برای تفکیک مسئولیت‌اند و نباید به یک فهرست تخت از برچسب‌ها تقلیل یابند. هر Frame می‌تواند فقط ابعاد مرتبط را داشته باشد؛ فقدان داده باید صریحاً ثبت شود.

| لایه | پرسش کنترلی | نمونه فیلدها |
|---|---|---|
| 1. Entity & Identity | موضوع دقیقاً چیست؟ | entity_id، entity_type، revision |
| 2. Semantic | واژه و گزاره با چه معنایی استفاده شده‌اند؟ | canonical_term، definition_ref، language، ambiguity |
| 3. Domain & Classification | در کدام حوزه و طبقه‌بندی قرار دارد؟ | domain_ids، territory_ids، layer_ids، knowledge_type_ids |
| 4. Structural & System | در کدام سامانه، زیرسامانه یا سطح تجزیه قرار دارد؟ | system_id، parent_id، module_id، architecture_refs |
| 5. Relational | به چه موجودیت‌ها و گزاره‌هایی متصل است؟ | typed_edges، dependency_refs، conflict_refs |
| 6. Temporal & Version | چه زمانی معتبر است و برای کدام نسخه؟ | valid_from، valid_to، recorded_at، revision_range |
| 7. Operational | در چه حالت اجرایی و با چه ورودی/خروجی؟ | lifecycle_state، runtime_profile، interface_refs |
| 8. Environmental | تحت چه شرایط محیطی؟ | geography، climate، physical_conditions، network_conditions |
| 9. Resource & Constraint | چه محدودیت‌هایی بر مصرف اثر دارند؟ | compute، memory، energy، cost، licensing، safety_constraints |
| 10. Epistemic & Evidence | چه می‌دانیم و با چه پشتوانه‌ای؟ | claim_refs، evidence_refs، source_refs، confidence_basis |
| 11. Normative & Governance | کدام قواعد و مجوزها حاکم‌اند؟ | standard_refs، policy_refs، approval_state، authority |
| 12. Intent & Use | برای چه هدف و مخاطبی استفاده می‌شود؟ | objective، use_case، audience_role، decision_context |
| 13. Interaction & Process | چه رویداد یا فرایندی آن را تغییر می‌دهد؟ | event_refs، workflow_id، actor_type، transformation |
| 14. Risk & Impact | خطا یا تغییر چه پیامدی دارد؟ | risk_refs، impact_scope، reversibility، criticality |

این لایه‌ها یک طبقه‌بندی مستقل جدید نیستند؛ ابعاد توصیفی زمینه‌اند. فیلدهای طبقه‌بندی باید تا حد امکان به رجیستری‌های canonical EKTA ارجاع دهند.

## 5. فرازمینه (Meta-Context)

Meta-Context زمینه را از درون توصیف می‌کند: چرا این قاب زمینه ساخته شده، چه چیزی در آن وارد یا حذف شده، چه روش و فرضی استفاده شده و حدود اعتبار آن چیست.

هر Context Frame در صورت کاربرد باید این اطلاعات را داشته باشد:

- **Purpose:** هدف ایجاد/مصرف زمینه.
- **Selection Policy:** قاعده انتخاب ابعاد، منابع و روابط.
- **Viewpoint:** دیدگاه و سطح تحلیل.
- **Boundary:** دامنه شمول، عدم شمول و مرزهای نامعلوم.
- **Assumptions:** فرض‌ها، مالک، دلیل، تاریخ و شرط ابطال.
- **Exclusions:** داده‌های حذف‌شده و دلیل حذف.
- **Method:** روش استخراج، نرمال‌سازی، ادغام و ارزیابی.
- **Authority:** منبع مرجع و حدود اختیار آن.
- **Uncertainty:** ابهام‌ها، تعارض‌ها و شکاف‌های شواهد.
- **Version Basis:** نسخه منابع، مدل‌ها، ابزارها و سیاست‌ها.
- **Review Policy:** محرک و تناوب بازبینی.
- **Change Impact:** وابستگی‌هایی که با تغییر این قاب باید دوباره ارزیابی شوند.

Meta-Context اجازه نمی‌دهد یک انتخاب تحلیلی پنهان به‌عنوان واقعیت ذاتی موضوع معرفی شود.

## 6. فرازمینه شبکه‌ای (Hypercontext)

Hypercontext شبکه‌ای از Frameهای مستقل و قابل ارجاع است. این مفهوم برای پاسخ به پرسش‌هایی است که یک زمینه منفرد قادر به پوشش آن‌ها نیست:

- این موضوع در چند دامنه یا سامانه چه تفسیرهایی دارد؟
- کدام زمینه‌ها با یکدیگر سازگار، مکمل یا متعارض‌اند؟
- تغییر یک استاندارد، نسخه یا فرض چه قاب‌هایی را تحت تأثیر قرار می‌دهد؟
- چه زمینه‌ای از زمینه دیگر مشتق شده و چه اطلاعاتی در انتقال حذف شده است؟
- یک مفهوم در سطح نظری، طراحی، پیاده‌سازی و بهره‌برداری چه تفاوتی دارد؟

### 6.1 رابطه‌های پیشنهادی میان Context Frameها

نام رابطه‌ها باید به‌عنوان واژگان پیشنهادی بررسی و سپس در صورت تصویب به رجیستری رابطه‌های EKTA افزوده شوند؛ تا آن زمان نباید به‌عنوان predicate مصوب استفاده شوند.

| رابطه پیشنهادی | معنا |
|---|---|
| CONTEXTUALIZES | قاب، موجودیت/گزاره را در شرایط مشخص تفسیر می‌کند |
| SPECIALIZES_CONTEXT | زمینه‌ای محدودتر و دقیق‌تر از زمینه مرجع |
| GENERALIZES_CONTEXT | زمینه‌ای با دامنه عام‌تر |
| COMPOSES_CONTEXT | ترکیب چند قاب با سیاست ادغام مشخص |
| CONFLICTS_WITH_CONTEXT | تعارض زمینه‌ای نیازمند adjudication |
| SUPERSEDES_CONTEXT | جایگزینی قاب قدیمی با قاب جدید |
| DERIVED_FROM_CONTEXT | منشأ مشتق‌شدن یک قاب |
| INVALIDATES_CONTEXT | رویدادی که اعتبار قاب را برای مصرف مشخص باطل می‌کند |
| APPLIES_UNDER | شرط اعمال یا اعتبار |
| VALIDATED_IN_CONTEXT | دامنه‌ای که در آن اعتبارسنجی انجام شده است |

تعارض بین Frameها نباید با حذف یکی از طرفین حل شود. هر تعارض باید نوع، دامنه، شواهد، اثر و وضعیت داوری داشته باشد.

## 7. مدل زمانی و به‌روزرسانی

DARBAST از الگوی دوزمانی (Bitemporal) پشتیبانی مفهومی می‌کند:

- **Valid Time:** گزاره در چه بازه‌ای درباره موضوع معتبر است؟
- **Transaction/Record Time:** EKTA چه زمانی آن را ثبت یا اصلاح کرده است؟

برای تغییرات، تاریخچه باید append-oriented و قابل بازسازی باشد. اصلاح یک گزاره نباید سابقه آن را بدون ردپا بازنویسی کند.

### 7.1 محرک‌های بازبینی

1. تغییر نسخه منبع، استاندارد، API، ابزار یا سخت‌افزار.
2. انقضای تاریخ بازبینی یا عبور از آستانه تازگی تعریف‌شده.
3. ورود شاهد جدید یا رد شاهد قبلی.
4. تغییر دامنه، محیط، هدف یا محدودیت.
5. تغییر شناسه، رابطه یا وضعیت موجودیت مرجع.
6. کشف تعارض، خطای داده، شکست آزمون یا گزارش رخداد.
7. تغییر سیاست، مجوز، ریسک یا الزامات ایمنی.
8. تغییر در مدل/روش تولید یا استخراج داده.

### 7.2 چرخه وضعیت زمینه

`CAPTURED → NORMALIZED → EVALUATED → REVIEWED → ACTIVE`

و مسیرهای جانبی:

- `STALE`: نیازمند بازبینی به علت تازگی ناکافی.
- `CONFLICTED`: دارای تعارض حل‌نشده.
- `INVALIDATED`: برای مصرف مشخص نامعتبر شده است.
- `SUPERSEDED`: با قاب جدیدتر جایگزین شده است.
- `REJECTED`: پس از ارزیابی رد شده است.
- `ARCHIVED`: نگهداری تاریخی، بدون ادعای اعتبار جاری.

این وضعیت‌ها به وضعیت بلوغ دانش، نتیجه آزمون، تصویب معماری یا وضعیت انتشار تبدیل‌پذیر نیستند.

## 8. مدل اعتماد و کیفیت

DARBAST یک امتیاز واحد برای «درستی» تولید نمی‌کند. ارزیابی باید چندبعدی و قابل توضیح باشد:

| محور ارزیابی | سؤال |
|---|---|
| Source Authority | منبع برای این نوع ادعا صلاحیت دارد؟ |
| Evidence Strength | شواهد مستقیم، تکرارپذیر و کافی‌اند؟ |
| Temporal Freshness | داده در بازه مورد نیاز هنوز تازه است؟ |
| Scope Fit | شرایط منبع با دامنه مصرف یکسان است؟ |
| Semantic Clarity | تعریف و اصطلاح بدون ابهام است؟ |
| Engineering Validity | سازوکار و قیود با اصول/آزمون مهندسی سازگارند؟ |
| Reproducibility | روش استخراج یا آزمون قابل تکرار است؟ |
| Conflict State | شواهد مخالف یا نسخه‌های ناسازگار وجود دارد؟ |
| Review Independence | بازبینی مستقل و متناسب با ریسک انجام شده است؟ |

اگر امتیاز عددی در آینده اضافه شود، باید فرمول، وزن‌ها، داده ورودی، کالیبراسیون و محدودیت تفسیر آن ثبت شود. عدد بدون این اطلاعات معیار اعتبار نیست.

## 9. قرارداد داده پیشنهادی

نمونه زیر یک طرح مفهومی برای بررسی است و تا زمان ساخت و اتصال JSON Schema، قرارداد اجرایی محسوب نمی‌شود.

```yaml
context_frame:
  id: "EKTA-CTX-000001"
  revision: "0.1.0"
  status: "PROPOSED"
  subject:
    entity_id: "EKTA-CON-000001"
    entity_type: "concept"
    revision_ref: null
  purpose:
    objective: "Describe applicability conditions"
    use_case: "engineering-evaluation"
  viewpoint:
    id: "engineering-validity"
    level: "system"
  scope:
    includes: []
    excludes: []
    unknowns: []
  dimensions:
    semantic: {}
    classification: {}
    structural: {}
    relational: []
    temporal:
      valid_from: null
      valid_to: null
      recorded_at: "2026-12-11T00:00:00Z"
    operational: {}
    environmental: {}
    resource_constraints: {}
    epistemic: {}
    governance: {}
    intent_use: {}
    process_events: []
    risk_impact: {}
  meta_context:
    selection_policy: null
    method: null
    assumptions: []
    exclusions: []
    uncertainty: []
    review_policy: {}
  evidence:
    source_refs: []
    evidence_refs: []
    claim_refs: []
  dependencies: []
  change_triggers: []
  supersedes: []
  audit:
    created_by: null
    reviewed_by: []
    source_revision: null
```

قواعد قرارداد:
- شناسه Frame باید پایدار و یکتا باشد.
- مقادیر taxonomy و entity باید با شناسه‌های موجود ارجاع داده شوند.
- `null`، آرایه خالی، مقدار نامعلوم و مقدار تأییدنشده معانی متفاوت دارند.
- زمان‌ها باید timezone-aware و در ذخیره‌سازی canonical به UTC نرمال شوند.
- هر تغییر مؤثر باید revision و رویداد ممیزی داشته باشد.
- داده مشتق‌شده باید generator/version و revision منبع را ثبت کند.
- فیلدهای حساس، محرمانه یا شخصی باید تحت سیاست دسترسی و حداقل‌سازی داده باشند.

## 10. موتور پردازش پیشنهادی

پیاده‌سازی آینده می‌تواند به‌صورت سرویس‌های منطقی مستقل در معماری فعلی EKTA شکل بگیرد؛ ایجاد microservice یا پایگاه داده جدید پیش‌فرض نیست.

1. **Context Resolver:** گردآوری قاب‌های مرتبط با شناسه، هدف، دامنه و نسخه.
2. **Context Composer:** ترکیب قاب‌ها با حفظ منشأ و ثبت تعارض.
3. **Context Evaluator:** ارزیابی تناسب دامنه، زمان، شواهد و قیود.
4. **Freshness Monitor:** تشخیص نیاز به بازبینی بر اساس سیاست هر نوع منبع.
5. **Change Impact Analyzer:** محاسبه وابستگی‌های متأثر از تغییر.
6. **Conflict Adjudicator:** دسته‌بندی و صف‌بندی تعارض‌ها؛ بدون حل خودکار غیرقابل توضیح.
7. **Context Graph Projector:** تولید گراف و نمای مشتق‌شده از داده canonical.
8. **Context Audit & Replay:** بازسازی اینکه در یک زمان مشخص، چه زمینه‌ای برای یک تصمیم استفاده شده است.

### 10.1 خط پردازش

`Resolve → Compose → Normalize → Evaluate → Detect Conflicts → Review → Activate → Monitor → Invalidate/Refresh → Replay`

هر مرحله باید ورودی، خروجی، نسخه الگوریتم، خطا، وضعیت و شواهد قابل ممیزی داشته باشد.

## 11. رابط با داده‌باس، آدرس‌باس و پاورباس

این چارچوب باید بتواند Context Frameهای مرتبط با معماری باس را توصیف کند، بدون آنکه خود جایگزین مدل باس شود:

- **Data Bus:** زمینه نوع داده، schema، واحد، encoding، کیفیت، منبع و زمان نمونه‌برداری.
- **Address Bus:** زمینه فضای آدرس، دامنه نگاشت، نسخه نقشه، مالکیت و محدودیت دسترسی.
- **Power Bus:** زمینه منبع تغذیه، ولتاژ/جریان، ظرفیت، وضعیت بار، شرایط حرارتی و حفاظت.

این‌ها نمونه کاربردی‌اند؛ مدل‌های تخصصی هر باس باید در حوزه مربوطه مالک تعریف فنی باقی بمانند.

## 12. امنیت، ایمنی و حاکمیت

- Context Resolver نباید از منابع نامعتبر دستور اجرایی بپذیرد؛ محتوای بازیابی‌شده داده است، نه policy.
- داده‌های کاربر، اسرار، کلیدها و اطلاعات شناسایی‌پذیر نباید به‌صورت پیش‌فرض در Frameهای عمومی ثبت شوند.
- مجوز مشاهده، ویرایش، تأیید و انتشار باید مستقل باشد.
- ترکیب زمینه‌ها نباید مرز محرمانگی یا مجوز منبع را دور بزند.
- تغییر زمینه عملیاتی پرخطر باید به تأیید انسانی و کنترل‌های ایمنی وابسته باشد.
- در صورت فقدان زمینه حیاتی، خروجی باید `UNKNOWN`، `NOT RUN` یا `BLOCKED` باشد؛ نه فرض پنهان.
- ثبت Frame به‌تنهایی مجوز اجرا، تغییر سخت‌افزار، انتشار یا دسترسی ایجاد نمی‌کند.

## 13. نقشه پیاده‌سازی مرحله‌ای

| مرحله | خروجی | معیار پذیرش |
|---|---|---|
| P0 — Architecture Review | تأیید واژگان، مرزها و عدم هم‌پوشانی | بازبینی UMSF، Knowledge Architecture و Engineering Fabric |
| P1 — Data Contract | JSON Schema و نمونه‌های معتبر/نامعتبر | schema validation و آزمون خطا |
| P2 — Registries & Relations | نگاشت به شناسه‌ها و predicateهای مصوب | بدون taxonomy/ID تکراری؛ روابط مجاز |
| P3 — Deterministic Core | resolver، evaluator و conflict detection پایه | آزمون واحد و آزمون تکرارپذیری |
| P4 — Graph & Search | projectionهای زمینه‌ای و فیلترهای جست‌وجو | پوشش و منشأ قابل گزارش |
| P5 — Freshness & Impact | پایش تغییر و تحلیل اثر | آزمون invalidation و dependency propagation |
| P6 — Runtime Integration | API/UI فقط پس از اثبات نیاز و قرارداد | مجوز، ممیزی، کنترل خطا و مستندات کاربر |

## 13.1 وضعیت پیاده‌سازی قرارداد نسخه 0.1

اجزای زیر اکنون در مخزن موجودند:

- [JSON Schema قرارداد Context Frame](../../schemas/darbast-context-frame.schema.json)
- [نمونه Context Frame](../../examples/darbast/context-frame.example.json)
- [اعتبارسنج مستقل قرارداد و قیود زمانی](../../tools/validate_darbast.py)
- [آزمون‌های قرارداد و قیود معنایی](../../tests/test_darbast_schema.py)

دامنه فعلی فقط اعتبارسنجی ساختاری و چند قید زمانی پایه است. Resolver، Composer، Change Impact Analyzer، ذخیره‌سازی تاریخچه، تشخیص تعارض بین رکوردها و همگام‌سازی خودکار هنوز پیاده‌سازی نشده‌اند. وجود Schema به‌معنای فعال بودن موتور زمینه نیست.

## 14. معیارهای پذیرش معماری

- [ ] DARBAST به‌عنوان چارچوب عرضی EKTA ثبت شده و مالکیت داده‌های موجود را جابه‌جا نمی‌کند.
- [ ] تفاوت Context، Meta-Context و Hypercontext با مثال و مرز روشن تعریف شده است.
- [ ] ابعاد مستقل با taxonomy و ontology موجود هم‌پوشانی ناسازگار ندارند.
- [ ] زمان اعتبار و زمان ثبت از هم تفکیک شده‌اند.
- [ ] هر ادعای زمینه‌ای به منبع/شواهد یا وضعیت صریح فقدان آن متصل است.
- [ ] تعارض‌ها حفظ و قابل داوری‌اند؛ ادغام مخرب انجام نمی‌شود.
- [ ] تغییر منبع و نسخه می‌تواند وابستگی‌های زمینه‌ای را برای بازبینی علامت‌گذاری کند.
- [ ] خروجی‌های مشتق‌شده قابل بازسازی و دارای revision منبع‌اند.
- [ ] UNKNOWN، STALE، CONFLICTED، INVALIDATED و NOT RUN از هم متمایزند.
- [ ] آزمون‌های schema، lifecycle، temporal validity، provenance، conflict و invalidation وجود دارند.
- [ ] پوشش واقعی با مخرج مشخص اندازه‌گیری می‌شود؛ ادعای «کامل» بدون سنجه ممنوع است.

## 15. تصمیم‌های باز

1. آیا نام و واژگان DARBAST پس از بازبینی معماری تثبیت شوند؟
2. آیا Context Frame به‌صورت نوع رکورد مستقل در مدل دانش ثبت شود یا به‌صورت artifact مرتبط با Entity؟
3. کدام predicateهای زمینه‌ای باید به `taxonomy/relations.yml` افزوده شوند؟
4. سیاست freshness برای انواع منبع چگونه تعریف شود؟
5. مدل دسترسی و طبقه‌بندی محرمانگی در کدام قرارداد موجود مالکیت دارد؟
6. حداقل نسخه اجرایی باید فقط schema/validator باشد یا resolver نیز در همان مرحله اضافه شود؟

تا زمان تصویب این موارد، سند و نمونه قرارداد در وضعیت PROPOSED باقی می‌مانند.

## 16. منابع داخلی و نقاط اتصال

- [Knowledge Architecture](../../docs/KNOWLEDGE_ARCHITECTURE.md)
- [Knowledge Operating Workflow](../../docs/KNOWLEDGE_OPERATING_WORKFLOW.md)
- [Context Continuity Protocol](../../docs/CONTEXT_CONTINUITY.md)
- [Unified Architecture](../../docs/UNIFIED_ARCHITECTURE.md)
- [UMSF — Universal Multidimensional System Framework](../umsf/README.md)
- [Engineering Fabric](../engineering-fabric/README.md)
- [Taxonomy relations registry](../../taxonomy/relations.yml)
- [DARBAST Registry Integration Contract](INTEGRATION_CONTRACT.md)

## 17. تاریخچه نسخه

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-11 | Initial proposed architecture baseline: context dimensions, meta-context, hypercontext, temporal/evidence model, update lifecycle and integration boundaries. |
