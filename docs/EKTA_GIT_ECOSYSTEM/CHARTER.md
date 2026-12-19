# EKTA Git Ecosystem — Charter

## مأموریت

ساخت یک اکوسیستم مهندسی و دانش‌محور که در آن Repositoryها، پروژه‌ها، سرویس‌ها، Packageها، داده‌ها، ابزارها و محصولات با شناسه‌های پایدار، قراردادهای نسخه‌بندی‌شده و گردش‌کارهای قابل ممیزی به هم متصل شوند.

## اصول غیرقابل مذاکره

1. **Preserve before change:** هیچ تغییر تخریبی پیش از پشتیبان‌گیری و آزمون بازیابی.
2. **Local-first, hybrid-operated:** سرویس‌های اصلی باید امکان اجرا و نگهداری محلی داشته باشند؛ GitHub نقش همکاری، مرجع کد و اتوماسیون را ایفا کند.
3. **Modular boundaries:** استقلال ماژول‌ها بر اساس دامنه و چرخه عمر واقعی؛ نه خردکردن بی‌دلیل هر قابلیت به Microservice.
4. **One source of truth per domain:** هر مفهوم، Taxonomy، قرارداد یا Registry مالک canonical مشخص دارد.
5. **Machine-readable metadata:** هر Repository دارای Manifest معتبر و شناسه پایدار.
6. **Evidence-based maturity:** وضعیت‌های proposed، experimental، implemented و verified از هم جدا باشند.
7. **Reproducible delivery:** Build، Test، Release و Deployment تا حد ممکن تکرارپذیر و قابل ردیابی باشند.
8. **Least privilege:** توکن‌ها، Secrets، Runnerها و سرویس‌ها حداقل دسترسی لازم را داشته باشند.
9. **Open interfaces:** وابستگی به GitHub نباید اجرای محلی را ناممکن کند.
10. **Human approval for destructive actions:** حذف، انتقال مالکیت، تغییر visibility و archive نهایی نیازمند تأیید صریح و ثبت‌شده است.

## محدوده

شامل: Governance، Foundation، Platform، Services، Engines، Applications، AI، Hardware/Firmware، Knowledge، Research، Factory و Operations.

خارج از محدوده خودکار: انتقال بی‌اجازه لایسنس، کپی اسرار، حذف داده، ادغام اجباری PRها، تغییر visibility و فعال‌سازی خودکار سرویس‌های دارای اثر فیزیکی.

## مدل استقرار سازمانی

هدف یک GitHub Organization مرکزی است. تا زمان ایجاد و تأیید آن، مخزن `metsam-mastem/EKTA` محل ثبت معماری و اسناد Bootstrap باقی می‌ماند. ایجاد Organization از طریق ابزار متصل فعلی در دسترس نبود؛ بنابراین نباید آن را ایجادشده فرض کرد.

## معیار موفقیت

- هر مخزن در Registry ثبت شده باشد.
- Manifest آن اعتبارسنجی شود.
- وابستگی‌ها و مالکیت‌ها مشخص باشند.
- Backup با checksum و آزمون بازیابی مستند باشد.
- CI پایه فعال و قابل مشاهده باشد.
- انتشار هر جزء به نسخه و provenance قابل ردیابی منتهی شود.
- سرویس‌های کلیدی بدون داشبورد مرکزی نیز قابل اجرا و بازیابی باشند.
