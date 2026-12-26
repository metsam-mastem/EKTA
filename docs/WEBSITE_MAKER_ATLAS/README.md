# Website Maker Provider Integration Dossier

**شناسه سند:** EKTA-WMA  
**نسخه مستندات:** 0.1.0  
**نوع بررسی:** Black-box / contract-driven provider integration analysis  
**موضوع:** ChatGPT Website Maker plugin and its Emergent handoff

## Classification and ownership

این سند یک اطلس دامنه‌ای مستقل نیست و در `registry/atlases.json` شناسه اطلس دریافت نمی‌کند. این مسیر برای حفظ پیوندهای قبلی باقی مانده و اکنون به‌عنوان پرونده یکپارچه‌سازی Provider خارجی Website Maker نگهداری می‌شود. مالک Factory محلی و تولید Web/PWA در EKTA، زیرسیستم UAPGE است. مرجع ترکیب آن [Website Engineering Factory Profile](../UAPGE/WEBSITE_ENGINEERING_FACTORY.md) است.

## 1. هدف و دامنه

این بسته رفتار قابل مشاهده Website Maker را از مهارت اجرایی `ai-website-maker` و قرارداد ابزار `create_website_build_link` ثبت می‌کند. این مستندات ادعای دسترسی به سورس خصوصی، مدل‌های داخلی یا backend سرویس Emergent ندارند.

تفکیک الزامی:
- **Website Maker integration:** دریافت intent، هدایت مهارت، جمع‌آوری مشخصات و ساخت build link.
- **Emergent builder:** محیط خارجی که لینک به آن هدایت می‌شود و brief را دریافت می‌کند.
- **Generated website:** خروجی احتمالی محیط خارجی؛ تولید، اجرا، انتشار و میزبانی آن در قرارداد قابل مشاهده افزونه تضمین نشده است.

## 2. خلاصه اجرایی

Website Maker یک front-door / onboarding integration برای ساخت وب‌سایت است. در حالت ساخت، ابتدا فرم سریع پنج‌سؤالی را آغاز می‌کند. اگر فرم کامل نشود یا لینک فوری تولید نشود، پنج سؤال به‌صورت متوالی و هر بار یک سؤال پرسیده می‌شود. پس از دریافت پاسخ پنجم، ابزار build-link فراخوانی می‌شود و لینک بازگشتی عیناً به کاربر ارائه می‌گردد.

در درخواست‌های کد، محتوا، برنامه‌ریزی یا بازبینی سایت موجود، درخواست باید به مهارت تخصصی مربوط هدایت شود؛ سؤال‌های پنج‌گانه onboarding نباید به‌صورت پیش‌فرض به این درخواست‌ها تحمیل شوند.

## 3. وضعیت شواهد

| مورد | وضعیت | مبنای مشاهده |
|---|---|---|
| مهارت ai-website-maker | مشاهده‌شده | متن skill در محیط افزونه |
| ابزار create_website_build_link | مشاهده‌شده | قرارداد ابزار و ورودی/خروجی |
| فرم پنج‌سؤالی | مشاهده‌شده | پاسخ اجرای اولیه: status=ask_questions و card=shown |
| لینک مستقیم build | وابسته به پاسخ‌ها | خروجی ابزار هنوز URL خالی در شروع اولیه داشت |
| موتور تولید داخلی Emergent | خارج از دامنه دسترسی | سورس/معماری backend مشاهده نشده |
| Deploy/hosting و مالکیت خروجی | تأییدنشده | در قرارداد ابزار تضمین نشده |
| ویرایش پروژه پس از ساخت | توصیف‌شده در راهنما | جزئیات فنی runtime مشاهده نشده |

## 4. قابلیت‌های ثبت‌شده

- Website، landing page، online store، portfolio، blog و booking site.
- Web app و در صورت درخواست صریح mobile app.
- مسیرهای مجزا برای code، copy/plan و review.
- تولید sitemap و starter plan در صورت درخواست برنامه.
- تولید build brief انگلیسی با جزئیات کاربر و محدودیت‌های عدم جعل واقعیت.
- ساخت لینک از طریق ابزار متصل و انتقال کاربر به Emergent.
- پشتیبانی از زبان مکالمه در onboarding؛ brief نهایی ابزار باید انگلیسی باشد.
- طراحی responsive، SEO پایه، CTA و اجزای استاندارد متناسب با نوع سایت در brief.

این فهرست، قابلیت‌های اعلام‌شده در skill است؛ به معنی آزمون مستقل تمام خروجی‌ها نیست.

## 5. مسیرهای درخواست

| Intent | مسیر |
|---|---|
| ساخت وب‌سایت/فروشگاه/Portfolio | پنج سؤال و سپس build link |
| تولید HTML/CSS/React/Next.js یا تغییر کد | website-code |
| متن، sitemap، brand kit، SEO، checklist | website-copy |
| بررسی سایت موجود و SEO/conversion audit | website-review |
| گفتگو درباره آنلاین‌کردن کسب‌وکار | onboarding مختصر و سپس سؤال اول، در صورت تناسب |

## 6. معماری مرجع

`User Intent → Skill Router → Question State → Brief Composer → Build-Link Tool → Emergent Handoff`

برای جزئیات به [ARCHITECTURE.md](ARCHITECTURE.md)، [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md)، [WORKFLOWS_AND_OPERATING_PROTOCOL.md](WORKFLOWS_AND_OPERATING_PROTOCOL.md) و [LIMITATIONS_AND_SECURITY.md](LIMITATIONS_AND_SECURITY.md) مراجعه کنید.

## 7. نمونه موردی

نمونه مفهومی SHEED PowerHub در [samples/website-maker/sheed-powerhub](../../samples/website-maker/sheed-powerhub/) قرار دارد. صفحه به‌عنوان نمونه معرفی محصول/درخواست اعلام علاقه ساخته شده و مشخصات فنی، قیمت، گواهی، موجودی یا ادعای عملکرد تأییدنشده جعل نمی‌کند.

## 8. محدودیت‌های دامنه

این افزونه در قرارداد قابل مشاهده صرفاً ابزار `create_website_build_link` را برای انتقال brief ارائه می‌کند. API مشاهده‌شده‌ای برای دریافت سورس تولیدشده، مدیریت deployment، کنترل DNS، پایگاه‌داده، پرداخت، تحلیل ترافیک یا اجرای آزمون‌های سایت در اختیار این integration نیست.

## 9. روش توسعه EKTA

- منابع و شواهد را با منشأ و تاریخ ثبت کنید.
- رفتار مشاهده‌شده، ادعای مستند، استنباط و قابلیت پیشنهادی را جدا نگه دارید.
- هیچ دسترسی به backend یا سورس خصوصی را مفروض نگیرید.
- آداپترها را با قرارداد مستقل و قابل جایگزینی طراحی کنید.
- نمونه‌ها باید runnable، کم‌وابستگی و دارای تست/چک‌لیست پذیرش باشند.
- تغییرات این بسته additive است و فایل‌های موجود را جایگزین نمی‌کند.

## 10. وضعیت بلوغ

**Documentation baseline:** ثبت شده در این شاخه.  
**Sample page:** فایل ایستا و قابل بازکردن؛ آزمون مرورگر واقعی در این تغییر اجرا نشده است.  
**Native EKTA website-generation runtime:** پیاده‌سازی نشده.  
**Emergent integration beyond link handoff:** پیاده‌سازی نشده.
