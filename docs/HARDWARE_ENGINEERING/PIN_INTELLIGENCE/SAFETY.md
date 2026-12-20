# EPF-01 Electrical Safety Contract

**Required before physical connection.** Initial prototype is for a known, isolated, low-voltage fixture only. It is not a universal voltmeter, current meter, insulation tester or high-voltage probe.

## Prohibited targets
- Mains or mains-derived exposed circuits.
- Unknown battery packs or high-energy cells.
- Motor, relay, heater or power outputs.
- Industrial 12/24/48 V wiring and automotive networks.
- USB SuperSpeed differential pairs.
- Unknown connectors or unverified board pins.

## Unknown-pin quarantine
1. Preserve board identity, photographs and markings.
2. Search exact board/chip documentation.
3. With target unpowered and safely discharged, perform only appropriate passive checks using a suitable meter and documented procedure.
4. Measure voltage only with a correctly rated instrument, without connecting EPF MCU inputs.
5. Establish voltage domain, polarity, reference and possible stored energy.
6. Obtain human review before active tests.
7. Create a bounded fixture and profile only after evidence supports it.

Never apply arbitrary pull-up, pull-down, logic output or scan pulse to an unknown pin.

## MCU constraints
- RP2040 GPIO are not 5 V tolerant.
- Keep ADC input inside the documented board ADC range.
- AVR TX may connect directly to RP2040 RX only when both sides use compatible 3.3 V logic and a valid common reference.
- If AVR is powered at 5 V, use a verified level translator or calculated divider on AVR TX → RP2040 RX.
- Never drive two outputs against one another.
- Configure pins high-impedance during reset and before verification.
- Series resistors for fixture LEDs are not universal input protection.

## Independent safeguards
Later pin fabric requires appropriately rated series impedance, TVS/clamps, divider/attenuator, buffer/comparator/ADC, current limiting, fault disconnect, reverse-polarity/ESD protection, isolation where needed, and physical output-enable. Select parts from exact datasheets and calculate fault energy. ADS1115 and 74HC4051 are not universal protection front ends.

## Failure behavior
Malformed command, timeout, lost host, watchdog reset or detected fault must force documented safe outputs, disconnect routing where designed, log the fault and require explicit operator recovery. No automatic retry may energize a target.

## Evidence required
Record exact target/revision/connector/pin, source-backed range and polarity, fixture revision, supply current limit, instrument/calibration status, operator, procedure, stop conditions and results.

**Current status:** protection calculations NOT RUN; design review NOT RUN; physical safety validation NOT RUN. Do not mark EPF safe for unknown-board probing.
