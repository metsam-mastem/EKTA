# EPF-01 Revision A Release Checklist

## Architecture
- [ ] Core A bare RP2040 QFN-56
- [ ] Interface A AVR and protected low-voltage fixture
- [ ] Keyed interconnect and power isolation
- [ ] Unknown-pin quarantine physically separate

## Schematic and BOM
- [ ] Exact RP2040 orderable part and package confirmed
- [ ] Exact flash MPN, voltage, package and timing confirmed
- [ ] Crystal MPN, ESR, CL and load network calculated
- [ ] LDO current, dropout, stability and thermal design checked
- [ ] USB-C connector pin mapping and CC resistors reviewed
- [ ] ESD and VBUS protection part numbers selected
- [ ] Every passive value and footprint frozen
- [ ] ERC clean; exceptions reviewed and documented

## PCB
- [ ] QFN footprint, pin-1 and exposed pad verified
- [ ] Power decoupling placement checked
- [ ] QSPI and crystal routes reviewed
- [ ] USB 2.0 impedance and return path reviewed
- [ ] DRC clean; no unrouted nets
- [ ] Test pads, silkscreen, mounting and connector polarity checked
- [ ] Gerbers/CPL/BOM hashes generated

## Firmware/software
- [ ] Pico SDK version pinned
- [x] RP2040 C firmware compiles and UF2 artifact produced in GitHub Actions (run 50438752554; source commit 131e2413af13f36e758d316975c7ff6967372ca9)
- [x] AVR firmware compiles with configured F_CPU=1000000UL in GitHub Actions (run 50438752554); physical fuse/clock verification remains open
- [ ] EPCP parser rejects malformed/oversized frames
- [ ] Host API tests and simulated serial tests pass
- [ ] USB CDC and AVR UART integration tests pass

## Physical verification
- [ ] Power rail and current measurements recorded
- [ ] 12 MHz oscillator startup verified
- [ ] BOOTSEL/RUN/SWD verified
- [ ] USB Full-Speed CDC enumerates and passes loopback
- [ ] Fixture default-off and fault behavior verified
- [ ] ADC/PWM and protection tests recorded
- [ ] Board serial, revision, instrument and operator recorded

**Release decision:** all unchecked items block manufacturing release. CI does not replace physical verification.
