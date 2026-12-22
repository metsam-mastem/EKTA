# CPL — Bookkeeping, Journal and Evidence Schema

**Version:** 0.1.0  
**Status:** PROPOSED data contract

## 1. Transaction record
Required fields: transaction_id, transaction_date, posting_date, period_id, transaction_type, counterparty_ref (pseudonymous in public records), description, business_purpose, currency, amount_minor_units, tax_jurisdiction, tax_code, taxable_base_minor_units, tax_minor_units, source_document_id, project_key, job_id, cost_center, preparer, approver, posting_user, status and timestamps.

Do not store bank account numbers, tax IDs, addresses, signatures or customer personal data in public files.

## 2. Journal structure
Header: journal_id, transaction_id, date, period, currency, description, source_document_id, status, created_by, approved_by and posted_at.

Line: line_id, journal_id, line_number, account_code, debit_minor_units, credit_minor_units, tax_code, dimensions and memo.

Validation rules:
1. Debit and credit are non-negative integers in the currency's minor unit.
2. A line cannot contain both a debit and a credit greater than zero.
3. Every posted journal has at least two lines.
4. Total debit equals total credit exactly, per journal and currency.
5. Referenced accounts and periods exist; period is open.
6. Source evidence or an approved exception is present.
7. Posted journal lines are immutable.

For currencies without two decimal places, use the defined minor-unit exponent. Do not hard-code cents universally.

## 3. Evidence index
Fields: evidence_id, document_type, issuer_ref, document_number, issue_date, due_date, service_or_supply_date, gross_amount, net_amount, tax_amount, currency, private_file_location, content_hash, related_transaction_ids, verification_status, verified_by, verified_at, retention_until and access_classification.

Document types include invoice, receipt, bank statement, payment confirmation, contract, delivery note, timesheet, supplier quote, tax filing and inventory count sheet.

Store document bytes in a protected private system. Public EKTA contains schemas, synthetic examples and redacted metadata only.

## 4. Correction model
Never erase a posted transaction. Create a reversal journal linked to the original, record reason and evidence, create the replacement transaction, preserve all identifiers and record approver/timestamps. Voiding is allowed only before posting and must retain the void event.

## 5. Evidence states
MISSING → RECEIVED → READABLE → MATCHED → VERIFIED

Exception states: DISPUTED, DUPLICATE, INCOMPLETE, REJECTED, NOT_APPLICABLE.

File existence alone does not prove amount, business purpose, tax treatment or posting correctness.

## 6. Reconciliation keys
- Bank: statement line ↔ cashbook transaction ↔ journal.
- Payment provider: payout batch ↔ fee ↔ clearing account ↔ bank receipt.
- Receivables: invoice ↔ customer balance ↔ receipt ↔ bank.
- Payables: supplier invoice ↔ payable ↔ payment ↔ bank.
- Inventory: opening + receipts - issues - scrap ± approved adjustments = closing.
- Fixed assets: opening cost + additions - disposals = closing cost; depreciation separately reconciled.
- Tax: tax ledger ↔ filed return ↔ payment/refund evidence.

## 7. Data-quality checks
Detect duplicate transaction/document numbers, missing evidence, unbalanced journals, invalid accounts, closed-period posting, implausible dates, currency mismatch, tax amount anomalies, stale clearing items, negative inventory, unexplained count variances and edits to posted entries without reversals.
