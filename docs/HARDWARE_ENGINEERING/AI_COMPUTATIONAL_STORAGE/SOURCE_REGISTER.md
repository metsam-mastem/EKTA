# AICS — Source Register

**Captured:** 2026-12-11  
**Review scope:** Public standards and technical architecture references  
**Rule:** Each source supports only the bounded claims recorded here. Inclusion is not proof of product conformance.

| ID | Source class | Source | Supported use | Limitations |
|---|---|---|---|---|
| AICS-SRC-001 | Standards body | [SNIA Computational Storage Architecture and Programming Model](https://www.snia.org/csarch) | Computational-storage architecture/programming model; page lists v1.2 published 2026-04-21 | Obtain exact edition and review clauses before conformance claims |
| AICS-SRC-002 | Standards body | [SNIA Computational Storage API](https://www.snia.org/csapi) | Application-to-CSx interface; page lists v1.1 published 2025-05-31 | Device-specific mapping library is required; implementation not tested |
| AICS-SRC-003 | Official technical | [SNIA — What is Computational Storage?](https://www.snia.org/education/what-is-computational-storage) | Definition: computation coupled to storage to offload host processing or reduce data movement | Educational overview, not conformance specification |
| AICS-SRC-004 | Official technical | [SNIA Computational Storage overview](https://www.snia.org/computational) | AI, analytics and data-intensive workload context; standards portfolio | General overview, not performance evidence |
| AICS-SRC-005 | Official technical | [SNIA SmartSSD architecture presentation](https://www.snia.org/sites/default/files/2025-05/SNIA-SDC22-File-System-Acceleration-Using-Computational-Storage-For-Efficient-Data-Storage.pdf) | Example combining NVMe, FPGA, local DDR and data-movement paths | Historical presentation; not a current reference design or benchmark |
| AICS-SRC-006 | Official technical | [SNIA Standards Portfolio](https://www.snia.org/tech_activities/standards/curr_standards) | Context for CS API and architecture/programming model in standards portfolio | Verify current revision at design freeze |

## Research findings and constraints
1. Computational storage is a family of architectures, including computational storage processors, drives and arrays; it is not synonymous with an SSD containing an AI model.
2. SNIA API and architecture documents define different layers: application-facing API and device architecture/programming model.
3. A host-side SDK/adapter maps an application API to a particular device/interface.
4. Moving computation closer to storage is useful only when the complete data path improves the target workload.
5. Local volatile memory and accelerator memory remain distinct from NAND persistent storage.
6. P2P DMA, direct storage-to-accelerator transfer and CXL are platform-dependent capabilities, not assumed baseline features.

## Currency and follow-up
Access date: 2026-12-11. SNIA architecture page reports v1.2 publication on 2026-04-21; exact specification clauses and errata have not been extracted in this pass. NVMe computational-program command-set details, CXL memory-device requirements, PCIe topology qualification and device security specifications remain open research tasks. No hardware was purchased, installed, built or benchmarked for this research pass.
