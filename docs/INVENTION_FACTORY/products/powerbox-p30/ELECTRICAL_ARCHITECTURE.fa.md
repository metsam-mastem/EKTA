# معماری الکتریکی EKTA PowerBox P30

**Revision:** 0.2.0  
**Status:** `PROPOSED` — block architecture only; no production schematic

## 1. Electrical basis

- Battery architecture candidate: 4S LiFePO4, nominal 12.8 V.
- Capacity target: 20 Ah or 30 Ah (separate battery cartridge variants).
- Nominal energy: 256 Wh or 384 Wh.
- Desired features: USB-C PD, USB-A, Qi wireless, digital metering, emergency LED and solar input.
- No AC mains inverter is included in this revision.

Ampere-hour rating must always be paired with nominal voltage. Do not compare 20–30 Ah directly with USB power-bank ratings specified at 3.7 V without energy conversion.

## 2. Functional block diagram

```text
             FOLDABLE PV MODULE
             (panel V/I per MPPT)
                     |
             input protection
                     |
             LiFePO4-compatible
                  MPPT
                     |
                     +-------------------------+
                                               |
USB-C PD INPUT (optional future)               |
       |                                       |
PD sink / input power path                     |
       |                                       |
LiFePO4 CC/CV charger --------------------------+
                     |
             4S BATTERY CARTRIDGE
               12.8 V nominal
                     |
               PACK BMS
                     |
        MAIN DC FUSE near pack +
                     |
            SERVICE DISCONNECT
                     |
               DC DISTRIBUTION
        +------------+-----------+-------------+
        |            |           |             |
    USB-C PD      USB-A       Qi TX         LED driver
    source        DC/DC       controller     + LED
        |            |           |             |
        +------------+-----------+-------------+
                     |
          voltage/current/energy monitor
                     |
                display + MCU
```

این دیاگرام، بلوک‌دیاگرام است و شماتیک اجرایی یا دستور سیم‌کشی نیست. مسیر شارژ از USB-C و پنل خورشیدی باید از نظر power-path، جلوگیری از backfeed، اولویت منابع و شارژ هم‌زمان در طراحی واقعی مشخص شود.

## 3. Power budget

| Load | Target | Status |
|---|---:|---|
| USB-C PD | up to 100 W requested target | module and thermal validation required |
| USB-A | up to 18 W target | module-specific |
| Qi | up to 15 W target | certified transmitter module preferred |
| LED | 3–5 W target | thermal and optical design required |
| Total simultaneous output | not fixed | firmware/power-path current limit required |

100 W is a product target, not a validated continuous rating. At 12.8 V nominal and 90% conversion efficiency, 100 W output implies approximately 8.7 A battery-side current; at lower battery voltage or poorer efficiency the current rises. Design the bus, connector, fuse and wiring from worst-case conditions and component datasheets, not from nominal current alone.

The output power allocation must be enforced by a power budget controller. Do not assume all ports can deliver their maximum ratings simultaneously.

## 4. Battery and protection

Required design inputs before selecting parts:
- Exact battery manufacturer/model and datasheet.
- Continuous and peak discharge current.
- Charge current and charge-voltage limits.
- BMS protections and temperature sensor arrangement.
- Low-temperature charge inhibit behavior.
- Pack short-circuit and overcurrent behavior.
- Approved orientation, mounting and transport instructions.

Protection architecture:
- Pack-integrated BMS from a traceable supplier.
- Main DC fuse located close to the battery positive terminal.
- Branch protection for each output where required by converter and wiring design.
- Service disconnect; no hot-swap in Rev 0.2.
- Reverse-polarity and connector mis-mating protection.
- Cable strain relief and insulation barriers.
- Thermal monitoring at battery, PD converter and Qi interface.
- No exposed live contacts on the removable cartridge.

Fuse ratings, wire gauges, connector family and creepage/clearance are intentionally unspecified until actual components, current limits, wire lengths and installation conditions are known.

## 5. Solar charging

- Use a PV input connector with reverse-polarity and overcurrent protection.
- Select an MPPT explicitly configurable for 4S LiFePO4.
- Verify PV open-circuit voltage under cold conditions against controller absolute maximum.
- Verify PV operating voltage/current and controller power limit.
- Configure charge voltage/current from the selected battery datasheet.
- Do not connect a solar panel directly to the battery.
- Do not parallel solar and USB-C charging sources without a documented power-path design.

The 40–60 W foldable panel is a concept target only; panel voltage/current and controller are not selected.

## 6. USB-C PD

A 100 W bidirectional USB-C PD design exists as a TI reference architecture for 4–10 cell batteries (see source register). It is a reference design, not proof that any generic PD module will work with this pack. Verify supported cell count, charge algorithm, source/sink roles, thermal design, power-path behavior, firmware configuration and board availability.

For first prototype, a reputable, documented USB-C source module with a conservative power limit may be safer and simpler than a custom PD PCB. Do not claim PD 100 W until negotiation and thermal tests pass.

## 7. Qi wireless charging

- Use a documented Qi transmitter module with foreign-object detection (FOD).
- Keep conductive objects, screws, tools and battery wiring outside the validated operating volume.
- Provide coil ferrite/shielding as required by the module.
- Measure interface temperature and stop/limit transfer on overtemperature.
- Keep the Qi coil away from switching inductors and high-current wiring.
- The storage/tool compartment must not allow coins, keys or metal tools to sit over the coil during operation.

## 8. Metering and display

Minimum signals:
- Pack voltage.
- Battery current (bidirectional).
- Output power and energy counters.
- Charge/discharge state.
- Battery temperature and converter temperatures.
- Fault flags from BMS and power modules where available.

State of charge (SOC) cannot be inferred accurately from voltage alone under load. Use a compatible coulomb counter/fuel gauge configured for the selected battery chemistry and capacity, with calibration documented.

## 9. Engineering safety boundary

This project contains a high-energy lithium battery (256–384 Wh nominal). Do not build a pack from loose cells as part of this phase. Use a traceable commercial pack with documented BMS and transport/safety information. Do not charge unattended during prototyping. Keep the prototype away from combustible materials and stop tests if swelling, odor, abnormal heating, noise or damage occurs.

This document is not a substitute for applicable product safety, transport, EMC, RF, battery and electrical conformity assessment. IEC 62133-2 is a relevant portable lithium battery safety standard reference; determine applicability with a qualified product-safety specialist for the intended market and pack type.
