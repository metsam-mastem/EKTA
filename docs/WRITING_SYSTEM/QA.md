# QA — Writing Quality Assurance

## محورهای کنترل
| محور | بررسی | نوع |
|---|---|---|
| Meaning | صحت، دامنه، عدم تناقض | انسانی/تخصصی |
| Structure | تیتر، ترتیب، پیوستگی | انسانی + lint |
| Persian | املاء، نیم‌فاصله، نشانه‌ها | انسانی + lint |
| English | grammar، spelling، consistency | ابزار + انسانی |
| Bidi | RTL/LTR، پرانتز و لینک | lint + render |
| Evidence | منبع، تاریخ، وضعیت | انسانی/ابزاری |
| Format | Markdown، موبایل، PDF | render |
| Lifecycle | نسخه، مالک، تغییرات | بازبینی |

## شدت یافته‌ها
- **Blocker:** معنای خطرناک/غلط، جعل منبع، دستور آسیب‌زا، داده حساس افشاشده.
- **Critical:** محتوای اصلی گمراه‌کننده، شکست جدی رندر یا ارجاع حیاتی شکسته.
- **Major:** تناقض، اصطلاح ناسازگار، ساختار ناقص یا اشکال دوزبانه مؤثر.
- **Minor:** غلط تایپی یا ناهماهنگی محدود.
- **Suggestion:** بهبود اختیاری.

## قواعد lint پیشنهادی
- UTF-8 و newline یکنواخت.
- نبود فاصله انتهایی و خطوط خالی افراطی.
- تشخیص حروف عربی مشابه در متن فارسی به‌صورت هشدار.
- تشخیص نشانه‌گذاری لاتین مشکوک در جمله فارسی.
- بررسی لینک‌های نسبی فایل و fragment تیترهای Markdown در فایل‌های ورودی ابزار؛ دامنه محدود و بدون بررسی URL خارجی.
- عدم اصلاح خودکار محتوای fenced code، inline code، URL، نقل‌قول و داده ماشین‌خوان.
- گزارش شماره خط، قانون، شدت و پیشنهاد اصلاح.

## محدودیت اتوماسیون
تشخیص زبان، نیم‌فاصله، املاء و دستور در همه جمله‌ها با regex قابل اعتماد نیست. ابزار باید موارد مشکوک را گزارش کند، نه اینکه بدون تأیید تغییر دهد. کیفیت ترجمه، دقت علمی، انسجام استدلال و نمایش واقعی نیازمند بازبینی انسانی/رندر است.

## پذیرش
گزارش QA باید شامل نسخه ابزار، فرمان اجرا، محیط، تعداد خطا/هشدار، موارد مستثنا و نتیجه بازبینی باشد. اگر اجرا نشده، صریحاً «Not run» درج شود.


## Terminology QA (initial)
- Registry schema version is validated before scanning.
- Duplicate aliases are rejected case-insensitively.
- Alias matching is case-insensitive and token-boundary aware.
- Inline code, fenced code and URL payloads are excluded from scanning.
- Findings are advisory and never auto-corrected.
- Registry scope is provisional; repository-wide glossary reconciliation remains NOT RUN.


## Document lifecycle QA (initial)
- Registry schema and scope are explicit.
- Document IDs and paths must be unique.
- Paths must remain inside the repository and resolve to files.
- Lifecycle status must belong to the declared vocabulary.
- Semantic version and ISO dates are checked.
- Review overdue is a warning, not an automatic status change.
- `VALIDATED` requires a PASS result and exact commit SHA.
- `SUPERSEDED` requires a successor reference.
- The validator is read-only and does not approve, promote or rewrite documents.
- Coverage is limited to the Writing System registry; repository-wide documentation inventory is NOT RUN.
