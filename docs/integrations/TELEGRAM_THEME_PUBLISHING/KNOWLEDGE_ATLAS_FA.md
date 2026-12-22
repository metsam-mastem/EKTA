# اطلس دانش مهندسی پوسته و انتشار محتوای تلگرام

**Document ID:** EKTA-KA-TTCPE-0001  \n**شناسه:** EKTA-KA-TTCPE-0001  
**دامنه:** Telegram client themes، channel content formatting، asset generation، package delivery و publication boundaries  
**وضعیت:** RESEARCHED / IMPLEMENTED در سطح مستندات و مولد محلی؛ آزمون کلاینت واقعی NOT RUN

## 1. تفکیک دامنه

| حوزه | تعریف | مالکیت |
|---|---|---|
| Client Theme | رنگ‌ها و اجزای رابط برنامه تلگرام روی دستگاه نصب‌کننده | فایل پوسته / Telegram Theme Engine |
| Chat Wallpaper | پس‌زمینه گفتگو یا کانال، تابع قابلیت‌ها و محدودیت‌های تلگرام | Telegram Wallpaper API / client |
| Channel Content | متن، Markdown/HTML، تصاویر، ویدئو، پیوند و ساختار پست | مدیر کانال / Bot API |
| Brand System | پالت، تایپوگرافی، قواعد بصری و توکن‌های طراحی | manifest برند |
| Theme Package | فایل پوسته، پیش‌نمایش، metadata، hash و ZIP | TTCPE Generator |
| Publishing Transport | ارسال پیام یا رسانه به کانال | ESPC / Telegram Connector با approval |

این حوزه‌ها نباید در یک فایل یا یک مجوز اجرایی ادغام شوند.

## 2. مدل پوسته تلگرام

Telegram از قالب‌های پوسته وابسته به موتور و پلتفرم استفاده می‌کند. مستندات رسمی، Theme Editor را برای ساخت و ویرایش پوسته و پیوند `t.me/addtheme/<name>` را برای اشتراک پوسته ابری معرفی می‌کنند.

فایل تولیدشده محلی در TTCPE یک خروجی candidate است. پذیرش واقعی آن به فرمت پشتیبانی‌شده در نسخه کلاینت هدف و آزمون import وابسته است. پسوند فایل به‌تنهایی تضمین سازگاری نیست. MIME و format برای بارگذاری cloud-theme نیز باید مطابق کلاینت باشد.

## 3. مدل کانال

پست کانال یک شیء محتوایی است، نه پوسته رابط کاربری. برای خوانایی:
- تیتر کوتاه و مستقل؛
- بدنه ساده و پاراگراف‌بندی‌شده؛
- بلوک کد فقط برای لاگ، فرمان، نسخه و شناسه؛
- لینک منبع و وضعیت شواهد؛
- پرهیز از اتکای معنایی به رنگ، چون کلاینت‌ها و کاربران پوسته‌های متفاوت دارند.

## 4. رنگ و دسترس‌پذیری

- رنگ‌ها با HEX شش‌رقمی ذخیره می‌شوند.
- کنتراست متن/پس‌زمینه باید برای متن اصلی حداقل 4.5:1 و برای متن بزرگ حداقل 3:1 ارزیابی شود.
- رنگ تنها حامل وضعیت نباشد؛ برچسب متنی PASS/FAIL/NOT RUN/BLOCKED نیز درج شود.
- پالت صنعتی نمونه GitHaaa: Graphite `#101519`، Steel `#29343C`، Signal Amber `#E6A23C`، Status Green `#62B88A`.

## 5. بسته‌بندی و تبارشناسی

هر خروجی باید شامل موارد زیر باشد:
1. شناسه و نسخه manifest ورودی؛
2. نسخه مولد؛
3. فایل‌های تولیدشده و نقش هر فایل؛
4. SHA-256 هر خروجی؛
5. زمان تولید UTC؛
6. وضعیت آزمون و سازگاری کلاینت؛
7. منبع و مجوز هر asset خارجی (در این نسخه از asset خارجی استفاده نمی‌شود).

ZIP صرفاً ظرف تحویل است؛ منبع قابل بازتولید، manifest و فایل‌های ورودی‌اند.

## 6. امنیت و انتشار

- هیچ Bot Token، session، API key یا داده محرمانه‌ای وارد manifest، ZIP یا Git نمی‌شود.
- ساخت محلی هیچ پیام خارجی ارسال نمی‌کند.
- انتشار از مسیر ESPC انجام می‌شود و باید approval ledger و هویت مجاز فراخوان را رعایت کند.
- محتوای ورودی از تلگرام untrusted است.
- cloud theme publishing و channel publishing دو عملیات جدا هستند.

## 7. واژگان وضعیت

- PROPOSED: پیشنهاد طراحی؛
- RESEARCHED: مستندات/منابع بررسی شده؛
- IMPLEMENTED: کد یا سند در مخزن موجود است؛
- VALIDATED: آزمون دقیق با شواهد اجرا شده؛
- NOT RUN: اجرا نشده؛
- BLOCKED: مانع مشخص وجود دارد؛
- DEPRECATED: با ارجاع به جانشین و دلیل کنار گذاشته شده است.

## 8. منابع اولیه

- Telegram Themes: https://core.telegram.org/themes
- Telegram API Themes: https://core.telegram.org/api/themes
- account.uploadTheme: https://core.telegram.org/method/account.uploadTheme
- Telegram Bot API: https://core.telegram.org/bots/api
- WCAG 2.2 contrast minimum: https://www.w3.org/TR/WCAG22/#contrast-minimum

دسترسی و تاریخ بازبینی منابع باید در بازبینی دوره‌ای به‌روزرسانی شود. این اطلس جایگزین آزمون روی نسخه واقعی تلگرام نیست.
