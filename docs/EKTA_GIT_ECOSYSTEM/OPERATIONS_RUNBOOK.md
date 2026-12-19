# EKTA Git Ecosystem — Operations Runbook

## Bootstrap

1. بررسی شاخه و وضعیت فعلی EKTA.
2. حفظ این مستندات در یک commit مستقل.
3. دریافت snapshot تازه از فهرست Repositoryها.
4. تکمیل inventory و ثبت مالکیت.
5. انتخاب محل Backup مستقل.
6. اجرای backup و checksum.
7. اجرای restore test.
8. ثبت evidence و approval.
9. ایجاد Organization واحد با اقدام مالک و انتقال کنترل‌شده.
10. انتقال/ایجاد پروژه‌های جدید پس از آماده‌شدن مقصد.
11. آرشیو read-only مخازن قدیمی فقط پس از عبور از Gate.

## Backup record fields

```yaml
repository: owner/name
backup_id: backup-YYYYMMDD-001
created_at: ISO-8601
git_mirror: path-or-uri
bundle: path-or-uri
lfs_verified: false
metadata_export: path-or-uri
issues_pr_export: path-or-uri
sha256_manifest: path-or-uri
restore_test:
  status: not-run
  tested_at: null
approval:
  owner: null
  approved_at: null
archive_eligible: false
```

## Incident response

- توقف هرگونه migration و write.
- ثبت زمان، مخزن، branch و commit SHA.
- نگهداری log و artifactها.
- بازیابی در clone جداگانه؛ هرگز روی تنها نسخه موجود آزمایش نکنید.
- مقایسه checksum و refs.
- اطلاع‌رسانی و ثبت postmortem.

## Stop conditions

- backup ناقص یا checksum نامعتبر.
- LFS یا submodule غیرقابل بازیابی.
- Secret افشا شده یا دسترسی نامشخص.
- license/provenance نامعلوم برای محتوای منتقل‌شونده.
- تعارض شناسه یا نام مخزن.
- شکست restore test.
- نبود تأیید مالک برای عملیات مخرب.

## Current execution ledger

- Documentation commit: pending confirmation from API response.
- Repository backup: not executed by this documentation change.
- Repository archive/delete: not executed.
- Organization creation: not executed.
