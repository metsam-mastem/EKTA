# BAIE — Primary source register

**Status:** RESEARCH PLAN; these are authoritative discovery entry points, not proof that every revision has been reviewed.

| Source family | Primary source | Intended use | Review rule |
|---|---|---|---|
| IEEE standards | https://standards.ieee.org/ | IEEE 802, signaling, interconnect and interface standards | Record exact standard number, revision, corrigenda and access/licensing conditions. |
| PCI-SIG | https://pcisig.com/specifications | PCI Express specifications and compliance ecosystem | Use applicable generation, form factor and electrical/mechanical specification. |
| USB-IF | https://www.usb.org/documents | USB protocol, Type-C and Power Delivery specifications | Keep USB data protocol, Type-C connector behavior and USB PD power contract distinct. |
| Arm AMBA | https://developer.arm.com/Architectures/AMBA | AXI, AHB, APB and related on-chip interfaces | Record exact AMBA revision and implementation profile. |
| MIPI Alliance | https://www.mipi.org/specifications | Mobile/embedded chip-to-chip interfaces | Verify specification access and implementation requirements. |
| JEDEC | https://www.jedec.org/standards-documents | Memory, package and semiconductor interface standards | Record exact document and revision. |
| NXP | https://www.nxp.com/docs/en/user-guide/UM10204.pdf | I²C-bus specification and user manual | Check revision and device-specific timing/voltage limits. |
| Bosch | https://www.bosch-semiconductors.com/ | CAN/CAN FD technical references | Verify protocol edition and transceiver electrical layer separately. |
| Microchip | https://www.microchip.com/en-us/application-notes | SPI, UART, MCU bus and peripheral application notes | Prefer exact MCU datasheet and reference manual for pin/timing behavior. |
| Texas Instruments | https://www.ti.com/power-management/overview.html | Power conversion, PDN, regulator and protection design | Use exact device datasheet, layout guide and operating conditions. |
| Analog Devices | https://www.analog.com/en/resources/technical-articles.html | Signal integrity, power integrity, conversion and interface design | Capture article date, author and linked primary specifications. |
| IEC | https://www.iec.ch/ | Electrical safety, EMC and insulation standards | Determine applicable product standard and jurisdiction; do not infer compliance. |
| IPC | https://www.ipc.org/standards | PCB design, assembly and acceptance references | Record exact standard revision and access/license status. |

## Source acceptance requirements

For every claim promoted to RESEARCHED or VERIFIED:
- Prefer standards bodies, protocol maintainers, silicon vendors and official technical references.
- Record title, publisher, document/specification number, revision/date, URL, access date and relevant section/page.
- Distinguish normative specification from application note, marketing summary, forum post and secondary explanation.
- Record contradictions and applicability limits; do not silently select a convenient value.
- Do not copy restricted standards or vendor material into EKTA; store metadata, short factual summaries and permitted quotations only.
- Tie electrical ratings to exact component ordering code and revision.
