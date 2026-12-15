# PowerBox P30 — Progress Ledger

**Last updated:** 2026-12-15  
**Current revision:** 0.2.0  
**Current phase:** Requirements capture + conceptual mechanical/electrical architecture

| Work package | State | Evidence |
|---|---|---|
| User requirements | RESEARCHED | DECISION_LOG D-001/D-002 |
| Container internal dimensions | USER_MEASURED | 300×220×70 mm |
| Mechanical architecture | PROPOSED | MECHANICAL_DESIGN |
| Mechanical parametric envelope | IMPLEMENTED | OpenSCAD concept file |
| Exploded/top-layout vectors | IMPLEMENTED | SVG files |
| Battery selection | BLOCKED | Exact commercial pack not selected |
| Power electronics selection | BLOCKED | Exact PD/MPPT/Qi modules not selected |
| Detailed electrical schematic | NOT RUN / NOT DESIGNED | Only block architecture exists |
| Final cut patterns | BLOCKED | External tub dimensions and actual components missing |
| Physical mock-up | NOT BUILT | No physical work evidence |
| Electrical tests | NOT RUN | No test records |
| Safety validation | NOT RUN | No independent review |

## Next execution sequence
1. Capture outer container geometry and latch/hinge locations.
2. Select candidate 12.8V LiFePO4 20Ah pack and obtain datasheet, dimensions, mass and BMS details.
3. Validate fit; create a separate 30Ah cartridge only if geometry and mass permit.
4. Select exact USB-C PD, USB-A, Qi and MPPT modules.
5. Generate detailed CAD, panel cutouts and connector positions from component drawings.
6. Build a non-powered mechanical mock-up.
7. Review and test mechanical fit before any powered assembly.
8. Complete electrical design calculations and independent safety review.
