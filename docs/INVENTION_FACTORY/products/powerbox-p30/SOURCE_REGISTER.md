# PowerBox P30 — Source & Provenance Register

**Access date:** 2026-12-15  
**Rule:** vendor reference designs are design evidence, not proof of product validation. Standards references require scope/applicability review.

| ID | Source | Type | Supported use | Limits / status |
|---|---|---|---|---|
| SRC-P30-001 | Texas Instruments, PMP41062, https://www.ti.com/tool/PMP41062 | Vendor reference design | 100W bidirectional USB-C PD architecture for 4–10 cell battery applications; integrated PD controller and charger controller | Reference design; not automatically a compatible drop-in board; verify cell count, charge profile, BOM and design files |
| SRC-P30-002 | Texas Instruments, PMP41083, https://www.ti.com/tool/PMP41083 | Vendor reference design | 100W USB-C PD charging design for 4–10 cell batteries | Vendor reference; not product certification or independent validation |
| SRC-P30-003 | Texas Instruments, PMP40801, https://www.ti.com/tool/PMP40801 | Vendor reference design | USB-C PD buck-boost conversion from 12V/19V input to negotiated output rails | The specific input/output current limits must be checked for selected variant |
| SRC-P30-004 | Wireless Power Consortium, Qi Specification — Foreign Object Detection v1.3, https://www.wirelesspowerconsortium.com/media/klfjiwfh/qi-v13-fod.pdf | Standards/specification material | Metallic foreign objects can heat in the magnetic field; transmitter should detect/limit/stop transfer; temperature monitoring and shielding are relevant | Obtain and review the full applicable current Qi specification and module certification |
| SRC-P30-005 | IEC 62133-2:2021, scope summary via FDA recognition record, https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=46161 | Safety standard reference | Safety requirements/tests for portable sealed secondary lithium cells and batteries | FDA page is a scope summary, not the full IEC standard; applicability and market requirements require expert review |
| SRC-P30-006 | Texas Instruments, PMP40001, https://www.ti.com/tool/PMP40001 | Vendor reference design | USB-C PD source reference for 2–3 cell input, up to 60W | Not directly a 4S LiFePO4 design; listed as comparative architecture only |

## Claim-to-source mapping

- C-P30-001: 100W bidirectional USB-C PD architectures exist for multi-cell battery applications → SRC-P30-001 / SRC-P30-002.
- C-P30-002: Qi transmitter design must account for foreign-object heating and detection/limiting/termination → SRC-P30-004.
- C-P30-003: IEC 62133-2 concerns safety of portable sealed secondary lithium cells/batteries → SRC-P30-005.
- C-P30-004: 12V-class input can be converted to USB-C PD output using buck-boost architecture → SRC-P30-003.

## Research gaps
- Exact 4S LiFePO4 commercial pack datasheet and safety/transport documents.
- 4S LiFePO4 MPPT/charger manufacturer documentation.
- Selected Qi transmitter's compliance/certification, FOD behavior and thermal limits.
- USB-C PD module's exact PDOs, input voltage range, continuous output rating and thermal derating.
- Connector, fuse, wire and enclosure material datasheets.
- Applicable product, battery transport, EMC and radio requirements for target sales market.

No third-party binary, CAD, PCB design or firmware is copied into EKTA by this register.
