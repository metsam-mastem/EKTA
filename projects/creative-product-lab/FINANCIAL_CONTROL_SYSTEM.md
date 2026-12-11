# CPL Financial Control System (FCS)

**System key:** CPL-FCS  
**Version:** 0.1.0  
**Status:** PROPOSED — control specification

## Objectives
Provide traceable control over sales, receipts, purchases, expenses, liabilities, assets, inventory, job costing, cash flow, tax evidence, financial reporting and audit evidence.

FCS is a control design, not accounting software, tax advice, an audit opinion or proof of statutory compliance.

## Scope
1. Source documents and evidence index.
2. Chart of accounts, journal and general ledger.
3. Cash, bank and payment-provider clearing.
4. Accounts receivable and payable.
5. Inventory, work in progress and cost of goods sold.
6. Fixed assets and depreciation register.
7. Job/product costing and quote controls.
8. Tax ledger and filing calendar.
9. Budget, rolling cash forecast and management reports.
10. Period close, reconciliations, exception handling and audit trail.

Private customer, supplier, bank, tax and identity data must remain outside public EKTA. Public examples must be synthetic or anonymized.

## Core invariants
- Every posted journal balances exactly: total debits equal total credits.
- Every transaction has a unique ID, date, currency, source reference, preparer and status.
- Posted records are never silently overwritten or deleted. Correct them through reversal and replacement entries.
- No transaction is posted without evidence or a documented exception.
- Cash movement is not the same as revenue or expense recognition.
- Owner contributions, drawings, loans, revenue and expenses are distinct.
- Recoverable tax, nonrecoverable tax and tax collected for an authority are distinct.
- Estimates, forecasts, quotes and actuals are separately identified.
- Currency uses integer minor units or fixed-precision decimal, never binary floating point.
- Unknown jurisdictional treatment is UNKNOWN / REVIEW REQUIRED, never guessed.

## Transaction lifecycle
DRAFT → EVIDENCE_ATTACHED → REVIEWED → APPROVED → POSTED → RECONCILED → CLOSED

Alternative states: REJECTED, VOIDED_BEFORE_POSTING, REVERSED, BLOCKED.

Separate request, approval, custody, posting and reconciliation roles where feasible. A one-person operator must document compensating controls and obtain periodic independent review where practical.

## Financial dimensions
Use business unit, project/product key, job/order ID, pseudonymous counterparty reference, cost center, transaction class, tax code/jurisdiction, currency, source-document ID and reporting period.

## Required registers
| Register | Control purpose |
|---|---|
| Chart of accounts and journal | Classification and double-entry ledger |
| Cash and bank | Cashbook and statement reconciliation |
| Receivables and payables | Invoice, due date, receipt and settlement tracking |
| Expense register | Business purpose, evidence and approval |
| Inventory and WIP | Quantity, valuation and movement |
| Fixed assets | Cost, in-service date, custody and depreciation |
| Job costing | Materials, labor, overhead, scrap and rework |
| Tax ledger | Taxable base, rate, jurisdiction and filing status |
| Evidence index | Transaction-to-source traceability |
| Audit log | Actor, time, action, reason and state change |

## Operating cadence
Per transaction: capture evidence and classify promptly. Weekly: cash, overdue balances and upcoming obligations. Monthly: bank/payment reconciliation, subledger checks, inventory review and close. Tax filings follow confirmed local due dates. Annually: asset count, policy/access review and appropriate independent financial review.

## Required reports
Income statement, balance sheet, cash-flow report, receivables/payables aging, job/product contribution, inventory/WIP, tax summary, budget versus actual, and exception/audit-evidence report.

## Implementation gates
| Gate | Requirement | Status |
|---|---|---|
| FCS-0 | Confirm legal form, jurisdiction, accounting basis and reporting currency | NOT RUN |
| FCS-1 | Approve accounting policy and chart of accounts | NOT RUN |
| FCS-2 | Configure registers and protected evidence retention | NOT RUN |
| FCS-3 | Test balanced journals and reversal workflow | NOT RUN |
| FCS-4 | Verify opening balances and reconcile bank/payment accounts | NOT RUN |
| FCS-5 | Produce a closed-period financial pack | NOT RUN |
| FCS-6 | Qualified review of tax and statutory obligations | NOT RUN |

Do not represent FCS as operational until configuration, opening balances, evidence retention, access controls and test reconciliations are verified.
