# HMSI — HDD Manual Scratch Instrument

**Project ID:** HMSI  
**Version:** 0.1.0  
**Domain:** Electromechanical music interfaces / DIY audio instruments  
**Execution profile:** Low-cost, salvage-first, local-first  
**Status:** DESIGN BASELINE — prototype not built; all hardware tests NOT RUN

## Purpose

Convert the manual back-and-forth movement of an HDD actuator arm into DJ-style scratch playback. The hand moves the original actuator arm; a separate position sensor measures that movement; an audio engine scrubs a recorded sample forward and backward according to the measured arm position.

**Important distinction:** this first design does not rely on the HDD head physically making an audible sound, and it does not drive the VCM coil. The actuator arm is a mechanical user control. The sound comes from a digital audio sample played through a normal audio output.

## Operating principle

1. An unpowered HDD actuator arm is moved by hand within its natural travel.
2. A lightweight linkage transfers arm movement to a linear potentiometer (or, in a later revision, an optical mouse sensor).
3. A microcontroller samples the sensor position.
4. Firmware sends normalized position / relative movement to a host audio engine.
5. The audio engine maps position to sample playback position. Reversing the arm reverses playback; moving faster changes playback rate and pitch.
6. A separate crossfader or button can gate/cut the sound in a later revision.

## Baseline architecture

`HDD actuator arm → low-force linkage → 10 kΩ linear fader → Arduino-compatible MCU → USB serial/MIDI → sample-scrub audio engine → headphones/speakers`

## Version 0.1 scope

- Salvage an HDD actuator assembly and an old linear fader/potentiometer.
- Build a non-powered mechanical control; keep the VCM coil electrically disconnected.
- Read position with an Arduino-compatible board.
- Validate forward/reverse sample scrubbing on a computer before adding standalone audio hardware.
- Use cardboard, scrap wood, wire, screws and cable ties for a first enclosure/linkage.

## Explicit non-goals

- Do not use the HDD read/write head as a stylus on a platter.
- Do not connect a headphone or speaker amplifier directly to the VCM coil.
- Do not energize the VCM in the manual-control prototype.
- Do not claim production-grade MIDI timing or audio quality before measurement.

## Documentation map

- [Engineering design](DESIGN.md)
- [Bill of materials and assembly](BUILD.md)
- [Firmware and host audio mapping](FIRMWARE.md)
- [Verification plan and evidence log](TEST_PLAN.md)
- [Pinout and wiring reference](PINOUTS.md)
- [Research references](REFERENCES.md)

## Acceptance criteria

- The arm moves manually without binding or being forced against its end stops.
- Sensor output is monotonic across the usable arm travel.
- Forward movement advances through the sample; reverse movement reverses playback.
- Holding the arm still produces a stable sample position without runaway playback.
- No actuator coil heating or electrical drive occurs in v0.1.
- Test evidence is recorded before any PASS status is assigned.

## Current evidence state

| Item | Status |
|---|---|
| Architecture and design documents | IMPLEMENTED (documentation only) |
| Physical prototype | NOT RUN |
| Sensor calibration | NOT RUN |
| Firmware build / upload | NOT RUN |
| Audio scratch playback | NOT RUN |
| Latency / tracking benchmark | NOT RUN |
| Safety inspection | NOT RUN |

No physical prototype or hardware validation is claimed by this documentation commit.
