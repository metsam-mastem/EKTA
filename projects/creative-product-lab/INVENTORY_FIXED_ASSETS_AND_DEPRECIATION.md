# CPL — Inventory, Work in Progress and Fixed Assets

**Version:** 0.1.0  
**Status:** PROPOSED control procedure

## 1. Inventory classes
Track raw paper/pulp/fibers/binders/coatings/reinforcement, electronic components/modules, work in progress, finished goods, packaging/consumables and customer-owned materials held temporarily.

Item fields: item_id, description, unit, supplier_ref, storage_location, reorder_lead_time, lot/batch, received_date, quantity, unit_cost, valuation_method and handling notes.

## 2. Inventory movements
Controlled types: RECEIPT, ISSUE_TO_JOB, RETURN_FROM_JOB, TRANSFER, SCRAP, CUSTOMER_RETURN, COUNT_ADJUSTMENT.

Each movement records quantity, date, source document, job/batch, operator and reason.

Closing quantity = opening + receipts + returns in - issues - scrap - returns out ± approved adjustments.

Track mass/volume as well as counts for craft materials where useful. Record moisture/drying state when it materially affects papier-mâché yield or weight. Negative stock is an exception.

## 3. Valuation and WIP
Select an accounting-framework-compliant valuation method with a qualified accountant and apply it consistently. Do not value inventory at retail price. Review obsolete, damaged and slow-moving items. Assign WIP a job/batch ID, stage, revision, accumulated materials, direct labor, outsourced cost, inspection state and expected completion. Do not capitalize overhead or labor without approved policy.

## 4. Fixed asset register
Fields: asset_id, description, serial/model, custody location, acquisition date, supplier, source_document_id, cost/currency, tax treatment, in-service date, asset class, capitalization policy, useful life, residual value, depreciation method, accumulated depreciation, impairment/disposal details, verification date and custodian.

Tools, test instruments, computers and workshop equipment must be assessed against the approved capitalization threshold and local rules. A tool purchase is not automatically a fixed asset.

## 5. Depreciation
Calculate only after asset classification, in-service date, useful life, residual value and method are approved. Keep accounting depreciation separate from tax depreciation/capital allowances.

## 6. Custody and counts
Assign custodians to portable/high-value tools, log loans/returns, perform periodic counts, investigate variances, approve write-offs/disposals and record reuse/recovery separately from saleable inventory.

Opening stock count, valuation, asset register, capitalization threshold and depreciation policy: NOT RUN.
