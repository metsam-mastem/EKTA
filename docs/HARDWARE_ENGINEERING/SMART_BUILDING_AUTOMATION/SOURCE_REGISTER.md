# SBHAE — Primary Source Register

**Status:** RESEARCHED initial public-source register  
**Access date:** 2026-12-11

Each source supports only the claims listed. Official documentation is not independent product validation, certification evidence or permission to redistribute copyrighted specifications.

| ID | Publisher | Source | Supported scope | Limitations |
|---|---|---|---|---|
| SBHAE-SRC-001 | Connectivity Standards Alliance | https://csa-iot.org/all-solutions/matter/matter-faq/ | Matter runs over existing IP technologies; bridges can connect legacy Zigbee/Z-Wave ecosystems; Matter and Zigbee are distinct | FAQ-level overview; exact behavior depends on version and certification |
| SBHAE-SRC-002 | Connectivity Standards Alliance | https://csa-iot.org/all-solutions/matter/ | Matter ecosystem, device categories, commissioning and developer-resource entry points | Product page; consult exact normative specification |
| SBHAE-SRC-003 | Connectivity Standards Alliance | https://csa-iot.org/wp-content/uploads/2024/11/24-27349-006_Matter-1.4-Core-Specification.pdf | Matter 1.4 core specification identifies application/transport scope and version | Copyrighted specification; do not copy or redistribute; check for newer revisions |
| SBHAE-SRC-004 | Home Assistant | https://www.home-assistant.io/connectivity/ | Device connectivity categories: Bluetooth, infrared, Matter, Modbus, serial, Thread, Z-Wave and Zigbee | Platform-specific guidance, not universal compatibility guarantee |
| SBHAE-SRC-005 | Home Assistant | https://www.home-assistant.io/connectivity/matter/ | Matter uses IP communication over LAN or Thread; Thread and Matter are separate; Thread does not guarantee Matter | Platform explanatory documentation |
| SBHAE-SRC-006 | Home Assistant | https://www.home-assistant.io/integrations/matter | Matter controller/server architecture, local network prerequisites and Thread border-router dependency | Home Assistant implementation and supported installation types may change |
| SBHAE-SRC-007 | Thread Group | https://www.threadgroup.org/resources | Thread 1.4 resource and specification access; smart-home and building-network positioning | Full normative specification access may require request or membership |
| SBHAE-SRC-008 | KNX Association | https://www.knx.org/knx-technology | KNX wired TP, IP and RF technology and building use cases including lighting, HVAC, shading, energy and security | Association overview; normative standards and exact product certification require separate review |
| SBHAE-SRC-009 | KNX Association | https://www.knx.org/devices | Certified-device catalogue categories: sensors, actuators, gateways, power supplies and application areas | Dynamic catalogue; check each exact product and certificate |
| SBHAE-SRC-010 | Modbus Organization | https://www.modbus.org/modbus-specifications | Official Modbus application protocol, serial-line implementation guide and Modbus Security specification entry points | Use current revision; legacy serial document is marked for legacy applications |
| SBHAE-SRC-011 | OASIS | https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html | MQTT 5.0 publish/subscribe transport, packet semantics and security considerations | MQTT does not itself provide the full authorization policy for every deployment |
| SBHAE-SRC-012 | ESPHome | https://esphome.io/components/ | Supported microcontroller families, component catalogue, network hardware and protocol integrations | Component availability and API behavior are release-dependent |
| SBHAE-SRC-013 | ESPHome | https://new.esphome.io/components/api/ | ESPHome Native API is a framework-specific TCP/protobuf interface used by compatible clients | Not a general-purpose interoperability standard |
| SBHAE-SRC-014 | KNX Association | https://www.knx.org/projects/efficient-energy-management-residential-buildings | Example application coverage across HVAC, safety, access, metering, renewables, storage, shading and automation | Example project, not a performance guarantee or universal requirement |

## Research method and limitations

- Primary and standards-body sources were preferred over retailer descriptions.
- Access date is 2026-12-11; revisions must be checked before design freeze.
- No device was purchased, installed, paired, flashed, energized or physically tested.
- No protocol conformance or interoperability test was performed.
- No legal, electrical installation, radio certification or product conformity assessment was completed.
- The EKTA repository license remains undecided; this register stores metadata and links, not copied specifications or vendor assets.
