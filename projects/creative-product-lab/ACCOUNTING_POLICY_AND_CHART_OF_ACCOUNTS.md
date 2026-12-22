# CPL — Accounting Policy and Chart of Accounts

**Version:** 0.1.0  
**Status:** PROPOSED — requires entity and jurisdiction review

## 1. Configuration decisions
Before live posting, document legal form, operating jurisdiction(s), statutory accounting framework, cash/accrual basis where permitted, functional and presentation currency, fiscal year, inventory valuation method, capitalization threshold, depreciation methods/useful lives, revenue recognition, owner transaction treatment, document retention and privacy requirements.

These are unresolved configuration inputs. A qualified local accountant must confirm statutory treatment.

## 2. Suggested management chart
Codes are a starting management template, not a claim of statutory compliance.

| Code | Account | Class | Normal balance |
|---|---|---|---|
| 1000 | Cash on hand | Asset | Debit |
| 1010 | Bank accounts | Asset | Debit |
| 1020 | Payment processor clearing | Asset | Debit |
| 1100 | Trade receivables | Asset | Debit |
| 1110 | Other receivables | Asset | Debit |
| 1200 | Raw materials inventory | Asset | Debit |
| 1210 | Work in progress | Asset | Debit |
| 1220 | Finished goods inventory | Asset | Debit |
| 1300 | Recoverable input tax | Asset | Debit |
| 1500 | Tools and equipment | Asset | Debit |
| 1510 | Accumulated depreciation | Contra-asset | Credit |
| 2000 | Trade payables | Liability | Credit |
| 2010 | Accrued expenses | Liability | Credit |
| 2020 | Customer deposits / contract liabilities | Liability | Credit |
| 2100 | Tax payable / collected tax | Liability | Credit |
| 2200 | Loans payable | Liability | Credit |
| 3000 | Owner capital / equity | Equity | Credit |
| 3010 | Owner drawings / distributions | Equity contra-account | Debit |
| 4000 | Engineering service revenue | Revenue | Credit |
| 4010 | Craft and fabrication revenue | Revenue | Credit |
| 4020 | Product sales revenue | Revenue | Credit |
| 4090 | Discounts, refunds and returns | Contra-revenue | Debit |
| 5000 | Materials consumed / cost of goods sold | Direct cost | Debit |
| 5010 | Direct production labor | Direct cost | Debit |
| 5020 | Outsourced production | Direct cost | Debit |
| 5030 | Packaging and fulfillment | Direct cost | Debit |
| 5100 | Rework and production waste | Direct cost / variance | Debit |
| 6000 | Workshop occupancy | Operating expense | Debit |
| 6010 | Utilities and connectivity | Operating expense | Debit |
| 6020 | Software and subscriptions | Operating expense | Debit |
| 6030 | Repairs and maintenance | Operating expense | Debit |
| 6040 | Marketing and sales | Operating expense | Debit |
| 6050 | Professional and accounting fees | Operating expense | Debit |
| 6060 | Payment and banking fees | Operating expense | Debit |
| 6070 | Transport and travel | Operating expense | Debit |
| 6080 | Insurance and permits | Operating expense | Debit |
| 6090 | Depreciation expense | Operating expense | Debit |
| 7000 | Interest expense | Finance cost | Debit |
| 8000 | Other income | Other income | Credit |

Use separate subaccounts for each bank, tax type, product family or cost center when material. Avoid mixing personal and business transactions.

## 3. Recognition principles
- Revenue follows the applicable accounting framework and contract performance, not merely a quote or cash receipt.
- Customer deposits are tracked separately until the applicable recognition condition is met.
- Expenses are recorded under the selected accounting basis with invoice/receipt and business purpose.
- Inventory purchases are distinguished from materials consumed.
- Fixed assets are capitalized only when policy and applicable rules support it.
- Owner funding is equity or liability according to legal substance, never sales revenue.
- Loan principal is not an expense; interest is separately classified.
- Tax is classified by jurisdiction, code, recoverability and filing period after professional confirmation.

## 4. Posting controls
Each journal has at least two lines and balances exactly. Account codes must be active, period open, currency and source reference present, and manual journals justified and reviewed. Backdated entries after close require controlled reopening and audit logging. Suspense accounts require an owner and clearance deadline.

## 5. Opening balances
Do not invent opening balances. Build the schedule from verified cash/bank statements, receivables, payables, inventory count, assets, loans and owner equity. Reconcile before the first live period. Unexplained differences remain explicit exceptions.
