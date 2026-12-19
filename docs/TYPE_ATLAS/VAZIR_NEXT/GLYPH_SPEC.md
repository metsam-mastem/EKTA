# Glyph and Script Specification

## Persian / Arabic-script core
Persian alphabet and contextual shaping; Arabic core only where explicitly tested; Persian and Arabic digits; punctuation; tatweel; hamza forms; combining marks; ZWNJ U+200C and ZWJ U+200D. Urdu and other extended Arabic-script languages are staged separately and must not be claimed without dedicated review.

## Latin
Basic Latin, Latin-1 Supplement and selected Latin Extended ranges based on a published language matrix. Include accents, punctuation, ligatures where appropriate, currency, fractions and technical symbols. Mono requires tabular alignment.

## OpenType feature audit
Implement only features supported by source data: ccmp, locl, rlig, liga, calt, kern, mark, mkmk, curs where needed, plus case/frac/tnum/pnum/lnum/onum and stylistic sets only when actually designed. Persian shaping must be validated through HarfBuzz; do not rely on manually encoded presentation forms.

## Proof strings
Persian: فارسی، وزیر، می‌روم، خانه‌ها، کتاب‌خوانی، مسئولیت، آذربایجان، پِژوهش، گچ‌پژ، ژرف، «گیومه»، (پرانتز)، ؛ ؟ ٪
Digits: ۰۱۲۳۴۵۶۷۸۹ / ٠١٢٣٤٥٦٧٨٩ / 0123456789
Latin: The quick brown fox jumps over the lazy dog. / AVATAR To Wa Yo fi fl ffi / Ill1 | O0 | rn m | cl d | S5 | B8
Accents: ÀÁÂÃÄÅ Æ Ç ÈÉÊË ÌÍÎÏ Ñ ÒÓÔÕÖ Ø ÙÚÛÜ Ý
Mixed: EKTA — اطلس مهندسی تایپوگرافی 2026 / نسخه Vazir Next 1.0 — Build 001 / قیمت: ۱۲۳٫۴۵ € | USD 123.45

These are test strings, not a claim that the glyphs are already implemented.
