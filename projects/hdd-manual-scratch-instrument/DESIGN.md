# HMSI Engineering Design

## 1. Functional requirement

The user physically sweeps the HDD actuator arm backward and forward. The arm position—not merely the direction switch—controls the playback head of a digital audio sample. This is the core DJ-scratch behavior.

## 2. System boundary

### Included
- Donor HDD actuator arm, pivot and voice-coil magnet assembly.
- Hand-operated low-force lever.
- Position sensor and mechanical linkage.
- Microcontroller, USB connection and host-side audio engine.
- Sample playback and audio output.

### Excluded from v0.1
- HDD spindle motor.
- Read/write electronics and data recovery.
- VCM electrical actuation.
- Internal audio power amplifier.

## 3. Mechanical subsystem

Keep the actuator pivot and arm intact. Remove or secure loose platters and sharp cover edges; do not allow the read/write head sliders to scrape a platter. The drive must be unpowered and disconnected.

Attach a lightweight finger tab to a robust part of the actuator arm, away from the fragile head suspension. Use a compliant tie or small clamp; do not glue the delicate head gimbal or bend the arm. Fit physical stops with soft padding before the actuator's own hard stops. The user's force must not be transmitted into the fragile head suspension.

A short pushrod or thread linkage connects the arm to a 30–60 mm linear fader. Choose a linkage ratio that uses a substantial fraction of the fader travel without reaching either electrical endpoint. Keep friction low and avoid side-loading the fader shaft.

If the donor actuator has very short travel or the fader linkage is awkward, use a salvaged optical mouse sensor looking at a high-contrast textured strip fixed to the arm. This is an optional sensor revision, not a requirement for the first build.

## 4. Sensor and signal conditioning

Baseline sensor: 10 kΩ linear potentiometer / fader.

- One end to MCU 3.3 V or 5 V reference (match board limits).
- Other end to GND.
- Wiper to an analog input.
- Add software filtering and endpoint calibration.
- Use the MCU's ADC reference consistently; never apply 5 V to a 3.3 V-only input.

The sensor reports absolute arm position. Firmware should normalize the calibrated range to 0.0–1.0. A small deadband and low-pass filter can suppress jitter, but filtering must not make scratch response feel sluggish.

## 5. Audio mapping

Let (p[n]) be normalized sensor position, 0 to 1. Let (N) be the number of frames in the loaded sample.

`sample_index[n] = p[n] × (N - 1)`

The audio engine reads the sample at this moving index using interpolation. The change in position over time determines playback direction and speed:

`rate ≈ (p[n] - p[n-1]) × (N - 1) × sample_rate / (audio_block_rate × sample_length_frames)`

The implementation should use a proper time-based derivative and clamp extreme rates. A fixed position-to-index mapping gives repeatable manual scrubbing. Reversing the arm reverses the sample. Moving faster increases playback speed and pitch, similar to moving a record by hand.

For a first test, use a short mono drum hit, spoken syllable or percussive sample with a clear transient. A longer loop can be used after the basic mapping works.

## 6. Host interface options

Preferred first implementation:
- Arduino-compatible board sends a compact serial stream containing timestamp and ADC position.
- A host program (Pure Data, SuperCollider, or a small Python/JavaScript audio app) receives the stream and controls a sample playback buffer.

Alternative:
- Use a native USB-MIDI-capable board (e.g. Leonardo / Pro Micro class) and send relative/absolute controller messages, provided the chosen DJ/audio software supports the required mapping.

Do not assume generic MIDI CC automatically provides true scratch behavior. The host must map position to sample playhead or use a supported vinyl-control mode.

## 7. Electrical constraints

The VCM coil remains disconnected in v0.1. The manual arm is not a powered actuator. Do not connect the VCM to an audio output, headphone output or amplifier. Do not apply arbitrary battery pulses to the coil. HDD VCMs are low-resistance electromagnetic loads and require a controlled current driver if ever energized in a separate, engineered revision.

Use USB power for the microcontroller. Keep all wiring low voltage. Insulate solder joints and strain-relieve cables.

## 8. Calibration

1. Read ADC value at the left soft stop.
2. Read ADC value at the right soft stop.
3. Store the two values as min/max.
4. Confirm the value changes monotonically through the sweep.
5. Map and clamp to 0.0–1.0.
6. Set a small deadband based on measured noise.
7. Verify direction and sample endpoints in the host.

Never force the actuator against its mechanical limits to improve sensor range.

## 9. Design risks

| Risk | Mitigation |
|---|---|
| Fragile head suspension damaged | Finger tab on robust arm; no force on slider/gimbal |
| Arm hits hard stop | Add padded external stops and reduce linkage travel |
| Fader side-load / wear | Use pivoted linkage and low-friction guide |
| ADC jitter | Filtering, deadband, stable reference and ground |
| Reverse playback glitches | Interpolated buffer reader and bounded rate |
| Host latency | Timestamped updates, small audio buffers, local processing |
| Incorrect assumption about MIDI | Validate the actual host mapping before choosing MIDI-only route |

## 10. Revision path

- v0.1: manual arm + linear fader + serial + host sample scrub.
- v0.2: optical mouse sensor / encoder for non-contact position tracking.
- v0.3: USB-MIDI mapping and configurable scratch curve.
- v0.4: crossfader, cue points, loop capture and multiple sample banks.
- v0.5: standalone embedded audio engine only after latency and reliability tests.
