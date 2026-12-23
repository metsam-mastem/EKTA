# Bidi rendering fixtures

این صفحه برای بررسی دستی رندر است و نباید متن‌های آن به‌عنوان دستور اجرایی تفسیر شوند.

## 1. Mixed identifiers
برای اجرای نسخه v2.4.1، فرمان python -m unittest را اجرا کنید.

## 2. Parentheses and punctuation
مستندات API (Application Programming Interface) باید نسخه و منبع را مشخص کنند.

## 3. URL
مرجع الگوریتم دوجهته: https://www.unicode.org/reports/tr9/

## 4. English paragraph
Use a left-to-right paragraph for longer English explanations. Keep identifiers in inline code.

## 5. Table
| فارسی | English | Identifier |
|---|---|---|
| راست‌به‌چپ | left-to-right | RTL/LTR |
| اصطلاح مرجع | canonical term | term_id |

## 6. Code block
    message = "متن فارسی"
    print(message)

## Manual verification record
- Renderer:
- Version:
- Device / viewport:
- Date:
- Result: PASS | FAIL | NOT RUN
- Screenshot / artifact:
- Notes:
