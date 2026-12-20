# HMSI Firmware and Audio Host Contract

## 1. Serial message contract

Version 0.1 sends one line per sample:

`P,<millis>,<adc>\n`

- `P`: position record
- `millis`: MCU uptime in milliseconds
- `adc`: raw ADC reading (board-dependent range)

Recommended update rate: 200–500 Hz. Do not use blocking delays. The host should discard malformed or stale records.

## 2. Arduino reference firmware

This is a sensor-readout prototype only. It does not drive the HDD VCM.

```cpp
const int SENSOR_PIN = A0;
const unsigned long REPORT_INTERVAL_US = 4000; // 250 Hz
unsigned long nextReport = 0;

void setup() {
  Serial.begin(115200);
  analogReadResolution(10); // Supported on some boards; remove if unsupported.
}

void loop() {
  const unsigned long now = micros();
  if ((long)(now - nextReport) >= 0) {
    nextReport = now + REPORT_INTERVAL_US;
    const int raw = analogRead(SENSOR_PIN);
    Serial.print("P,");
    Serial.print(millis());
    Serial.print(",");
    Serial.println(raw);
  }
}
```

For classic AVR Arduino Nano/Uno, `analogReadResolution(10)` may not be implemented; remove that line if compilation fails. AVR ADC is normally 10-bit.

## 3. Calibration data

Store measured `adc_min` and `adc_max`. Do not assume the full ADC range is usable. Normalize:

`position = clamp((adc - adc_min) / (adc_max - adc_min), 0, 1)`

If the sensor is mounted in reverse, invert the normalized position.

## 4. Audio engine behavior

The host audio engine must:
- load a sample into a buffer;
- map normalized position to a sample frame;
- read the buffer with interpolation;
- permit forward and reverse movement;
- estimate playback rate from position change and elapsed time;
- clamp rate and apply a short ramp / smoothing to avoid clicks;
- expose a gain control and mute/stop control.

For scratch realism, do not merely trigger a sample on every movement event. The arm position should continuously control the sample playhead, like a hand moving a record.

## 5. MIDI mapping (optional)

If using a USB-MIDI board, send the normalized position as a controller value. Validate whether the chosen host interprets the controller as a platter position / scratch control. A generic MIDI controller assignment may change a parameter but not scrub the sample.

## 6. Firmware status

- Reference sketch authored: DOCUMENTED, not compiled.
- Board compatibility: NOT RUN.
- ADC calibration: NOT RUN.
- Serial timing: NOT RUN.
- Audio host implementation: NOT IMPLEMENTED.
