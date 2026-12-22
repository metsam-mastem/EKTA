# CPL — Internal Controls and Audit Protocol

**Version:** 0.1.0  
**Status:** PROPOSED control framework

## 1. Objectives
Protect cash/assets, prevent duplicate or unauthorized payments, ensure complete records, detect errors, preserve evidence and support reliable reporting.

## 2. Role separation
Where feasible separate requestor, approver, purchaser, receiver, payment releaser, bookkeeper/poster, reconciler and reviewer.

For a sole operator, apply compensating controls: sequential source-document numbering, dual evidence for cash/bank items, read-only statements, monthly independent review where practical, restricted access, documented self-approval exceptions and no deletion of posted records.

## 3. Control matrix
| ID | Risk | Control | Evidence | Frequency |
|---|---|---|---|---|
| IC-01 | Personal/business mixing | Separate business cash/bank channel where practical | Reconciliation | Monthly |
| IC-02 | Missing sales | Sequential invoice/order register matched to receipts | Invoice sequence | Monthly |
| IC-03 | Duplicate supplier payment | Duplicate invoice/payee/amount check | AP review | Every payment |
| IC-04 | Unauthorized spend | Pre-approval against budget and cash forecast | Approval record | Every non-routine spend |
| IC-05 | Unsupported expense | Receipt/invoice and business purpose | Evidence index | Every posting |
| IC-06 | Invalid journal | Automated balance/account/period checks | Validation output | Every posting |
| IC-07 | Unrecorded cash | Cash count and cashbook reconciliation | Count sheet | Weekly/monthly |
| IC-08 | Bank mismatch | Statement-to-ledger reconciliation | Reconciliation report | Monthly |
| IC-09 | Inventory loss | Controlled movements and physical counts | Variance report | Monthly/quarterly |
| IC-10 | Asset loss | Asset register and custody check | Verification record | Quarterly/annually |
| IC-11 | Missed tax deadline | Filing calendar and named owner | Filing/payment evidence | Per due date |
| IC-12 | Record tampering | Least-privilege access and correction trail | Audit log | Continuous |
| IC-13 | Privacy breach | Protected storage and redacted exports | Access review | Quarterly |
| IC-14 | Close manipulation | Locked periods and controlled reopening | Period change log | Monthly |

## 4. Audit trail
For each create, approve, post, reverse, reconcile, reopen and export event record event_id, entity_type/id, action, actor, UTC timestamp, previous/new state, reason, evidence references, approval reference and system identifier where appropriate.

Logs should be append-only to the extent supported. Protect backups and credentials. Git history tracks specification changes but does not replace transaction-level audit logging.

## 5. Reconciliation
Obtain original third-party statement/count evidence; confirm period/currency/completeness; match items to ledger; classify timing differences, fees, missing items, duplicates and errors; prepare supported adjustments; obtain approval; post corrections; rerun reconciliation; assign unresolved items; archive evidence.

Never plug an unexplained difference to miscellaneous expense merely to force agreement.

## 6. Audit sampling and exceptions
Risk-based samples should cover high-value, unusual, manual, related-party, cash and period-end transactions. Record severity, amount at risk, root cause, owner, due date, remediation and retest result.

Statuses: PASS, FAIL, NOT RUN, BLOCKED, EXCEPTION OPEN, RETEST REQUIRED. No control is PASS without dated evidence.

## 7. Fraud/error indicators
Escalate duplicate invoice numbers, split purchases near approval limits, round-amount patterns, changed supplier bank details, unexplained credit notes, repeated cash withdrawals, late journals, negative inventory and frequent period reopening.

## 8. Audit readiness pack
Approved policy/chart, transaction register, journal/general ledger, bank/payment reconciliations, sales/purchase sequences, receivable/payable aging, inventory count/valuation, asset register, tax returns/payment evidence, payroll/contractor records where applicable, approvals/exceptions/audit logs and financial statements.

This is an internal control design, not an independent statutory audit or assurance opinion.
