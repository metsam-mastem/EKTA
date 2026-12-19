# FontLab Test Matrix

| ID | Area | Test | Status |
|---|---|---|---|
| FL-T-001 | Inventory | Recognize supported extensions case-insensitively | Required |
| FL-T-002 | Inventory | Hash file contents using SHA-256 | Required |
| FL-T-003 | Inventory | Empty directory returns zero records | Required |
| FL-T-004 | Inventory | Missing path returns a clear non-zero CLI status | Required |
| FL-T-005 | Inventory | Single file path is accepted | Required |
| FL-T-006 | Metadata | FontTools missing is a non-fatal explicit state | Required |
| FL-T-007 | Metadata | Malformed font returns inspection error without crashing scan | Required |
| FL-T-008 | Database | Repeated upsert is idempotent | Required |
| FL-T-009 | Database | Metadata and variable axes persist | Required |
| FL-T-010 | Output | JSON is UTF-8 and machine-readable | Required |
| FL-T-011 | CLI | Doctor emits JSON and exits successfully | Required |
| FL-T-012 | Safety | No network or font installation occurs | Required |
| FL-T-013 | Cross-platform | Windows/Linux/macOS path and permission behavior | Later |
| FL-T-014 | Integration | FontForge/fontmake/HarfBuzz/FreeType adapters | Later |
| FL-T-015 | Typography | Arabic, Persian, Latin, Indic, CJK, RTL and mixed-script corpus | Later |

Test status must be updated only from actual execution. A test listed here is not a passing test.
