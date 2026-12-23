# Writing templates

الگوها حداقل اسکلت لازم را می‌دهند؛ بخش نامربوط را حذف کنید و بخش لازم را خالی نگذارید.

## Engineering document

    # عنوان روشن
    **Status:** PROPOSED | RESEARCHED | VERIFIED | IMPLEMENTED | VALIDATED | NOT_RUN
    **Owner:** نام تیم/نقش
    **Version:** 0.1.0
    **Last reviewed:** YYYY-MM-DD
    ## هدف
    ## دامنه
    ## پیش‌نیازها
    ## طراحی / روش
    ## شواهد و منابع
    ## محدودیت‌ها و ریسک‌ها
    ## آزمون و نتیجه
    ## تصمیم‌ها و کارهای باز
    ## تاریخچه تغییرات

## Decision record

    # ADR-NNN: عنوان تصمیم
    - Status: PROPOSED | ACCEPTED | REJECTED | SUPERSEDED
    - Date: YYYY-MM-DD
    - Owners: ...
    ## Context
    ## Decision drivers
    ## Options considered
    ## Decision
    ## Consequences
    ## Evidence
    ## Review trigger

## Audit finding

    # AUDIT-NNN: عنوان یافته
    - Severity: BLOCKER | CRITICAL | MAJOR | MINOR | SUGGESTION
    - Status: OPEN | IN_PROGRESS | FIXED | VERIFIED | ACCEPTED_RISK
    - Evidence: مسیر/شناسه/آزمون
    ## Observation
    ## Expected state
    ## Impact
    ## Root cause (if known)
    ## Remediation
    ## Verification

## Bilingual paragraph
- فارسی: یک گزاره کامل با واژگان طبیعی فارسی.
- English: ترجمه مستقل و هم‌معنا، نه ترجمه کلمه‌به‌کلمه.
- Canonical term: ExactIdentifier (در صورت نیاز).
