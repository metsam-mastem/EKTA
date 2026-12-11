# SBHAE — Protocol and Interface Matrix

**Status:** RESEARCHED baseline; product/version compatibility remains to be verified  
**Revision:** 0.1.0 | **Date:** 2026-12-11

## 1. Layer distinction

Do not compare all entries as if they were equivalent protocols.

- Application/device interaction: Matter, BACnet services, Modbus application protocol, vendor APIs.
- Network/transport: IPv6, TCP, UDP, Ethernet and IP-based LAN.
- Radio/link: Wi-Fi, Bluetooth LE, IEEE 802.15.4, sub-GHz and Ethernet physical layers.
- Fieldbus/building control: KNX TP/IP/RF, BACnet MS/TP/IP, Modbus RTU/TCP, DALI-2.
- Messaging/integration: MQTT, WebSocket, HTTP APIs and platform-native APIs.
- Device firmware frameworks: ESPHome and Tasmota are implementation ecosystems, not general-purpose physical-layer standards.

## 2. Protocol matrix

| Technology | Category / role | Typical use | Important boundary |
|---|---|---|---|
| Matter | IP-based application/control standard | Interoperable home devices | Runs over supported IP networks; it is not a radio |
| Thread | Low-power IPv6 mesh network | Battery-powered sensors and controls | Thread alone does not guarantee Matter support |
| Wi-Fi | WLAN transport/link family | Cameras, displays, mains-powered devices | Power consumption and network design |
| Ethernet | Wired LAN | Gateways, controllers, fixed infrastructure | Physical topology and switch resilience matter |
| BLE | Short-range radio and commissioning | Provisioning, locks, nearby sensors | Not interchangeable with Thread |
| Zigbee | Low-power mesh network ecosystem | Sensors, lighting and switches | Requires coordinator/bridge and compatible profiles |
| Z-Wave | Sub-GHz smart-home network ecosystem | Sensors, locks, switches | Regional radio variants and controller compatibility |
| KNX TP | Wired building-control bus | Lighting, HVAC, blinds and building controls | Bus topology, commissioning and compatible interfaces |
| KNX IP | KNX over IP infrastructure | Backbone, routing and integration | IP interface does not remove KNX commissioning |
| KNX RF | Wireless KNX extension | Retrofit and wireless endpoints | Regional frequency constraints |
| DALI-2 | Digital lighting control bus | Drivers, sensors and lighting controllers | Dedicated bus design and certified interoperability |
| Modbus RTU | Serial application protocol | Meters, inverters, HVAC equipment | Serial framing, addressing, register maps and RS-485 are separate |
| Modbus TCP | Modbus over TCP/IP | Energy and plant equipment | Network segmentation and write authorization |
| BACnet/IP | Building automation data communication | BMS, HVAC and plant integration | Device profiles, object models and conformance matter |
| BACnet MS/TP | Serial fieldbus form | Controllers and field devices | RS-485 segment design and token timing |
| MQTT 5.0 | Publish/subscribe messaging transport | Telemetry and event distribution | Broker ACLs, TLS, topic policy and retained-message semantics |
| HTTP/REST | Request/response application interface | Device and platform APIs | Authentication, rate limits and command idempotency |
| WebSocket | Bidirectional application transport | Live UI and gateway events | Authentication and session lifecycle |
| ESPHome Native API | Framework-specific device API | ESPHome nodes and compatible controllers | Not a universal interoperability standard |
| UART/I²C/SPI/CAN | Board-level/device interfaces | MCU peripherals and modules | Electrical levels, topology and driver constraints must be checked |

## 3. Architecture selection guidance

- Prefer Matter for new consumer-device interoperability where device types, controller support and commissioning are confirmed.
- Prefer Thread for low-power IPv6 mesh endpoints where radio coverage, border-router availability and device support are verified.
- Prefer KNX for professional wired building automation when lifecycle, commissioning and multi-vendor requirements justify it.
- Use DALI-2 for lighting-control domains requiring its dedicated control gear and interoperability model.
- Use Modbus for equipment with documented register maps and clear read/write boundaries.
- Use BACnet for building-management integration where required objects, services, profiles and conformance are supported.
- Use MQTT as integration/event transport, not as a substitute for device safety, authorization or state verification.
- Use Zigbee/Z-Wave for installed device ecosystems where controller, regional radio and device compatibility are confirmed.
- Keep low-level GPIO/I²C/SPI/UART/CAN local to embedded designs; do not expose them as untyped generic network commands.

## 4. Interoperability and commissioning checklist

For each exact product/model/version record:
- Protocol revision and supported role (controller, router, endpoint, bridge, server or client).
- Radio frequency, region, channel and regulatory constraints.
- Security and commissioning method.
- Supported device types, clusters, objects, registers or command sets.
- Firmware version and update policy.
- Controller/gateway compatibility and multi-controller behavior.
- Discovery and addressing behavior.
- Telemetry freshness, command acknowledgement and retry behavior.
- Offline behavior, reset/rejoin and credential recovery.
- Certification status and evidence URL.
- Unsupported features and vendor-specific extensions.

## 5. Non-equivalence rules

- Matter is not the same thing as Thread; Matter may use Wi-Fi, Ethernet or Thread.
- Thread and Zigbee share IEEE 802.15.4 radio technology but have different network stacks and are not natively interoperable.
- MQTT is not a building-control fieldbus and does not define the physical safety of an actuator.
- RS-485 is an electrical interface standard, not Modbus itself.
- Ethernet is not an application protocol.
- ESPHome is a firmware/configuration ecosystem, not a universal device interoperability standard.
