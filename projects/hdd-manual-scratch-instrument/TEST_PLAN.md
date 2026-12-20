# HMSI Verification Plan

Use evidence-based states: PASS / FAIL / NOT RUN / BLOCKED. No PASS is permitted without recorded measurement or reproducible observation.

| ID | Test | Method | Acceptance | Current |
|---|---|---|---|---|
| HMSI-M-001 | Manual travel | Sweep arm slowly with power disconnected | Smooth motion, no binding or forced hard-stop contact | NOT RUN |
| HMSI-M-002 | Mechanical protection | Inspect tab, linkage and padded stops | No force on head slider / suspension; stops engage before hard limits | NOT RUN |
| HMSI-E-001 | Power isolation | Multimeter continuity check | VCM coil isolated from MCU and audio circuits | NOT RUN |
| HMSI-E-002 | Sensor wiring | Measure fader endpoints and wiper | No short; wiper remains within MCU ADC limits | NOT RUN |
| HMSI-E-003 | Sensor monotonicity | Record ADC values over full sweep | Monotonic signal with no unexplained dropouts | NOT RUN |
| HMSI-F-001 | Serial stream | Capture 60 s at 115200 baud | Valid records; no parser-breaking lines | NOT RUN |
| HMSI-A-001 | Forward scrub | Move arm from min to max | Sample advances from beginning to end | NOT RUN |
| HMSI-A-002 | Reverse scrub | Move arm from max to min | Sample plays in reverse | NOT RUN |
| HMSI-A-003 | Hold position | Hold arm still | Playhead remains stable; no runaway | NOT RUN |
| HMSI-A-004 | Speed response | Compare slow and fast sweeps | Faster movement produces proportionally faster playback within configured limits | NOT RUN |
| HMSI-A-005 | Audio artifacts | Test transient sample | No severe clicks, dropouts or uncontrolled clipping | NOT RUN |
| HMSI-P-001 | Latency | Measure movement-to-audio response | Target < 20 ms for initial prototype; record actual result | NOT RUN |

## Evidence record template

- Test ID:
- Date:
- Hardware donor / model:
- MCU and firmware revision:
- Sensor type:
- Host OS and audio engine:
- Procedure:
- Raw measurements / recording:
- Result: PASS / FAIL / NOT RUN / BLOCKED
- Deviations:
- Corrective action:
- Retest result:

## TEIR workflow

Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

This is a proposed verification plan. No physical tests have been executed as part of this documentation baseline.
